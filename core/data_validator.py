"""Lightweight row-level validation for mapped supplier records."""
from collections.abc import Iterable

import pandas as pd


def validate_columns(frame: pd.DataFrame, required: Iterable[str]) -> list[str]:
    """Return required column names missing from the input frame."""
    return [column for column in required if column not in frame.columns]


def validate_rows(
    frame: pd.DataFrame,
    *,
    required_columns: Iterable[str] = ("product_name", "price"),
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Split rows into valid and invalid sets without aborting the batch."""
    missing = validate_columns(frame, required_columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(missing)}")

    name_ok = frame["product_name"].notna() & frame["product_name"].astype(str).str.strip().ne("")
    price_numeric = pd.to_numeric(frame["price"], errors="coerce")
    price_ok = price_numeric.notna() & price_numeric.gt(0)
    valid_mask = name_ok & price_ok

    valid = frame.loc[valid_mask].copy()
    valid["price"] = price_numeric.loc[valid_mask]
    invalid = frame.loc[~valid_mask].copy()
    errors = []
    for index in invalid.index:
        messages = []
        if not bool(name_ok.loc[index]):
            messages.append("product_name is empty")
        if not bool(price_ok.loc[index]):
            messages.append("price must be a positive number")
        errors.append("; ".join(messages))
    invalid["validation_error"] = errors
    return valid, invalid
