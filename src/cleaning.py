
"""
PesaPap Growth Analytics
Reusable Data Cleaning Pipeline

Author: Hillary Wekesa
Track: B - Fintech and Mobile Money

Function:
    clean_pesapap_data()

Returns:
    1. Dictionary of cleaned datasets.
    2. Detailed six-dimension cleaning log.
"""

import pandas as pd  # pyright: ignore[reportMissingModuleSource]

# ============================================================
# 1. CONFIGURATION
# ============================================================

VALID_COUNTIES = {
    "Nairobi",
    "Mombasa",
    "Kisumu",
    "Nakuru",
    "Eldoret"
}

VALID_CHANNELS = {
    "Referral",
    "Social",
    "Agent",
    "Search"
}

VALID_PRODUCTS = {
    "Airtime",
    "Bill Pay",
    "Send Money",
    "Merchant Pay"
}

VALID_GROUPS = {"A", "B"}

# ============================================================
# 2. CLEANING LOG HELPER
# ============================================================

def create_log_entry(
    table,
    dimension,
    issue_count,
    action,
    rows_before,
    rows_after
):
    """Create a standardized data-cleaning log entry."""

    return {
        "table": table,
        "quality_dimension": dimension,
        "issues_detected": int(issue_count),
        "action_taken": action,
        "rows_before": int(rows_before),
        "rows_after": int(rows_after),
        "records_removed": int(issue_count)
    }
# ============================================================
# 3. MAIN REUSABLE CLEANING FUNCTION
# ============================================================

