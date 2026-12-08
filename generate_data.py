
"""
PesaPap Growth Analytics
Synthetic Fintech Dataset Generator

Track B: Fintech and Mobile Money
Author: Hillary Wekesa

Generates:
    data/users.csv
    data/transactions.csv
    data/experiment.csv

Random seed: 77
Total records: 18,000
"""

from pathlib import Path

import numpy as np
import pandas as pd


# ============================================================
# 1. CONFIGURATION
# ============================================================

SEED = 77

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

DATA_DIR.mkdir(parents=True, exist_ok=True)

rng = np.random.default_rng(SEED)


# ============================================================
# 2. GENERATE USERS DATASET
# ============================================================

print("\nGenerating users dataset...")

n_users = 3000

users = pd.DataFrame({
    "user_id": np.arange(1, n_users + 1),

    "signup_date": (
        pd.Timestamp("2026-01-01")
        + pd.to_timedelta(
            rng.integers(0, 120, size=n_users),
            unit="D"
        )
    ),

    "county": rng.choice(
        [
            "Nairobi",
            "Mombasa",
            "Kisumu",
            "Nakuru",
            "Eldoret"
        ],
        size=n_users
    ),

    "acquisition_channel": rng.choice(
        [
            "Referral",
            "Social",
            "Agent",
            "Search"
        ],
        size=n_users
    )
})

users.to_csv(DATA_DIR / "users.csv", index=False)

print(f"Users generated: {len(users):,}")


# ============================================================
# 3. GENERATE TRANSACTIONS DATASET
# ============================================================

print("\nGenerating transactions dataset...")

n_transactions = 12000

transactions = pd.DataFrame({
    "txn_id": np.arange(1, n_transactions + 1),

    "user_id": rng.integers(
        1,
        n_users + 1,
        size=n_transactions
    ),

    "txn_date": (
        pd.Timestamp("2026-01-15")
        + pd.to_timedelta(
            rng.integers(0, 150, size=n_transactions),
            unit="D"
        )
    ),

    "product": rng.choice(
        [
            "Airtime",
            "Bill Pay",
            "Send Money",
            "Merchant Pay"
        ],
        size=n_transactions,
        p=[0.30, 0.20, 0.35, 0.15]
    ),

    "amount": np.round(
        rng.lognormal(
            mean=6.8,
            sigma=0.9,
            size=n_transactions
        ),
        0
    )
})

transactions.to_csv(
    DATA_DIR / "transactions.csv",
    index=False
)

print(f"Transactions generated: {len(transactions):,}")


# ============================================================
# 4. GENERATE ONBOARDING EXPERIMENT DATASET
# ============================================================

print("\nGenerating onboarding experiment dataset...")

experiment = pd.DataFrame({
    "user_id": np.arange(1, n_users + 1),

    "group": rng.choice(
        ["A", "B"],
        size=n_users
    )
})

# Group A: Existing onboarding process.
# Group B: Alternative onboarding process.
#
# Conversion probabilities:
# A = 11%
# B = 14%

experiment["converted"] = np.where(
    experiment["group"] == "B",
    rng.random(n_users) < 0.14,
    rng.random(n_users) < 0.11
).astype(int)

experiment.to_csv(
    DATA_DIR / "experiment.csv",
    index=False
)

print(f"Experiment records generated: {len(experiment):,}")


# ============================================================
# 5. DATASET VALIDATION
# ============================================================

print("\n" + "=" * 55)
print("PESAPAP DATA GENERATION SUMMARY")
print("=" * 55)

print("\nDataset record counts:")

print(f"Users:        {len(users):,}")
print(f"Transactions: {len(transactions):,}")
print(f"Experiment:   {len(experiment):,}")

print("\nExperiment conversion performance:")

experiment_summary = (
    experiment.groupby("group")
    .agg(
        participants=("user_id", "count"),
        conversions=("converted", "sum"),
        conversion_rate=("converted", "mean")
    )
)

experiment_summary["conversion_rate"] *= 100

print(experiment_summary.round(2).to_string())

print("\nData relationship checks:")

print(
    "Unique customer IDs:",
    users["user_id"].nunique()
)

print(
    "Unique transaction IDs:",
    transactions["txn_id"].nunique()
)

print(
    "Experiment customer IDs:",
    experiment["user_id"].nunique()
)

print(
    "Transactions with unknown customers:",
    (~transactions["user_id"].isin(users["user_id"])).sum()
)

print(
    "Invalid conversion values:",
    (~experiment["converted"].isin([0, 1])).sum()
)

print("\nGenerated files:")

for filename in [
    "users.csv",
    "transactions.csv",
    "experiment.csv"
]:
    filepath = DATA_DIR / filename

    print(
        f"{filename}: "
        f"{filepath.stat().st_size:,} bytes"
    )

print("\nDataset generation completed successfully.")
