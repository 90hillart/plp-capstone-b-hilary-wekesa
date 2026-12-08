
# PesaPap Growth Analytics

## Project Overview

PesaPap Growth Analytics is a data analytics capstone project focused on understanding customer behaviour, transaction performance, acquisition effectiveness, and customer retention for a fictional Kenyan digital payments platform.

The project uses synthetic data to demonstrate a reproducible analytics workflow involving data generation, data quality assessment, cleaning, exploratory data analysis, SQL analysis, statistical testing, KPI reporting, and stakeholder communication.

## Business Problem

Digital payment platforms need to understand what drives customer acquisition, transaction growth, and long-term engagement. Without reliable analysis, growth teams may allocate resources to underperforming acquisition channels, overlook valuable customer segments, or fail to identify retention challenges.

PesaPap Growth Analytics addresses this problem by analysing transaction activity, customer characteristics, acquisition channels, product performance, and an onboarding experiment.

## Primary Stakeholder

**Head of Growth and Customer Experience**

### Business Decision

Determine how to allocate growth investments across acquisition channels, customer segments, and engagement strategies to improve customer retention and transaction growth.

## Analytical Questions

1. How do transaction volume and transaction value change over time?
2. Which counties and payment products contribute most to transaction activity?
3. Which acquisition channels attract valuable and active customers?
4. How does customer retention change across monthly transaction cohorts?
5. Which customers are high-value, at risk, or require re-engagement?
6. Does the onboarding experiment produce a measurable improvement in conversion?

## Key Findings

### Onboarding Experiment

The experiment analysis produced the following results:

| Metric | Group A | Group B |
|---|---:|---:|
| Conversion rate | 10.46% | 13.81% |

- Absolute conversion lift: **3.34 percentage points**.
- Two-proportion z-test p-value: **0.005168**.
- Chi-square test p-value: **0.006134**.
- Significance threshold: **0.05**.

Both statistical tests indicate a statistically significant difference between the two groups. Group B recorded the higher conversion rate.

The business should consider further evaluation of the Group B approach, including implementation costs, experiment design, and continued monitoring before wider rollout.

### Data Quality

The project assesses six data quality dimensions:

- Accuracy
- Completeness
- Consistency
- Validity
- Uniqueness
- Timeliness

The cleaning process documents detected issues and the corrective actions applied.

## Key Performance Indicators

The project evaluates:

- Total transaction value
- Total transaction count
- Active customers
- Average transaction value
- Transactions per customer
- Overall conversion rate
- Monthly cohort retention

KPI definitions and calculated results are documented in the analysis notebook and stakeholder workbook.

## Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Statsmodels
- SQLite
- SQL
- Jupyter Notebook
- Excel
- PowerPoint
- ReportLab

## Repository Structure

```text
plp-capstone-b-hillary-wekesa/
│
<<<<<<< HEAD
├── data/
│   ├── users.csv
│   ├── transactions.csv
│   ├── experiment.csv
│   └── README.md
│
├── database/
│   └── pesapap.db
│
├── figures/
│   ├── charts
│   └── analytical CSV outputs
=======
├── README.md
├── requirements.txt
├── generate_data.py
│
├── data/
│   ├── README.md
│   ├── users.csv
│   ├── transactions.csv
│   └── experiment.csv
│
├── src/
│   └── cleaning.py
>>>>>>> 4b43ecdb36e6cdf18c2473bcdfcc6467d1604d0e
│
├── notebooks/
│   ├── 01_cleaning.ipynb
│   ├── 02_eda.ipynb
│   └── 03_analysis.ipynb
│
<<<<<<< HEAD
├── reports/
│   ├── dashboard.png
│   ├── kpi_scorecard.png
│   ├── executive_summary.md
│   ├── stakeholder_summary.xlsx
│   ├── slides.pdf
│   ├── slides.pptx
│   ├── cleaning_log.csv
│   ├── cleaning_comparison.csv
│   └── data_quality_audit.csv
│
├── sql/
│   └── queries.sql
│
├── src/
│   └── cleaning.py
│
├── generate_data.py
├── create_visual_report.py
├── create_slides.py
├── create_slides_pdf.py
├── create_stakeholder_excel.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/90hillart/plp-capstone-b-hillary-wekesa.git
cd plp-capstone-b-hillary-wekesa
```

### 2. Create a virtual environment

Windows:

```powershell
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Generate the synthetic datasets
=======
├── sql/
│   └── queries.sql
│
└── reports/
    ├── executive_summary.pdf
    ├── visual_report.pdf
    ├── slides.pdf
    └── stakeholder_summary.xlsx
```

## 10. Technologies Used

| Technology | Application |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data manipulation |
| NumPy | Dataset generation and numerical computation |
| Matplotlib | Data visualisation |
| Seaborn | Statistical visualisation |
| SQLite | Relational database and SQL analysis |
| SQL | Business queries and analytical aggregations |
| Jupyter Notebook | Reproducible analytical workflow |
| SciPy | Statistical hypothesis testing |
| OpenPyXL | Excel report generation |
| Looker Studio | Interactive business intelligence dashboard |

## 11. How to Run the Project

### Step 1: Clone the repository

