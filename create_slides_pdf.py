
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak,
    Image,
    Table,
    TableStyle,
    KeepTogether,
)

ROOT = Path(__file__).resolve().parent
FIGURES = ROOT / "figures"
REPORTS = ROOT / "reports"

REPORTS.mkdir(exist_ok=True)

OUTPUT = REPORTS / "slides.pdf"

PAGE_SIZE = landscape(A4)
PAGE_WIDTH, PAGE_HEIGHT = PAGE_SIZE

NAVY = colors.HexColor("#0A192F")
CYAN = colors.HexColor("#00BEDC")
LIGHT = colors.HexColor("#E8EEF5")
GREY = colors.HexColor("#64748B")

styles = getSampleStyleSheet()

styles.add(ParagraphStyle(
    name="CoverTitle",
    parent=styles["Title"],
    fontName="Helvetica-Bold",
    fontSize=34,
    leading=42,
    textColor=NAVY,
    alignment=TA_CENTER,
    spaceAfter=18,
))

styles.add(ParagraphStyle(
    name="CoverSubtitle",
    parent=styles["Normal"],
    fontSize=17,
    leading=24,
    textColor=GREY,
    alignment=TA_CENTER,
))

styles.add(ParagraphStyle(
    name="SlideTitle",
    parent=styles["Heading1"],
    fontName="Helvetica-Bold",
    fontSize=23,
    leading=28,
    textColor=NAVY,
    spaceAfter=14,
))

styles.add(ParagraphStyle(
    name="SlideBody",
    parent=styles["BodyText"],
    fontSize=15,
    leading=23,
    textColor=colors.HexColor("#243447"),
    spaceAfter=12,
))

styles.add(ParagraphStyle(
    name="SmallNote",
    parent=styles["Normal"],
    fontSize=10,
    leading=14,
    textColor=GREY,
))

story = []

def add_title(number, title):
    story.append(Paragraph(
        f"{number} | {title}",
        styles["SlideTitle"]
    ))
    story.append(Spacer(1, 0.15 * inch))

def add_bullets(items):
    for item in items:
        story.append(Paragraph(
            f"&bull;&nbsp; {item}",
            styles["SlideBody"]
        ))

def add_chart(filename, caption):
    path = FIGURES / filename

    if path.exists():
        chart = Image(str(path))
        chart._restrictSize(
            PAGE_WIDTH - 1.5 * inch,
            PAGE_HEIGHT - 2.2 * inch
        )
        chart.hAlign = "CENTER"
        story.append(chart)
        story.append(Spacer(1, 0.12 * inch))
        story.append(Paragraph(caption, styles["SmallNote"]))
    else:
        story.append(Paragraph(
            f"Chart unavailable: {filename}",
            styles["SlideBody"]
        ))

def add_footer(canvas, document):
    canvas.saveState()
    canvas.setStrokeColor(CYAN)
    canvas.setLineWidth(2)
    canvas.line(
        0.5 * inch,
        0.45 * inch,
        PAGE_WIDTH - 0.5 * inch,
        0.45 * inch
    )
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(GREY)
    canvas.drawString(
        0.55 * inch,
        0.25 * inch,
        "PesaPap Growth Analytics | Hillary Wekesa"
    )
    canvas.drawRightString(
        PAGE_WIDTH - 0.55 * inch,
        0.25 * inch,
        f"Page {document.page}"
    )
    canvas.restoreState()

# ------------------------------------------------------------
# SLIDE 1: COVER
# ------------------------------------------------------------

story.append(Spacer(1, 1.1 * inch))
story.append(Paragraph("PESAPAP", styles["CoverTitle"]))
story.append(Paragraph("GROWTH ANALYTICS", styles["CoverTitle"]))
story.append(Spacer(1, 0.2 * inch))

story.append(Paragraph(
    "Customer Behaviour | Retention | Transaction Growth",
    styles["CoverSubtitle"]
))

story.append(Spacer(1, 0.8 * inch))

story.append(Paragraph(
    "Capstone Project — Track B: Fintech and Mobile Money<br/>"
    "Prepared by Hillary Wekesa<br/>"
    "December 2026",
    styles["CoverSubtitle"]
))

story.append(PageBreak())

# ------------------------------------------------------------
# SLIDE 2: BUSINESS PROBLEM
# ------------------------------------------------------------

add_title("01", "BUSINESS PROBLEM")

add_bullets([
    "Digital payment platforms must acquire customers and keep them active.",
    "Weak visibility into transaction behaviour can lead to ineffective growth investment.",
    "Management needs evidence on customer value, retention, product activity and acquisition.",
    "This project translates synthetic customer and transaction data into actionable insights."
])

story.append(PageBreak())

# ------------------------------------------------------------
# SLIDE 3: ANALYTICAL OBJECTIVES
# ------------------------------------------------------------

add_title("02", "ANALYTICAL OBJECTIVES")

