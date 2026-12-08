
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

# Project directories
ROOT = Path(__file__).resolve().parent
FIGURES = ROOT / "figures"
REPORTS = ROOT / "reports"

REPORTS.mkdir(exist_ok=True)

# Select existing project visualisations
charts = [
    ("Monthly Transaction Volume", "monthly_transaction_volume.png"),
    ("Monthly Transaction Value", "monthly_transaction_value.png"),
    ("County Performance", "transaction_value_by_county.png"),
    ("Product Performance", "transaction_value_by_product.png"),
    ("Acquisition Channel Performance", "transaction_value_by_acquisition_channel.png"),
    ("Customer RFM Segmentation", "customer_rfm_segments.png"),
    ("Monthly Cohort Retention", "monthly_cohort_retention.png"),
    ("Onboarding Experiment Results", "ab_test_conversion_rates.png"),
]

# Create a landscape dashboard
fig, axes = plt.subplots(2, 4, figsize=(22, 12))
fig.suptitle(
    "PESAPAP GROWTH ANALYTICS\nStakeholder Performance Dashboard",
    fontsize=22,
    fontweight="bold",
    y=0.98
)

for ax, (title, filename) in zip(axes.flat, charts):
    image_path = FIGURES / filename

    if image_path.exists():
        image = mpimg.imread(image_path)
        ax.imshow(image)
        ax.set_title(title, fontsize=12, fontweight="bold", pad=10)
        ax.axis("off")
    else:
        ax.text(
            0.5, 0.5,
            f"Missing chart:\n{filename}",
            ha="center",
            va="center",
            fontsize=10
        )
        ax.set_title(title, fontsize=12)
        ax.axis("off")

plt.tight_layout(rect=[0, 0, 1, 0.94])

output_path = REPORTS / "dashboard.png"
plt.savefig(output_path, dpi=250, bbox_inches="tight")
plt.close()

print("Visual report generated successfully.")
print(f"Saved to: {output_path}")
