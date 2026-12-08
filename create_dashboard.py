
from pathlib import Path
from importlib import import_module
import sqlite3
try:
  pd = import_module("pandas")
except ModuleNotFoundError as exc:
  if exc.name == "pandas":
    raise SystemExit(
      "Pandas is required to generate the dashboard. "
      "Install it with: python -m pip install pandas"
    ) from exc
  raise

try:
  px = import_module("plotly.express")
except ModuleNotFoundError as exc:
  if exc.name == "plotly":
    raise SystemExit(
      "Plotly is required to generate the dashboard. "
      "Install it with: python -m pip install plotly"
    ) from exc
  raise

ROOT = Path(__file__).resolve().parent
DB_PATH = ROOT / "database" / "pesapap.db"
OUTPUT_DIR = ROOT / "dashboard"
OUTPUT_DIR.mkdir(exist_ok=True)
OUTPUT_FILE = OUTPUT_DIR / "index.html"

if not DB_PATH.exists():
    raise FileNotFoundError(
        f"Database not found: {DB_PATH}. Run notebooks/01_cleaning.ipynb first."
    )

with sqlite3.connect(DB_PATH) as conn:
    users = pd.read_sql_query("SELECT * FROM users", conn)
    transactions = pd.read_sql_query("SELECT * FROM transactions", conn)
    experiment = pd.read_sql_query("SELECT * FROM experiment", conn)

transactions["txn_date"] = pd.to_datetime(transactions["txn_date"])
transactions["amount"] = pd.to_numeric(transactions["amount"])

total_value = transactions["amount"].sum()
total_transactions = len(transactions)
active_customers = transactions["user_id"].nunique()
average_value = transactions["amount"].mean()

monthly = (
    transactions.assign(month=transactions["txn_date"].dt.to_period("M").astype(str))
    .groupby("month", as_index=False)
    .agg(transaction_value=("amount", "sum"),
         transaction_count=("txn_id", "count"))
)

product = (
    transactions.groupby("product", as_index=False)
    .agg(transaction_value=("amount", "sum"),
         transaction_count=("txn_id", "count"))
    .sort_values("transaction_value", ascending=False)
)

county = (
    transactions.merge(users[["user_id", "county"]], on="user_id", how="left")
    .groupby("county", as_index=False)
    .agg(transaction_value=("amount", "sum"),
         transaction_count=("txn_id", "count"))
    .sort_values("transaction_value", ascending=False)
)

channel = (
    transactions.merge(
        users[["user_id", "acquisition_channel"]], on="user_id", how="left"
    )
    .groupby("acquisition_channel", as_index=False)
    .agg(transaction_value=("amount", "sum"),
         active_customers=("user_id", "nunique"))
    .sort_values("transaction_value", ascending=False)
)

experiment_summary = (
    experiment.groupby("group", as_index=False)
    .agg(users=("user_id", "count"), conversions=("converted", "sum"))
)
experiment_summary["conversion_rate"] = (
    experiment_summary["conversions"] / experiment_summary["users"] * 100
)

cohort_file = ROOT / "figures" / "cohort_retention.csv"
if cohort_file.exists():
    cohort = pd.read_csv(cohort_file)
else:
    cohort = pd.DataFrame()

# Theme
background = "#07111F"
panel = "#101E31"
cyan = "#22D3EE"
purple = "#A78BFA"
text_color = "#E5EEF8"

def style(fig, height=380):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor=background,
        plot_bgcolor=panel,
        font=dict(color=text_color, family="Arial"),
        margin=dict(l=35, r=25, t=55, b=40),
        height=height,
        legend=dict(orientation="h", y=-0.2),
        title_font=dict(size=17)
    )
    return fig

fig_monthly = px.bar(
  monthly, x="month", y="transaction_count",
  title="Monthly Transaction Count",
  labels={"month": "Month", "transaction_count": "Transactions"}
)
style(fig_monthly)

fig_monthly_value = px.line(
  monthly, x="month", y="transaction_value",
  markers=True, title="Monthly Transaction Value",
  labels={"month": "Month", "transaction_value": "Value (KES)"}
)
fig_monthly_value.update_traces(line_color=purple, line_width=3)
style(fig_monthly_value)

fig_product = px.bar(
    product, x="product", y="transaction_value",
    color="product", title="Transaction Value by Product",
    labels={"product": "Product", "transaction_value": "Value (KES)"}
)
style(fig_product)

