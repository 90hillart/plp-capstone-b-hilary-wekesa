# PesaPap Growth Analytics — Dataset Documentation

## 1. Dataset Overview

This directory contains the synthetic datasets used in the PesaPap Growth Analytics capstone project.

The datasets simulate customer registration, mobile-money transactions and onboarding experiment outcomes within a fictional Kenyan fintech platform.

The data was generated using Python, Pandas and NumPy to support reproducible data cleaning, SQL analysis, exploratory data analysis, customer segmentation, cohort retention analysis and statistical testing.

**Dataset source:** Original synthetic dataset generated using `generate_data.py`.

**Dataset author:** Hillary Wekesa.

**Sector:** Fintech and Mobile Money.

**Generation date:** 7 December 2026.

**Licence:** Original educational synthetic dataset. No external dataset licence applies. The generated files are provided for educational and analytical use.

## 2. Dataset Inventory

| File | Records | Grain | Primary key |
|---|---:|---|---|
| users.csv | 3,000 | One record per registered customer | user_id |
| transactions.csv | 12,000 | One record per financial transaction | txn_id |
| experiment.csv | 3,000 | One record per experiment participant | user_id |

Total records: **18,000**.

## 3. Data Dictionary

### 3.1 users.csv

Contains customer registration and acquisition information.

| Field | Data type | Description |
|---|---|---|
| user_id | Integer | Unique synthetic customer identifier |
| signup_date | Date | Customer registration date |
| county | String | County associated with the customer |
| acquisition_channel | String | Channel through which the customer was acquired |

**Table grain:** One row per customer.

### 3.2 transactions.csv

Contains the simulated financial transaction history.

| Field | Data type | Description |
|---|---|---|
| txn_id | Integer | Unique transaction identifier |
| user_id | Integer | Customer associated with the transaction |
| txn_date | Date | Date the transaction occurred |
| product | String | Financial service or product used |
| amount | Numeric | Transaction amount in Kenyan Shillings (KES) |

**Table grain:** One row per transaction.

### 3.3 experiment.csv

Contains onboarding experiment assignments and conversion outcomes.

| Field | Data type | Description |
|---|---|---|
| user_id | Integer | Customer participating in the experiment |
| group | String | Experiment group A or B |
| converted | Integer | Conversion outcome: 1 = converted, 0 = not converted |

**Table grain:** One row per experiment participant.

## 4. Data Relationships

The three datasets are related through the `user_id` field.

```text
              USERS
             users.csv
             user_id
                |
          +-----+-----+
          |           |
          |           |
     TRANSACTIONS  EXPERIMENT
  transactions.csv experiment.csv
       user_id        user_id
```

- `users.user_id` is the primary customer identifier.
- `transactions.user_id` references the customer table.
- `experiment.user_id` references the customer table.
- `experiment.user_id` is unique within the experiment dataset.

These relationships support relational queries, customer-level aggregations and cohort analysis.

## 5. Data Generation Methodology

The datasets are generated using the script located at the repository root:

`generate_data.py`

The generator uses NumPy's random number generator with seed **77** to ensure reproducibility.

The simulated environment includes five Kenyan counties:

- Nairobi
- Mombasa
- Kisumu
- Nakuru
- Eldoret

Customer acquisition channels include:

- Referral
- Social
- Agent
- Search

The simulated financial products include:

- Airtime
- Bill Pay
- Send Money
- Merchant Pay

Transaction amounts are generated using a log-normal distribution to represent positively skewed financial transaction values.

The onboarding experiment contains two groups:

- Group A: Existing onboarding process.
- Group B: Alternative onboarding process.

The generator uses simulated conversion probabilities of 11% for Group A and 14% for Group B. These are generation assumptions, not observed real-world conversion rates.

## 6. Data Quality Considerations

The generated datasets are intended to support a realistic data-quality audit.

Potential quality issues include:

- Transactions dated before customer registration.
- Skewed transaction amounts.
- Unequal distributions across counties and acquisition channels.
- Differences in group conversion rates due to random sampling.

These issues will be investigated and documented in `notebooks/01_cleaning.ipynb`.

The original CSV files are retained as raw data. Cleaning and transformation will be performed through the reusable pipeline in `src/cleaning.py`.

## 7. Ethics and Privacy Statement

### 7.1 Nature of the Data

This project uses entirely synthetic educational data. It does not intentionally use real PesaPap customer records, actual financial transactions or personally identifiable information obtained from a financial institution.

The fictional customer identifiers are generated solely for analytical purposes.

### 7.2 Personal and Sensitive Fields

Although the dataset is synthetic, the following fields receive privacy-conscious treatment:

| Field | Privacy consideration | Treatment |
|---|---|---|
| user_id | Pseudonymous customer identifier | Retained for relational analysis; excluded from public reporting |
| county | Geographic information | Used only for aggregated geographical analysis |
| signup_date | Customer activity timing | Used for cohort analysis and aggregated reporting |
| txn_date | Transaction timing | Used for trends and cohort analysis |
| amount | Simulated financial information | Reported through aggregated financial KPIs |
| group | Experiment assignment | Reported through group-level comparisons |
| converted | Simulated behavioural outcome | Reported through aggregated conversion rates |

The dataset contains no real names, telephone numbers, email addresses, national identification numbers, bank account numbers or actual payment credentials.

### 7.3 Removal and Pseudonymisation

- Customer identifiers are synthetic and do not map to actual individuals.
- No direct personal identifiers are collected or published.
- Customer-level identifiers will not appear in dashboard screenshots, executive reports or stakeholder summaries.
- Transaction records will be summarised before being shared in visual reports.
- Experiment outcomes will be presented as group-level statistics.
- Geographic analysis will use aggregated county-level results.

### 7.4 Protection of Published Outputs

Public reports and dashboards will avoid exposing individual customer histories or identifiable transaction records.

The analysis will focus on aggregated information such as:

- Total transaction value.
- Transaction volume.
- Monthly customer retention.
- Acquisition channel performance.
- County-level transaction performance.
- Customer segment distributions.
- Experiment conversion rates.

Small groups will be handled cautiously to minimise disclosure risks.

### 7.5 Legal and Ethical Considerations

The project follows privacy-conscious data handling principles informed by the Kenya Data Protection Act, 2019.

Particular attention is given to:

- Data minimisation.
- Purpose limitation.
- Responsible processing.
- Privacy protection.
- Appropriate handling of potentially sensitive financial information.

Since the data is synthetic, the project does not claim to have obtained consent from actual customers or to represent a real financial institution's customer database.

## 8. Reproducibility

To regenerate the datasets, execute the following command from the repository root:

```bash
python generate_data.py
```

The generator creates:

```text
data/
├── users.csv
├── transactions.csv
└── experiment.csv
```

The fixed random seed ensures that the same generation procedure produces reproducible datasets under the same software environment.

## 9. Important Analytical Limitations

- The records represent simulated rather than actual financial behaviour.
- Acquisition channels and geographical distributions are randomly generated.
- Transaction amounts follow an assumed probability distribution.
- Experiment conversion probabilities are predefined assumptions.
- Observed customer behaviour cannot be used to establish real-world fintech market trends.

All findings should therefore be interpreted as educational analytical results rather than verified business performance.

---

**Project:** PesaPap Growth Analytics  
**Author:** Hillary Wekesa  
**Programme:** PLP Data Analysis Capstone  
**Track:** B — Fintech and Mobile Money