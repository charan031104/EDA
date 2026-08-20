import os
import numpy as np
from dotenv import load_dotenv

load_dotenv(override=True)

try:
    from google import genai
    GEMINI_AVAILABLE = True
except Exception:
    GEMINI_AVAILABLE = False

try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except Exception:
    OPENAI_AVAILABLE = False

def generate_ai_response(prompt, df, model_provider):
    load_dotenv(override=True)
    api_key = os.getenv("GEMINI_API_KEY", os.getenv("GOOGLE_API_KEY", "")) if model_provider == "Google Gemini" else os.getenv("OPENAI_API_KEY", "")
    
    shape_info = f"{df.shape[0]} rows and {df.shape[1]} columns"
    cols_info = ", ".join([f"{col} ({df[col].dtype})" for col in df.columns[:30]])
    null_info = df.isnull().sum().to_dict()
    null_str = ", ".join([f"{k}: {v}" for k, v in null_info.items() if v > 0]) or "None"
    
    num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    if num_cols:
        summary_stats = df[num_cols[:10]].describe().to_string()
        if len(num_cols) >= 2:
            corr_m = df[num_cols[:8]].corr()
            corr_pairs = []
            for i in range(len(corr_m.columns)):
                for j in range(i+1, len(corr_m.columns)):
                    corr_pairs.append(f"{corr_m.columns[i]} & {corr_m.columns[j]}: {corr_m.iloc[i,j]:.2f}")
            corr_str = "; ".join(corr_pairs[:6])
        else:
            corr_str = "Single numerical column."
    else:
        summary_stats = "No numerical columns."
        corr_str = "N/A"
    
    sample_preview = df.head(5).to_string()
    
    system_prompt = f"""You are an elite Senior Data Scientist and Lead Exploratory Data Analysis consultant.
Analyze the following dataset context thoroughly and provide actionable, rigorous, well-formatted insights:

DATASET PROFILE:
- Dimensions: {shape_info}
- Features & Data Types: {cols_info}
- Missing Values: {null_str}
- Top Correlations: {corr_str}
- Numerical Overview:
{summary_stats}
- Sample Records:
{sample_preview}

Provide answers with structured bullet points, clear metrics, highlight anomalies, distributions, potential causal relationships, and recommendations. Format with clean Markdown."""

    if model_provider == "Google Gemini":
        if not api_key:
            return "Please set the GEMINI_API_KEY environment variable in your backend .env configuration file."
        full_prompt = f"{system_prompt}\n\nUser Question: {prompt}"
        for m_name in ['gemini-3.6-flash', 'gemini-2.5-flash', 'gemini-2.0-flash', 'gemini-1.5-flash', 'gemini-flash']:
            try:
                client = genai.Client(api_key=api_key)
                response = client.models.generate_content(
                    model=m_name,
                    contents=full_prompt
                )
                return response.text
            except Exception:
                try:
                    import google.generativeai as legacy_genai
                    legacy_genai.configure(api_key=api_key)
                    m = legacy_genai.GenerativeModel(m_name)
                    res = m.generate_content(full_prompt)
                    return res.text
                except Exception:
                    continue
        return "Gemini API Connection Error: Unable to reach Gemini model. Please verify API key permissions."

    elif model_provider == "OpenAI":
        if not api_key:
            return "Please set the OPENAI_API_KEY environment variable in your backend .env configuration file."
        try:
            client = OpenAI(api_key=api_key)
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"OpenAI API Error: {str(e)}"
    
    return "Unsupported AI Provider."
