from __future__ import annotations
import json
from pathlib import Path
from src.pipeline import run_offline_pipeline_from_fixtures

FIX_DIR = Path("data/fixtures")

def load_fixtures():
    files = json.loads((FIX_DIR / "sample_audio_files.json").read_text(encoding="utf-8"))
    audio_meta = json.loads((FIX_DIR / "sample_audio_metadata.json").read_text(encoding="utf-8"))
    llm_outputs = json.loads((FIX_DIR / "sample_llm_outputs.json").read_text(encoding="utf-8"))
    return {"files": files, "audio_metadata": audio_meta, "llm_outputs": llm_outputs}

def main():
    fixtures = load_fixtures()
    audio_df, calls_df = run_offline_pipeline_from_fixtures(fixtures, outputs_dir="outputs", processing_version="demo-v1")
    print("✅ Demo completed.")
    print(f"Audio metadata rows: {len(audio_df)}")
    print(f"Calls structured rows: {len(calls_df)}")
    print("Outputs written to ./outputs")

if __name__ == "__main__":
    main()
