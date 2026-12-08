
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

ROOT = Path(__file__).resolve().parent
FIGURES = ROOT / "figures"
REPORTS = ROOT / "reports"
REPORTS.mkdir(exist_ok=True)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

NAVY = RGBColor(10, 25, 47)
CYAN = RGBColor(0, 190, 220)
WHITE = RGBColor(255, 255, 255)
LIGHT = RGBColor(225, 235, 245)
GREY = RGBColor(165, 180, 195)

def add_background(slide):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0,
        prs.slide_width, prs.slide_height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = NAVY
    shape.line.fill.background()

def add_text(slide, text, x, y, w, h,
             size=22, color=WHITE, bold=False,
             align=PP_ALIGN.LEFT):
    box = slide.shapes.add_textbox(
        Inches(x), Inches(y), Inches(w), Inches(h)
    )
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.08)
    tf.margin_right = Inches(0.08)

    for i, line in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line
        p.alignment = align
        p.font.name = "Aptos"
        p.font.size = Pt(size)
        p.font.bold = bold
        p.font.color.rgb = color
        p.space_after = Pt(12)
    return box

def add_slide(title, subtitle=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide)
    add_text(slide, title, 0.65, 0.4, 12, 0.65,
             28, CYAN, True)
    if subtitle:
        add_text(slide, subtitle, 0.7, 1.15, 12, 0.5,
                 13, GREY)
    return slide

def add_bullets(slide, items, x=0.9, y=1.8,
                w=11.5, size=21):
    text = "\n".join("• " + item for item in items)
    add_text(slide, text, x, y, w, 4.8, size, LIGHT)

def add_image_slide(title, filename, explanation):
    slide = add_slide(title, explanation)
    path = FIGURES / filename
    if path.exists():
        slide.shapes.add_picture(
            str(path), Inches(1.0), Inches(1.8),
            width=Inches(11.3), height=Inches(4.9)
        )
    else:
        add_text(slide, f"Chart unavailable: {filename}",
                 1, 3, 10, 1, 20, WHITE)
    return slide

# 1. Title
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)
add_text(slide, "PESAPAP", 1, 1.3, 11, 0.8,
         38, CYAN, True, PP_ALIGN.CENTER)
add_text(slide, "GROWTH ANALYTICS", 1, 2.2, 11, 0.8,
         32, WHITE, True, PP_ALIGN.CENTER)
add_text(slide,
         "Customer Behaviour | Retention | Transaction Growth",
         1, 3.2, 11, 0.6, 19, LIGHT, False, PP_ALIGN.CENTER)
add_text(slide,
         "Capstone Project — Track B: Fintech and Mobile Money\n"
         "Prepared by Hillary Wekesa | December 2026",
         1, 5.2, 11, 0.9, 16, GREY, False, PP_ALIGN.CENTER)

# 2. Business problem
slide = add_slide("01 | BUSINESS PROBLEM")
add_bullets(slide, [
    "Digital payment platforms must acquire customers and keep them active.",
    "Weak visibility into transaction behaviour can lead to ineffective growth investment.",
    "Management needs evidence on customer value, retention, product activity and acquisition.",
    "The project translates synthetic customer and transaction data into actionable insights."
])

# 3. Project objectives
slide = add_slide("02 | ANALYTICAL OBJECTIVES")
add_bullets(slide, [
    "Evaluate transaction volume and value over time.",
    "Compare product, county and acquisition-channel performance.",
    "Identify customer value segments through RFM analysis.",
    "Measure transactional cohort retention.",
    "Evaluate onboarding conversion differences through statistical testing."
])

# 4. Methodology
slide = add_slide("03 | DATA AND METHODOLOGY")
add_bullets(slide, [
    "Synthetic datasets: 3,000 users, 12,000 transactions and 3,000 experiment records.",
    "Python: pandas, NumPy, Matplotlib, Seaborn and SciPy.",
    "Data quality: accuracy, completeness, consistency, validity, uniqueness and timeliness.",
    "SQLite: joins, aggregations, CTEs, ranking and cohort analysis.",
    "Statistical evaluation: two-proportion z-test and chi-square test."
], size=19)

# 5. Transaction volume
add_image_slide(
    "04 | TRANSACTION VOLUME",
    "monthly_transaction_volume.png",
    "Monthly transaction activity and changes in platform usage."
)

# 6. Transaction value
add_image_slide(
    "05 | TRANSACTION VALUE",
    "monthly_transaction_value.png",
    "Monthly value generated through platform transactions."
)

# 7. Customer and market performance
add_image_slide(
    "06 | CUSTOMER AND MARKET SEGMENTS",
    "customer_rfm_segments.png",
    "RFM analysis helps distinguish high-value, regular and at-risk customers."
)

# 8. Retention
add_image_slide(
    "07 | CUSTOMER RETENTION",
    "monthly_cohort_retention.png",
    "Cohort analysis tracks continued transactional activity after the first observed transaction."
)

# 9. Experiment
slide = add_slide("08 | ONBOARDING EXPERIMENT")
add_bullets(slide, [
    "Group A conversion: 10.46%.",
    "Group B conversion: 13.81%.",
    "Absolute conversion improvement: approximately 3.34 percentage points.",
    "Two-proportion z-test p-value: 0.005168.",
    "Chi-square p-value: 0.006134.",
    "Both tests indicate a statistically significant difference at α = 0.05.",
    "Group B is the stronger-performing variant in this synthetic experiment."
], size=18)

# 10. Recommendations and limitations
slide = add_slide("09 | RECOMMENDATIONS AND NEXT STEPS")
add_bullets(slide, [
    "Validate the Group B onboarding experience before wider implementation.",
    "Use cohort and RFM insights to design targeted retention campaigns.",
    "Compare acquisition channels using customer activity and value.",
    "Monitor transaction volume, value, active customers and conversion regularly.",
    "Validate findings using real operational data before making business decisions.",
    "Limitation: synthetic data and experiment results do not represent actual platform performance."
], size=18)

output = REPORTS / "slides.pptx"
prs.save(output)

print("Presentation generated successfully.")
print(f"Slides created: {len(prs.slides)}")
print(f"Saved to: {output}")
