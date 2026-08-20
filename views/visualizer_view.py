import streamlit as st
import pandas as pd
from modules.data_engine import get_col_type
from modules.chart_engine import build_visualization
from modules.pdf_engine import create_pdf_report
from modules.mail_engine import send_email_with_attachments
from config import apply_plotly_theme, PLOTLY_CONFIG

def render_visualizer_tab(df):
    st.markdown("<div style='font-size: 1.15rem; font-weight: 700; margin-bottom: 6px;'>🎯 Intelligent Rule-Based Visualization Studio</div>", unsafe_allow_html=True)
    st.markdown("<div style='color: #94a3b8; font-size: 0.88rem; margin-bottom: 18px;'>Select 1, 2, or 3 variables and click 'Create Visualization' to render. Incompatible chart options are automatically disabled.</div>", unsafe_allow_html=True)
    
    col_sel_left, col_sel_right = st.columns([1.1, 2])
    
    with col_sel_left:
        st.markdown("<div style='font-weight: 700; margin-bottom: 8px;'>1. Select Visualization Type</div>", unsafe_allow_html=True)
        
        CHART_OPTIONS = [
            "Bar Chart",
            "Horizontal Bar Chart",
            "Pie Chart",
            "Box Plot",
            "Line Chart",
            "Trend Line",
            "Scatter Plot",
            "Histogram"
        ]
        
        selected_chart = st.selectbox(
            "Choose Chart Type:",
            options=CHART_OPTIONS,
            index=0,
            help="Select the visualization format first to configure its required variables."
        )
        
        st.markdown("<hr style='border-color: rgba(255,255,255,0.08); margin: 12px 0;'>", unsafe_allow_html=True)
        st.markdown("<div style='font-weight: 700; margin-bottom: 8px;'>2. Select Variables</div>", unsafe_allow_html=True)
        
        all_columns = df.columns.tolist()
        numeric_cols = [c for c in all_columns if get_col_type(df[c]) == "Numeric"]
        cat_cols = [c for c in all_columns if get_col_type(df[c]) == "Categorical"]
        
        sel_x_col = None
        sel_y_col = None
        sel_color_col = "(None)"
        
        if selected_chart == "Pie Chart":
            sel_x_col = st.selectbox(
                "Select Category / Slice Column:",
                options=all_columns,
                index=0,
                help="Column representing the slices of the pie chart"
            )
            y_opts = ["(Count / Frequency)"] + numeric_cols
            sel_y_val = st.selectbox(
                "Select Value Column (Optional):",
                options=y_opts,
                index=0,
                help="Optional continuous metric for slice proportions"
            )
            sel_y_col = None if sel_y_val == "(Count / Frequency)" else sel_y_val

        elif selected_chart == "Bar Chart":
            sel_x_col = st.selectbox(
                "Select X-Axis Variable (Category / Group):",
                options=all_columns,
                index=0,
                help="Category or group variable for horizontal X-axis"
            )
            y_opts = ["(Count / Frequency)"] + numeric_cols
            sel_y_val = st.selectbox(
                "Select Y-Axis Variable (Metric):",
                options=y_opts,
                index=1 if len(numeric_cols) > 0 else 0,
                help="Continuous metric for vertical bar heights"
            )
            sel_y_col = None if sel_y_val == "(Count / Frequency)" else sel_y_val

        elif selected_chart == "Horizontal Bar Chart":
            sel_x_col = st.selectbox(
                "Select Y-Axis Variable (Category / Group):",
                options=all_columns,
                index=0,
                help="Category or group variable for vertical Y-axis"
            )
            y_opts = ["(Count / Frequency)"] + numeric_cols
            sel_y_val = st.selectbox(
                "Select X-Axis Variable (Metric):",
                options=y_opts,
                index=1 if len(numeric_cols) > 0 else 0,
                help="Continuous metric for horizontal bar lengths"
            )
            sel_y_col = None if sel_y_val == "(Count / Frequency)" else sel_y_val

        elif selected_chart == "Histogram":
            sel_x_col = st.selectbox(
                "Select Continuous Variable:",
                options=numeric_cols if numeric_cols else all_columns,
                index=0,
                help="Continuous column to generate distribution bins"
            )

        elif selected_chart == "Box Plot":
            sel_x_col = st.selectbox(
                "Select Metric Column:",
                options=numeric_cols if numeric_cols else all_columns,
                index=0,
                help="Continuous column for box plot statistical summary"
            )
            y_opts = ["(None / Single Group)"] + cat_cols + all_columns
            sel_y_val = st.selectbox(
                "Select Group / Category Column (Optional):",
                options=y_opts,
                index=0
            )
            sel_y_col = None if sel_y_val == "(None / Single Group)" else sel_y_val

        elif selected_chart in ["Scatter Plot", "Trend Line", "Line Chart"]:
            sel_x_col = st.selectbox(
                "Select X-Axis Column:",
                options=all_columns,
                index=0
            )
            default_y_idx = 1 if len(all_columns) > 1 else 0
            sel_y_col = st.selectbox(
                "Select Y-Axis Column:",
                options=all_columns,
                index=default_y_idx
            )

        st.markdown("<hr style='border-color: rgba(255,255,255,0.08); margin: 12px 0;'>", unsafe_allow_html=True)
        st.markdown("<div style='font-weight: 700; margin-bottom: 8px;'>3. Plot Customizations</div>", unsafe_allow_html=True)
        
        if selected_chart == "Pie Chart":
            default_title_val = f"{sel_x_col} by {sel_y_col}" if sel_y_col else f"{sel_x_col} Composition"
        elif selected_chart == "Box Plot":
            default_title_val = f"{sel_x_col} across {sel_y_col}" if sel_y_col else f"Box Plot of {sel_x_col}"
        elif selected_chart == "Histogram":
            default_title_val = f"Distribution of {sel_x_col}"
        elif selected_chart in ["Scatter Plot", "Trend Line", "Line Chart"]:
            default_title_val = f"{sel_x_col} vs {sel_y_col}"
        elif selected_chart in ["Bar Chart", "Horizontal Bar Chart"]:
            default_title_val = f"{sel_x_col} vs {sel_y_col}" if sel_y_col else f"{selected_chart} of {sel_x_col}"
        else:
            default_title_val = f"{selected_chart} of {sel_x_col}"

        chart_custom_title = st.text_input("Chart Title:", value=default_title_val)
        chart_height = st.slider("Chart Height (px):", min_value=350, max_value=750, value=500, step=50)
        
        show_trendline = False
        if selected_chart in ["Scatter Plot", "Trend Line"]:
            show_trendline = st.checkbox("Include Ordinary Least Squares (OLS) Trendline", value=(selected_chart == "Trend Line"))
        
        st.markdown("<div style='margin-top: 14px;'></div>", unsafe_allow_html=True)
        btn_create = st.button("✨ Create Visualization", type="primary")
        if btn_create:
            st.session_state["chart_generated"] = True
            st.session_state["active_chart_config"] = {
                "x_col": sel_x_col,
                "y_col": sel_y_col if sel_y_col else "(None / Single Variable)",
                "color_col": sel_color_col,
                "chart_type": selected_chart,
                "title": chart_custom_title,
                "height": chart_height,
                "trendline": show_trendline
            }
    
    with col_sel_right:
        if not st.session_state.get("chart_generated", False) or not st.session_state.get("active_chart_config"):
            st.markdown("""
            <div style="background: rgba(17, 24, 39, 0.75); border: 1px solid rgba(255, 255, 255, 0.08); border-radius: 14px; text-align: center; padding: 60px 20px;">
                <div style="font-size: 2.8rem; margin-bottom: 12px;">📊</div>
                <div style="font-size: 1.25rem; font-weight: 700; color: #f8fafc; margin-bottom: 8px;">Ready to Visualize</div>
                <div style="font-size: 0.92rem; color: #94a3b8; max-width: 460px; margin: 0 auto 20px auto; line-height: 1.5;">
                    Select your desired 1, 2, or 3 variables and visualization format on the left, then click <b>'Create Visualization'</b> to render the graph.
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            active_cfg = st.session_state.get("active_chart_config", {})
            x_c = active_cfg.get("x_col", sel_x_col)
            y_c = active_cfg.get("y_col", sel_y_col)
            col_c = active_cfg.get("color_col", sel_color_col)
            cur_chart = active_cfg.get("chart_type", selected_chart)
            cur_title = active_cfg.get("title", chart_custom_title)
            cur_height = active_cfg.get("height", chart_height)
            cur_trend = active_cfg.get("trendline", False)
            
            has_y_act = (y_c is not None and y_c != "(None / Single Variable)")
            has_col_act = (col_c != "(None)")
            
            color_arg = col_c if has_col_act else None
            if color_arg and get_col_type(df[color_arg]) == "Categorical":
                df_plot = df.copy()
                df_plot[color_arg] = df_plot[color_arg].astype(str)
            else:
                df_plot = df
            
            selected_cols = [x_c] + ([y_c] if has_y_act else []) + ([col_c] if has_col_act else [])
            
            try:
                fig = build_visualization(
                    cur_chart=cur_chart,
                    df_plot=df_plot,
                    x_c=x_c,
                    y_c=y_c,
                    color_arg=color_arg,
                    has_y_act=has_y_act,
                    has_col_act=has_col_act,
                    cur_title=cur_title,
                    cur_trend=cur_trend
                )

                if fig:
                    fig = apply_plotly_theme(fig)
                    fig.update_layout(height=cur_height)
                    st.plotly_chart(fig, config=PLOTLY_CONFIG)
                    
                    st.markdown("<hr style='border-color: rgba(255,255,255,0.08); margin: 18px 0;'>", unsafe_allow_html=True)
                    st.markdown("<div style='font-size: 1.05rem; font-weight: 700; margin-bottom: 12px;'>💾 Export & Email Dispatch Center</div>", unsafe_allow_html=True)
                    
                    exp_c1, exp_c2 = st.columns([1, 1.25])
                    
                    png_bytes = None
                    try:
                        png_bytes = fig.to_image(format="png", width=1200, height=700, scale=2)
                    except Exception:
                        png_bytes = None
                    
                    with exp_c1:
                        try:
                            pdf_bytes = create_pdf_report(fig, df, selected_cols, cur_chart, cur_title, img_bytes=png_bytes)
                            st.download_button(
                                label="📄 Download PDF Report",
                                data=pdf_bytes,
                                file_name=f"DataVortex_Report_{cur_chart.replace(' ', '_')}.pdf",
                                mime="application/pdf",
                                use_container_width=True
                            )
                        except Exception as e:
                            st.error(f"PDF Generation Error: {e}")
                    
                    with exp_c2:
                        open_mail_modal = st.button("✉️ Email Visualization / Report", use_container_width=True)
                    
                    if open_mail_modal or st.session_state.get("show_mail_box", False):
                        st.session_state["show_mail_box"] = True
                        st.markdown("<div style='background: rgba(17, 24, 39, 0.75); border: 1px solid rgba(255, 255, 255, 0.08); border-radius: 14px; padding: 18px; margin-top: 15px;'>", unsafe_allow_html=True)
                        st.markdown("<div style='font-weight: 700; color: #a5b4fc; margin-bottom: 10px;'>📧 Dispatch Visualization via SMTP Email</div>", unsafe_allow_html=True)
                        
                        m_col1, m_col2 = st.columns(2)
                        with m_col1:
                            target_recipient = st.text_input("Recipient Email Address:", placeholder="client@example.com")
                            mail_subject = st.text_input("Email Subject:", value=f"DataVortex EDA Report: {cur_title}")
                        with m_col2:
                            attach_choice = st.selectbox("Attachment Payload:", ["Both PNG & PDF Report", "PDF Report Only", "PNG Image Only"])
                        
                        mail_body_auto = f"Hello,\n\nPlease find attached the analytical report and visualization for '{cur_title}' generated by DataVortex AI.\n\nBest regards,\nData Analytics Team"
                        
                        btn_send_mail = st.button("Send Email", type="primary")
                        
                        if btn_send_mail:
                            if not target_recipient or "@" not in target_recipient:
                                st.error("Please provide a valid Recipient Email Address.")
                            else:
                                with st.spinner("Connecting to SMTP server and transmitting payload..."):
                                    try:
                                        attachments_list = []
                                        png_payload = png_bytes
                                        if not png_payload:
                                            try:
                                                png_payload = fig.to_image(format="png", width=1200, height=700, scale=2)
                                            except Exception:
                                                png_payload = None

                                        pdf_payload = create_pdf_report(fig, df, selected_cols, cur_chart, cur_title, img_bytes=png_payload)
                                        
                                        if attach_choice in ["Both PNG & PDF Report", "PNG Image Only"] and png_payload:
                                            attachments_list.append((f"Visualization_{cur_chart.replace(' ', '_')}.png", png_payload, "image/png"))
                                        if attach_choice in ["Both PNG & PDF Report", "PDF Report Only"] and pdf_payload:
                                            attachments_list.append((f"Report_{cur_chart.replace(' ', '_')}.pdf", pdf_payload, "application/pdf"))
                                            
                                        send_email_with_attachments(
                                            recipient_email=target_recipient,
                                            subject=mail_subject,
                                            body_text=mail_body_auto,
                                            attachments=attachments_list
                                        )
                                        st.success(f"Email successfully dispatched to {target_recipient} with {len(attachments_list)} attachment(s)!")
                                    except Exception as mail_err:
                                        st.error(f"SMTP Transmission Failed: {str(mail_err)}")
                        st.markdown("</div>", unsafe_allow_html=True)
            except Exception as viz_err:
                st.error(f"Visualization Rendering Exception: {viz_err}")
