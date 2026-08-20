import pandas as pd
import numpy as np

def get_col_type(series):
    if pd.api.types.is_datetime64_any_dtype(series):
        return "Datetime"
    if pd.api.types.is_numeric_dtype(series):
        if series.nunique() <= 5 and series.dtype in ['int64', 'int32', 'int16', 'int8']:
            return "Categorical"
        return "Numeric"
    return "Categorical"

def extract_feature_schema(df):
    col_schema_list = []
    for c in df.columns:
        ctype = get_col_type(df[c])
        null_c = int(df[c].isnull().sum())
        null_p = (null_c / len(df)) * 100
        nunique = int(df[c].nunique())
        col_schema_list.append({
            "Column Name": c,
            "Detected Type": ctype,
            "Data Type": str(df[c].dtype),
            "Null Count": null_c,
            "Null %": f"{null_p:.1f}%",
            "Unique Values": nunique,
            "Sample Value": str(df[c].dropna().iloc[0]) if len(df[c].dropna()) > 0 else "None"
        })
    return pd.DataFrame(col_schema_list)

def compute_summary_stats(df):
    num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    if not num_cols:
        return pd.DataFrame()
    
    stat_records = []
    for col in num_cols:
        s = df[col].dropna()
        if len(s) > 0:
            q25 = s.quantile(0.25)
            q75 = s.quantile(0.75)
            iqr = q75 - q25
            lower_fence = q25 - 1.5 * iqr
            upper_fence = q75 + 1.5 * iqr
            outliers_count = int(((s < lower_fence) | (s > upper_fence)).sum())
            outlier_pct = (outliers_count / len(s)) * 100
            
            stat_records.append({
                "Feature": col,
                "Count": len(s),
                "Mean": round(float(s.mean()), 3),
                "Std Dev": round(float(s.std()), 3),
                "Min": round(float(s.min()), 3),
                "25% (Q1)": round(float(q25), 3),
                "Median (Q2)": round(float(s.median()), 3),
                "75% (Q3)": round(float(q75), 3),
                "Max": round(float(s.max()), 3),
                "IQR": round(float(iqr), 3),
                "Skewness": round(float(s.skew()), 3) if len(s) > 2 else 0,
                "Kurtosis": round(float(s.kurt()), 3) if len(s) > 3 else 0,
                "Outliers (IQR)": f"{outliers_count} ({outlier_pct:.1f}%)"
            })
    return pd.DataFrame(stat_records)
