"""Readers for supplier price lists."""
from pathlib import Path

import pandas as pd


def list_sheets(path: str | Path) -> list[str]:
    """Return worksheet names for an Excel workbook."""
    source = Path(path)
    if source.suffix.lower() != ".xlsx":
        raise ValueError("Worksheet selection is available for .xlsx files only.")
    return pd.ExcelFile(source).sheet_names


def read_price_file(
    path: str | Path,
    *,
    sheet_name: str | int = 0,
    encoding: str = "utf-8-sig",
    sep: str | None = None,
) -> pd.DataFrame:
    """Read an XLSX or CSV file while preserving source column names."""
    source = Path(path)
    suffix = source.suffix.lower()
    if suffix == ".xlsx":
        return pd.read_excel(source, sheet_name=sheet_name, dtype=object)
    if suffix == ".csv":
        return pd.read_csv(
            source, sep=sep or None, engine="python", encoding=encoding, dtype=object
        )
    raise ValueError(f"Unsupported file type: {suffix or 'no extension'}")