```bash
git clone https://github.com/90hillart/plp-capstone-b-hillary-wekesa.git
```

### Step 2: Navigate into the project

```bash
cd plp-capstone-b-hillary-wekesa
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Generate the datasets
>>>>>>> 4b43ecdb36e6cdf18c2473bcdfcc6467d1604d0e

```bash
python generate_data.py
```

<<<<<<< HEAD
This generates the following datasets in the `data/` directory:

- `users.csv`
- `transactions.csv`
- `experiment.csv`

### 5. Run the notebooks in order

Launch Jupyter:
=======
### Step 7: Execute the analytical workflow

Open Jupyter Notebook:
>>>>>>> 4b43ecdb36e6cdf18c2473bcdfcc6467d1604d0e

```bash
jupyter notebook
```

<<<<<<< HEAD
Execute the notebooks in this sequence:
=======
Execute the notebooks in the following order:
>>>>>>> 4b43ecdb36e6cdf18c2473bcdfcc6467d1604d0e

1. `notebooks/01_cleaning.ipynb`
2. `notebooks/02_eda.ipynb`
3. `notebooks/03_analysis.ipynb`

<<<<<<< HEAD
The first notebook performs data quality assessment, cleaning, and SQLite database preparation. The subsequent notebooks perform exploratory and advanced analysis.

### 6. Generate stakeholder deliverables

After completing the notebooks, run:

```bash
python create_visual_report.py
python create_slides.py
python create_slides_pdf.py
python create_stakeholder_excel.py
```

Generated reports and presentations are stored in the `reports/` directory.

## Dashboard and Reports

**Static dashboard:** `reports/dashboard.png`

**KPI scorecard:** `reports/kpi_scorecard.png`

**Executive summary:** `reports/executive_summary.md`

**Stakeholder workbook:** `reports/stakeholder_summary.xlsx`

**Presentation:** `reports/slides.pdf`

**Live dashboard:** Add the published Looker Studio, Power BI, or Tableau dashboard URL here when available.

## Methodology

The project follows a structured analytics workflow:

1. Synthetic data generation.
2. Data profiling and six-dimension quality assessment.
3. Data cleaning and cleaning-log generation.
4. SQLite database preparation.
5. Exploratory data analysis.
6. SQL-based performance analysis.
7. Customer segmentation and cohort retention analysis.
8. Statistical hypothesis testing.
9. KPI development and stakeholder reporting.

## Ethics, Privacy, and Limitations

All datasets used in this project are synthetic and generated for educational and analytical purposes. They do not contain real customer records or actual mobile-money transactions.

The findings demonstrate analytical methods and should not be interpreted as evidence of actual PesaPap customer behaviour or real-world business performance.

Cohort retention is based on observed transaction activity and should be interpreted as transactional retention rather than proof of continued account ownership.

## Success Criteria

The project aims to:

- Produce reusable and reproducible data-cleaning processes.
- Demonstrate SQL joins, aggregations, CTEs, and window functions.
- Generate meaningful exploratory and statistical insights.
- Define measurable business KPIs.
- Communicate findings through stakeholder-ready reports and presentations.
- Provide actionable, evidence-based growth recommendations.

## Author

**Hillary Wekesa**

GitHub: [90hillart](https://github.com/90hillart)

Project: PesaPap Growth Analytics

**Programme:** 1 Million Devs for Africa — Data Analysis Capstone
=======
Execute the SQL statements in:

```text
sql/queries.sql
```

The complete workflow should reproduce the cleaned datasets, SQLite database, analytical results and supporting visualisations.

## 12. Dashboard and Reports

**Interactive Dashboard:** To be published — Looker Studio.

**Visual Report:** `reports/visual_report.pdf`

**Executive Summary:** `reports/executive_summary.pdf`

**Presentation Slides:** `reports/slides.pdf`

**Stakeholder Excel Report:** `reports/stakeholder_summary.xlsx`

Dashboard and report links will be updated after final publication.

## 13. Expected Business Impact

The analysis is intended to help PesaPap management:

- Improve customer acquisition investment decisions.
- Identify high-value and potentially declining customer segments.
- Develop targeted customer-retention strategies.
- Monitor transaction growth and customer engagement.
- Evaluate the effectiveness of onboarding interventions.
- Establish a consistent, evidence-based business performance monitoring framework.

These are intended outcomes, not claims of measured financial impact.

## 14. Limitations

- The dataset is synthetic and does not represent actual PesaPap customer behaviour.
- The available observation period limits long-term retention conclusions.
- Customer lifetime value is an observed transaction-value proxy, not a complete profitability measure.
- The onboarding experiment's conclusions depend on the experimental design and sample characteristics.
- Statistical relationships should not automatically be interpreted as causal effects.
- Recommendations require validation using real operational data before implementation.

## 15. Author

**Hillary Wekesa**

PLP Data Analysis Capstone  
Track B — Fintech and Mobile Money

GitHub: https://github.com/90hillart

---

*This project is developed for educational purposes as part of the PLP Data Analysis Capstone Programme.*
>>>>>>> 4b43ecdb36e6cdf18c2473bcdfcc6467d1604d0e