def clean_pesapap_data(
    users,
    transactions,
    experiment,
    reference_date="2026-12-07"
):
    """
    Clean the three PesaPap datasets.

    Parameters
    ----------
    users : pandas.DataFrame
        Raw customer registration data.

    transactions : pandas.DataFrame
        Raw financial transaction data.

    experiment : pandas.DataFrame
        Raw onboarding experiment data.

    reference_date : str
        Reference date for timeliness validation.

    Returns
    -------
    cleaned_data : dict
        Dictionary containing three cleaned DataFrames.

    cleaning_log : pandas.DataFrame
        Detailed audit and cleaning log.
    """

    # Preserve original records
    users = users.copy()
    transactions = transactions.copy()
    experiment = experiment.copy()

    logs = []

    # --------------------------------------------------------
    # A. USERS DATA CLEANING
    # --------------------------------------------------------

    users_before = len(users)

    # Standardize text fields
    for col in ["county", "acquisition_channel"]:
        users[col] = (
            users[col]
            .astype("string")
            .str.strip()
            .str.title()
        )

    # Convert dates
    users["signup_date"] = pd.to_datetime(
        users["signup_date"],
        errors="coerce"
    )

    # Convert identifiers
    users["user_id"] = pd.to_numeric(
        users["user_id"],
        errors="coerce"
    )

    # Completeness
    required_users = [
        "user_id",
        "signup_date",
        "county",
        "acquisition_channel"
    ]

    missing_users = users[required_users].isna().any(axis=1).sum()

    users = users.dropna(subset=required_users)

    logs.append(create_log_entry(
        "users",
        "Completeness",
        missing_users,
        "Removed records with missing required fields",
        users_before,
        len(users)
    ))

    # Validity
    invalid_user_ids = (
        (users["user_id"] <= 0)
        | (users["user_id"] % 1 != 0)
    )

    invalid_counties = ~users["county"].isin(VALID_COUNTIES)

    invalid_channels = ~users["acquisition_channel"].isin(
        VALID_CHANNELS
    )

    invalid_signup_dates = users["signup_date"].isna()

    invalid_users = (
        invalid_user_ids
        | invalid_counties
        | invalid_channels
        | invalid_signup_dates
    )

    invalid_count = invalid_users.sum()

    users = users.loc[~invalid_users].copy()

    logs.append(create_log_entry(
        "users",
        "Validity",
        invalid_count,
        "Removed invalid identifiers, dates, counties and channels",
        users_before,
        len(users)
    ))

    # Uniqueness
    duplicate_users = users.duplicated(
        subset=["user_id"],
        keep="first"
    ).sum()

    users = users.drop_duplicates(
        subset=["user_id"],
        keep="first"
    )

    logs.append(create_log_entry(
        "users",
        "Uniqueness",
        duplicate_users,
        "Retained the first occurrence of each user_id",
        users_before,
        len(users)
    ))

    # Timeliness
    reference = pd.Timestamp(reference_date)

    future_signup = users["signup_date"] > reference
    future_count = future_signup.sum()

    users = users.loc[~future_signup].copy()

    logs.append(create_log_entry(
        "users",
        "Timeliness",
        future_count,
        "Removed future-dated customer registrations",
        users_before,
        len(users)
    ))

    # Consistency
    logs.append(create_log_entry(
        "users",
        "Consistency",
        0,
        "Standardized county and acquisition-channel labels; parsed signup dates",
        users_before,
        len(users)
    ))

    # Accuracy
    logs.append(create_log_entry(
        "users",
        "Accuracy",
        0,
        "Checked customer identifier and registration-date plausibility",
        users_before,
        len(users)
    ))

    # --------------------------------------------------------
    # B. TRANSACTIONS DATA CLEANING
    # --------------------------------------------------------

    transactions_before = len(transactions)

    transactions["txn_date"] = pd.to_datetime(
        transactions["txn_date"],
        errors="coerce"
    )

    transactions["txn_id"] = pd.to_numeric(
        transactions["txn_id"],
        errors="coerce"
    )

    transactions["user_id"] = pd.to_numeric(
        transactions["user_id"],
        errors="coerce"
    )

    transactions["amount"] = pd.to_numeric(
        transactions["amount"],
        errors="coerce"
    )

    transactions["product"] = (
        transactions["product"]
        .astype("string")
        .str.strip()
        .str.title()
    )

    # Completeness
    required_transactions = [
        "txn_id",
        "user_id",
        "txn_date",
        "product",
        "amount"
    ]

    missing_transactions = (
        transactions[required_transactions]
        .isna()
        .any(axis=1)
        .sum()
    )

    transactions = transactions.dropna(
        subset=required_transactions
    )

    logs.append(create_log_entry(
        "transactions",
        "Completeness",
        missing_transactions,
        "Removed transactions with missing required fields",
        transactions_before,
        len(transactions)
    ))

    # Validity
    invalid_transaction = (
        (transactions["txn_id"] <= 0)
        | (transactions["txn_id"] % 1 != 0)
        | (transactions["user_id"] <= 0)
        | (transactions["user_id"] % 1 != 0)
        | (transactions["amount"] <= 0)
        | (~transactions["product"].isin(VALID_PRODUCTS))
    )

    invalid_transaction_count = invalid_transaction.sum()

    transactions = transactions.loc[
        ~invalid_transaction
    ].copy()

    logs.append(create_log_entry(
        "transactions",
        "Validity",
        invalid_transaction_count,
        "Removed invalid IDs, non-positive amounts and unsupported products",
        transactions_before,
        len(transactions)
    ))

    # Uniqueness
    duplicate_transactions = transactions.duplicated(
        subset=["txn_id"],
        keep="first"
    ).sum()

    transactions = transactions.drop_duplicates(
        subset=["txn_id"],
        keep="first"
    )

    logs.append(create_log_entry(
        "transactions",
        "Uniqueness",
        duplicate_transactions,
        "Retained the first occurrence of each txn_id",
        transactions_before,
        len(transactions)
    ))

    # Referential integrity
    orphan_transactions = ~transactions["user_id"].isin(
        users["user_id"]
    )

    orphan_count = orphan_transactions.sum()

    transactions = transactions.loc[
        ~orphan_transactions
    ].copy()

    # Accuracy: transaction must not precede registration
    signup_lookup = users.set_index("user_id")["signup_date"]

    transactions["signup_date_check"] = (
        transactions["user_id"].map(signup_lookup)
    )

    before_signup = (
        transactions["txn_date"]
        < transactions["signup_date_check"]
    )

    before_signup_count = before_signup.sum()

    transactions = transactions.loc[
        ~before_signup
    ].copy()

    transactions = transactions.drop(
        columns=["signup_date_check"]
    )

    logs.append(create_log_entry(
        "transactions",
        "Accuracy",
        before_signup_count + orphan_count,
        "Removed pre-registration transactions and transactions linked to unknown customers",
        transactions_before,
        len(transactions)
    ))

    # Timeliness
    future_transactions = transactions["txn_date"] > reference
    future_count = future_transactions.sum()

    transactions = transactions.loc[
        ~future_transactions
    ].copy()

    logs.append(create_log_entry(
        "transactions",
        "Timeliness",
        future_count,
        "Removed future-dated transactions",
        transactions_before,
        len(transactions)
    ))

    # Consistency
    logs.append(create_log_entry(
        "transactions",
        "Consistency",
        0,
        "Standardized product labels, numeric amounts and transaction dates",
        transactions_before,
        len(transactions)
    ))

    # --------------------------------------------------------
    # C. EXPERIMENT DATA CLEANING
    # --------------------------------------------------------

    experiment_before = len(experiment)

    experiment["user_id"] = pd.to_numeric(
        experiment["user_id"],
        errors="coerce"
    )

    experiment["group"] = (
        experiment["group"]
        .astype("string")
        .str.strip()
        .str.upper()
    )

    experiment["converted"] = pd.to_numeric(
        experiment["converted"],
        errors="coerce"
    )

    # Completeness
    required_experiment = [
        "user_id",
        "group",
        "converted"
    ]

    missing_experiment = (
        experiment[required_experiment]
        .isna()
        .any(axis=1)
        .sum()
    )

    experiment = experiment.dropna(
        subset=required_experiment
    )

    logs.append(create_log_entry(
        "experiment",
        "Completeness",
        missing_experiment,
        "Removed experiment records with missing required fields",
        experiment_before,
        len(experiment)
    ))

    # Validity
    invalid_experiment = (
        (experiment["user_id"] <= 0)
        | (experiment["user_id"] % 1 != 0)
        | (~experiment["group"].isin(VALID_GROUPS))
        | (~experiment["converted"].isin([0, 1]))
    )

    invalid_experiment_count = invalid_experiment.sum()

    experiment = experiment.loc[
        ~invalid_experiment
    ].copy()

    logs.append(create_log_entry(
        "experiment",
        "Validity",
        invalid_experiment_count,
        "Removed invalid customer IDs, experiment groups and conversion outcomes",
        experiment_before,
        len(experiment)
    ))

    # Uniqueness
    duplicate_experiment = experiment.duplicated(
        subset=["user_id"],
        keep="first"
    ).sum()

    experiment = experiment.drop_duplicates(
        subset=["user_id"],
        keep="first"
    )

    logs.append(create_log_entry(
        "experiment",
        "Uniqueness",
        duplicate_experiment,
        "Retained one experiment assignment per customer",
        experiment_before,
        len(experiment)
    ))

    # Referential integrity
    orphan_experiment = ~experiment["user_id"].isin(
        users["user_id"]
    )

    orphan_experiment_count = orphan_experiment.sum()

    experiment = experiment.loc[
        ~orphan_experiment
    ].copy()

    logs.append(create_log_entry(
        "experiment",
        "Accuracy",
        orphan_experiment_count,
        "Removed experiment participants not present in the users table",
        experiment_before,
        len(experiment)
    ))

    # Timeliness
    logs.append(create_log_entry(
        "experiment",
        "Timeliness",
        0,
        "No event date is available in this table; temporal timeliness cannot be independently assessed",
        experiment_before,
        len(experiment)
    ))

    # Consistency
    logs.append(create_log_entry(
        "experiment",
        "Consistency",
        0,
        "Standardized group labels and converted outcomes to numeric binary values",
        experiment_before,
        len(experiment)
    ))

    # --------------------------------------------------------
    # 4. FINAL DATA TYPE STANDARDIZATION
    # --------------------------------------------------------

    users["user_id"] = users["user_id"].astype("int64")
    transactions["txn_id"] = transactions["txn_id"].astype("int64")
    transactions["user_id"] = transactions["user_id"].astype("int64")
    experiment["user_id"] = experiment["user_id"].astype("int64")

    experiment["converted"] = experiment["converted"].astype("int64")

    users = users.sort_values("user_id").reset_index(drop=True)
    transactions = transactions.sort_values("txn_id").reset_index(drop=True)
    experiment = experiment.sort_values("user_id").reset_index(drop=True)

    # --------------------------------------------------------
    # 5. RETURN CLEAN DATA AND CLEANING LOG
    # --------------------------------------------------------

    cleaned_data = {
        "users": users,
        "transactions": transactions,
        "experiment": experiment
    }

    cleaning_log = pd.DataFrame(logs)

    return cleaned_data, cleaning_log