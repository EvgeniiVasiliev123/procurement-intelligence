import pandas as pd
import pytest

from core.data_validator import validate_columns, validate_rows


def test_validate_columns_reports_missing_fields() -> None:
    frame = pd.DataFrame({"product_name": ["A"]})
    assert validate_columns(frame, ["product_name", "price"]) == ["price"]


def test_validate_rows_keeps_good_rows_and_reports_bad_rows() -> None:
    frame = pd.DataFrame(
        {"product_name": ["Adhesive C1", "", "Adhesive C2"], "price": ["450", "500", "not-a-price"]}
    )
    valid, invalid = validate_rows(frame)
    assert len(valid) == 1
    assert valid.iloc[0]["price"] == 450
    assert len(invalid) == 2
    assert invalid["validation_error"].str.len().gt(0).all()


def test_validate_rows_requires_columns() -> None:
    with pytest.raises(ValueError, match="Missing required columns"):
        validate_rows(pd.DataFrame({"name": ["A"]}))
