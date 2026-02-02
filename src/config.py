from __future__ import annotations
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

@dataclass
class Settings:
    gcs_bucket: Optional[str] = None
    gcs_prefix: str = ""
    outputs_dir: Path = Path("outputs")
    model_name: str = "gemini-1.5-pro (placeholder)"
    processing_version: str = "v1"

def load_settings() -> Settings:
    return Settings(
        gcs_bucket=os.getenv("PIPE_GCS_BUCKET"),
        gcs_prefix=os.getenv("PIPE_GCS_PREFIX", ""),
        outputs_dir=Path(os.getenv("PIPE_OUTPUTS_DIR", "outputs")),
        model_name=os.getenv("PIPE_MODEL_NAME", "gemini-1.5-pro (placeholder)"),
        processing_version=os.getenv("PIPE_PROCESSING_VERSION", "v1"),
    )
