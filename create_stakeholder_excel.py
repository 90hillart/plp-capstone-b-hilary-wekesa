
from pathlib import Path
import sqlite3
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent
FIGURES = ROOT / "figures"
REPORTS = ROOT / "reports"
DATABASE = ROOT / "database" / "pesapap.db"

REPORTS.mkdir(exist_ok=True)

output = REPORTS / "stakeholder_summary.xlsx"

# Read analytical outputs
csv_files = {
    "Product Performance": "product_performance.csv",
    "County Performance": "county_performance.csv",
    "Channel Performance": "channel_performance.csv",
    "RFM Segment Summary": "rfm_segment_summary.csv",
    "Monthly Performance": "monthly_performance.csv",
    "Cohort Retention": "cohort_retention.csv",
    "Experiment Summary": "experiment_summary.csv",
}

with pd.ExcelWriter(output, engine="openpyxl") as writer:
    # KPI scorecard from the cleaned SQLite database
    with sqlite3.connect(DATABASE) as conn:
        users = pd.read_sql_query(
            "SELECT COUNT(*) AS registered_users FROM users", conn
        )
        transactions = pd.read_sql_query(
            """
            SELECT
                COUNT(*) AS total_transactions,
                ROUND(SUM(amount), 2) AS total_transaction_value,
                ROUND(AVG(amount), 2) AS average_transaction_value,
                COUNT(DISTINCT user_id) AS active_customers
            FROM transactions
            """,
            conn
        )
        experiment = pd.read_sql_query(
            """
            SELECT
                "group",
                COUNT(*) AS assigned_users,
                SUM(converted) AS conversions,
                ROUND(AVG(converted) * 100, 2) AS conversion_rate_percent
            FROM experiment
            GROUP BY "group"
            ORDER BY "group"
            """,
            conn
        )

    kpi = pd.DataFrame([
        ["Registered Users", int(users.iloc[0]["registered_users"])],
        ["Total Transactions", int(transactions.iloc[0]["total_transactions"])],
        ["Total Transaction Value (KES)", transactions.iloc[0]["total_transaction_value"]],
        ["Average Transaction Value (KES)", transactions.iloc[0]["average_transaction_value"]],
        ["Active Customers", int(transactions.iloc[0]["active_customers"])],
        [
            "Transactions per Active Customer",
            round(
                transactions.iloc[0]["total_transactions"]
                / transactions.iloc[0]["active_customers"], 2
            ) if transactions.iloc[0]["active_customers"] else 0
        ],
    ], columns=["KPI", "Value"])

    kpi.to_excel(writer, sheet_name="KPI Scorecard", index=False)
    experiment.to_excel(writer, sheet_name="Experiment Results", index=False)

    # Import existing EDA outputs
    for sheet_name, filename in csv_files.items():
        path = FIGURES / filename

        if path.exists():
            df = pd.read_csv(path)
            df.to_excel(writer, sheet_name=sheet_name, index=False)
        else:
            print(f"WARNING: Missing optional file: {path}")

# Format workbook
wb = load_workbook(output)

for ws in wb.worksheets:
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions

    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill(
            fill_type="solid",
            fgColor="17365D"
        )
        cell.alignment = Alignment(
            horizontal="center",
            vertical="center"
        )

    for column_cells in ws.columns:
        max_length = 0
        column_letter = get_column_letter(column_cells[0].column)

        for cell in column_cells:
            value = str(cell.value) if cell.value is not None else ""
            max_length = max(max_length, len(value))

        ws.column_dimensions[column_letter].width = min(max_length + 4, 35)

    ws.sheet_view.showGridLines = False

wb.save(output)

print("Stakeholder Excel workbook generated successfully.")
print(f"Sheets created: {len(wb.sheetnames)}")
print(f"Saved to: {output}")
print("Sheets:", ", ".join(wb.sheetnames))
