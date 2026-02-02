from __future__ import annotations
from pathlib import Path
import pandas as pd

def write_tables(outputs_dir: Path, audio_meta_df: pd.DataFrame, calls_df: pd.DataFrame) -> None:
    outputs_dir.mkdir(parents=True, exist_ok=True)

    audio_csv = outputs_dir / "audio_metadata_table.csv"
    calls_csv = outputs_dir / "calls_structured_table.csv"
    calls_xlsx = outputs_dir / "calls_structured_table.xlsx"

    audio_meta_df.to_csv(audio_csv, index=False, encoding="utf-8")
    calls_df.to_csv(calls_csv, index=False, encoding="utf-8")

    with pd.ExcelWriter(calls_xlsx, engine="openpyxl") as writer:
        calls_df.to_excel(writer, index=False, sheet_name="calls_structured")
        audio_meta_df.to_excel(writer, index=False, sheet_name="audio_metadata")