add_bullets([
    "Evaluate transaction volume and value over time.",
    "Compare product, county and acquisition-channel performance.",
    "Identify customer value segments through RFM analysis.",
    "Measure transactional cohort retention.",
    "Evaluate onboarding conversion differences through statistical testing."
])

story.append(PageBreak())

# ------------------------------------------------------------
# SLIDE 4: DATA AND METHODOLOGY
# ------------------------------------------------------------

add_title("03", "DATA AND METHODOLOGY")

add_bullets([
    "Synthetic datasets: 3,000 users, 12,000 transactions and 3,000 experiment records.",
    "Python tools: pandas, NumPy, Matplotlib, Seaborn and SciPy.",
    "Data-quality assessment: accuracy, completeness, consistency, validity, uniqueness and timeliness.",
    "SQLite analysis: joins, aggregations, CTEs, ranking and cohort analysis.",
    "Statistical evaluation: two-proportion z-test and chi-square test."
])

story.append(PageBreak())

# ------------------------------------------------------------
# SLIDE 5: TRANSACTION VOLUME
# ------------------------------------------------------------

add_title("04", "TRANSACTION VOLUME")
add_chart(
    "monthly_transaction_volume.png",
    "Monthly transaction activity and changes in platform usage."
)

story.append(PageBreak())

# ------------------------------------------------------------
# SLIDE 6: TRANSACTION VALUE
# ------------------------------------------------------------

add_title("05", "TRANSACTION VALUE")
add_chart(
    "monthly_transaction_value.png",
    "Monthly value generated through platform transactions."
)

story.append(PageBreak())

# ------------------------------------------------------------
# SLIDE 7: CUSTOMER SEGMENTATION
# ------------------------------------------------------------

add_title("06", "CUSTOMER AND MARKET SEGMENTS")
add_chart(
    "customer_rfm_segments.png",
    "RFM analysis distinguishes customer value and engagement segments."
)

story.append(PageBreak())

# ------------------------------------------------------------
# SLIDE 8: RETENTION
# ------------------------------------------------------------

add_title("07", "CUSTOMER RETENTION")
add_chart(
    "monthly_cohort_retention.png",
    "Cohort analysis tracks transactional activity after the first observed transaction."
)

story.append(PageBreak())

# ------------------------------------------------------------
# SLIDE 9: EXPERIMENT
# ------------------------------------------------------------

add_title("08", "ONBOARDING EXPERIMENT")

experiment_data = [
    ["Metric", "Group A", "Group B"],
    ["Conversion rate", "10.46%", "13.81%"],
    ["Absolute improvement", "—", "+3.34 percentage points"],
    ["Z-test p-value", "—", "0.005168"],
    ["Chi-square p-value", "—", "0.006134"],
]

table = Table(
    experiment_data,
    colWidths=[2.7 * inch, 2.0 * inch, 3.5 * inch]
)

table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), NAVY),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("BACKGROUND", (0, 1), (-1, -1), LIGHT),
    ("TEXTCOLOR", (0, 1), (-1, -1), NAVY),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.white),
    ("PADDING", (0, 0), (-1, -1), 12),
    ("ALIGN", (1, 1), (-1, -1), "CENTER"),
]))

story.append(table)
story.append(Spacer(1, 0.3 * inch))

add_bullets([
    "Both statistical test p-values are below the 0.05 significance threshold.",
    "The results indicate a statistically significant difference in conversion rates.",
    "Group B is the stronger-performing variant in this synthetic experiment.",
    "Further validation is recommended before wider implementation."
])

story.append(PageBreak())

# ------------------------------------------------------------
# SLIDE 10: RECOMMENDATIONS AND LIMITATIONS
# ------------------------------------------------------------

add_title("09", "RECOMMENDATIONS AND NEXT STEPS")

add_bullets([
    "Validate the Group B onboarding experience before wider implementation.",
    "Use cohort and RFM insights to design targeted retention campaigns.",
    "Compare acquisition channels using customer activity and value.",
    "Monitor transaction volume, value, active customers and conversion regularly.",
    "Validate findings using real operational data before making business decisions.",
    "Limitation: synthetic data and experiment results do not represent actual platform performance."
])

story.append(Spacer(1, 0.3 * inch))
story.append(Paragraph(
    "Conclusion: PesaPap Growth Analytics demonstrates how data preparation, "
    "SQL, Python, statistical testing and visual reporting can support "
    "evidence-based customer-growth decisions.",
    styles["SlideBody"]
))

# Build PDF
document = SimpleDocTemplate(
    str(OUTPUT),
    pagesize=PAGE_SIZE,
    rightMargin=0.65 * inch,
    leftMargin=0.65 * inch,
    topMargin=0.55 * inch,
    bottomMargin=0.7 * inch,
    title="PesaPap Growth Analytics Presentation",
    author="Hillary Wekesa"
)

document.build(
    story,
    onFirstPage=add_footer,
    onLaterPages=add_footer
)

print("PDF presentation generated successfully.")
print(f"Saved to: {OUTPUT}")
