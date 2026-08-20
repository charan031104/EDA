import io
from datetime import datetime
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image as RLImage, Table, TableStyle, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch

def create_pdf_report(fig, df, selected_cols, chart_name, title_text, img_bytes=None):
    buf = io.BytesIO()
    doc = SimpleDocTemplate(
        buf,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=20,
        textColor=colors.HexColor('#1e1b4b'),
        spaceAfter=4
    )
    subtitle_style = ParagraphStyle(
        'DocSubTitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        textColor=colors.HexColor('#64748b'),
        spaceAfter=12
    )
    h2_style = ParagraphStyle(
        'SectionH2',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=12,
        textColor=colors.HexColor('#312e81'),
        spaceBefore=8,
        spaceAfter=6
    )
    body_style = ParagraphStyle(
        'BodyDark',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        textColor=colors.HexColor('#334155'),
        spaceAfter=4
    )
    
    story = []
    story.append(Paragraph("DataVortex AI • Analytics Report", title_style))
    story.append(Paragraph(f"Generated on {datetime.now().strftime('%B %d, %Y at %H:%M:%S')} | Target: {chart_name}", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#6366f1'), spaceAfter=12))
    
    meta_data = [
        [
            Paragraph("<b>Total Records:</b> " + str(len(df)), body_style),
            Paragraph("<b>Selected Variables:</b> " + ", ".join(selected_cols), body_style),
            Paragraph("<b>Visualization:</b> " + chart_name, body_style)
        ]
    ]
    meta_table = Table(meta_data, colWidths=[170, 210, 160])
    meta_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#f8fafc')),
        ('PADDING', (0,0), (-1,-1), 6),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#e2e8f0')),
        ('ROUNDEDCORNERS', [4, 4, 4, 4]),
    ]))
    story.append(meta_table)
    story.append(Spacer(1, 10))
    
    if img_bytes is None:
        try:
            img_bytes = fig.to_image(format="png", width=750, height=380, scale=2)
        except Exception:
            try:
                img_bytes = fig.to_image(format="png", width=750, height=380, scale=1)
            except Exception:
                img_bytes = None

    if img_bytes:
        img_buf = io.BytesIO(img_bytes)
        story.append(RLImage(img_buf, width=7.2*inch, height=3.65*inch))
        story.append(Spacer(1, 10))
    
    story.append(Paragraph("Selected Features Statistical Profile", h2_style))
    
    sub_df = df[selected_cols]
    desc_df = sub_df.describe(include='all').fillna('-')
    desc_df.reset_index(inplace=True)
    desc_df.rename(columns={'index': 'Metric'}, inplace=True)
    
    table_headers = [Paragraph(f"<b>{c}</b>", body_style) for c in desc_df.columns]
    table_rows = [table_headers]
    for _, r in desc_df.head(8).iterrows():
        row_cells = []
        for val in r:
            formatted_val = f"{val:.3f}" if isinstance(val, (int, float)) and not isinstance(val, bool) else str(val)[:22]
            row_cells.append(Paragraph(formatted_val, body_style))
        table_rows.append(row_cells)
    
    col_w = (7.2 * inch) / max(len(desc_df.columns), 1)
    stat_table = Table(table_rows, colWidths=[col_w] * len(desc_df.columns))
    stat_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#ede9fe')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('PADDING', (0,0), (-1,-1), 4),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#f8fafc')])
    ]))
    story.append(stat_table)
    
    doc.build(story)
    buf.seek(0)
    return buf.getvalue()
