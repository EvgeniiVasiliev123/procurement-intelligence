from pathlib import Path

import pandas as pd
import pytest

from core.file_parser import list_sheets, read_price_file


def test_read_csv(tmp_path: Path) -> None:
    source = tmp_path / "supplier.csv"
    source.write_text("product_name,price\nAdhesive C1,450\n", encoding="utf-8")
    frame = read_price_file(source)
    assert frame.loc[0, "product_name"] == "Adhesive C1"
    assert str(frame.loc[0, "price"]) == "450"


def test_reject_unsupported_file(tmp_path: Path) -> None:
    source = tmp_path / "supplier.txt"
    source.write_text("data", encoding="utf-8")
    with pytest.raises(ValueError, match="Unsupported file type"):
        read_price_file(source)


def test_list_excel_sheets(tmp_path: Path) -> None:
    source = tmp_path / "supplier.xlsx"
    with pd.ExcelWriter(source) as writer:
        pd.DataFrame({"product_name": ["A"]}).to_excel(writer, sheet_name="Prices", index=False)
    assert list_sheets(source) == ["Prices"]