fig_county = px.bar(
    county, x="county", y="transaction_value",
    color="transaction_value", title="Transaction Value by County",
    labels={"county": "County", "transaction_value": "Value (KES)"}
)
style(fig_county)

fig_channel = px.bar(
    channel, x="acquisition_channel", y="transaction_value",
    color="acquisition_channel", title="Acquisition Channel Performance",
    labels={"acquisition_channel": "Channel", "transaction_value": "Value (KES)"}
)
style(fig_channel)

fig_experiment = px.bar(
    experiment_summary, x="group", y="conversion_rate",
    color="group", text_auto=".2f",
    title="Onboarding Experiment Conversion Rate",
    labels={"group": "Experiment group", "conversion_rate": "Conversion (%)"}
)
style(fig_experiment)

fig_amount = px.histogram(
    transactions, x="amount", nbins=35,
    title="Transaction Amount Distribution",
    labels={"amount": "Transaction amount (KES)"}
)
style(fig_amount)

cohort_html = ""
if not cohort.empty:
    cohort_html = (
        "<section class='panel'><h2>Monthly Cohort Retention</h2>"
        "<p>Based on observed transaction activity.</p>"
        + cohort.to_html(index=False, classes="data-table", border=0)
        + "</section>"
    )
else:
    cohort_html = (
        "<section class='panel'><h2>Monthly Cohort Retention</h2>"
        "<p>Cohort output not found. Run the EDA notebook first.</p></section>"
    )

charts = [
  fig_monthly, fig_monthly_value, fig_product, fig_county,
    fig_channel, fig_experiment, fig_amount
]

chart_html = "\n".join(
    f"<section class='panel'>{fig.to_html(full_html=False, include_plotlyjs='cdn' if i == 0 else False)}</section>"
    for i, fig in enumerate(charts)
)

html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>PesaPap Growth Analytics</title>
<style>
:root {{
  color-scheme: dark;
}}
* {{ box-sizing: border-box; }}
body {{
  margin: 0;
  background: {background};
  color: {text_color};
  font-family: Arial, sans-serif;
}}
header {{
  padding: 35px 5%;
  background: linear-gradient(120deg, #10243b, #17264b);
  border-bottom: 1px solid #263b55;
}}
header h1 {{ margin: 0 0 10px; font-size: 30px; }}
header p {{ color: #b8c9dd; margin: 0; }}
main {{ max-width: 1400px; margin: auto; padding: 25px; }}
.kpis {{
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
  gap: 16px;
  margin-bottom: 22px;
}}
.kpi, .panel {{
  background: {panel};
  border: 1px solid #263b55;
  border-radius: 13px;
  padding: 20px;
}}
.kpi span {{ color: #a9bbd0; font-size: 13px; }}
.kpi h2 {{ color: {cyan}; margin: 12px 0 0; font-size: 25px; }}
.grid {{
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
  gap: 18px;
}}
.panel h2 {{ font-size: 18px; }}
.data-table {{
  width: 100%;
  border-collapse: collapse;
  font-size: 13px;
}}
.data-table th, .data-table td {{
  text-align: left;
  padding: 10px;
  border-bottom: 1px solid #263b55;
}}
footer {{
  text-align: center;
  padding: 25px;
  color: #91a6bd;
  font-size: 12px;
}}
@media(max-width: 520px) {{
  main {{ padding: 12px; }}
  .grid {{ grid-template-columns: 1fr; }}
}}
</style>
</head>
<body>
<header>
  <h1>PesaPap Growth Analytics</h1>
  <p>Digital payments performance, customer engagement and growth intelligence</p>
</header>
<main>
  <section class="kpis">
    <div class="kpi"><span>Total Transaction Value</span>
      <h2>KES {total_value:,.0f}</h2></div>
    <div class="kpi"><span>Total Transactions</span>
      <h2>{total_transactions:,}</h2></div>
    <div class="kpi"><span>Active Customers</span>
      <h2>{active_customers:,}</h2></div>
    <div class="kpi"><span>Average Transaction Value</span>
      <h2>KES {average_value:,.2f}</h2></div>
  </section>
  <section class="grid">
    <div class="panel">{chart_html.split('</div>')[0]}</div>
  </section>
  {chart_html}
  {cohort_html}
</main>
<footer>
  PesaPap Growth Analytics | Educational capstone | Synthetic data only
</footer>
</body>
</html>
"""

OUTPUT_FILE.write_text(html, encoding="utf-8")
print(f"Dashboard generated successfully: {OUTPUT_FILE}")