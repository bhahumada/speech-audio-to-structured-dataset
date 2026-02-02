from __future__ import annotations
import datetime
from pathlib import Path
from typing import Any, Dict, List, Tuple
import pandas as pd

from .id_parser import parse_audio_id
from .llm_extract import extract_structured_from_transcript_demo
from .writer import write_tables

def build_audio_metadata_row(source_uri: str, filename: str, size_bytes: int, sha256: str, tech_meta: Dict[str, Any], processing_version: str) -> Dict[str, Any]:
    parsed = parse_audio_id(filename)
    return {
        "audio_id": parsed.audio_id,
        "source_uri": source_uri,
        "filename": filename,
        "created_date_yyyymmdd": parsed.created_date,
        "call_direction_from_name": parsed.call_direction,
        "agent_id_from_name": parsed.agent_id,
        "size_bytes": size_bytes,
        "sha256": sha256,
        "duration_sec": tech_meta.get("duration_sec"),
        "codec_name": tech_meta.get("codec_name"),
        "sample_rate_hz": tech_meta.get("sample_rate_hz"),
        "channels": tech_meta.get("channels"),
        "processing_version": processing_version,
        "processing_timestamp_utc": datetime.datetime.utcnow().isoformat() + "Z",
    }

def run_offline_pipeline_from_fixtures(fixtures: Dict[str, Any], outputs_dir: str = "outputs", processing_version: str = "v1") -> Tuple[pd.DataFrame, pd.DataFrame]:
    files = fixtures["files"]
    tech = fixtures["audio_metadata"]
    llm = fixtures["llm_outputs"]

    audio_rows: List[Dict[str, Any]] = []
    call_rows: List[Dict[str, Any]] = []

    for f in files:
        filename = f["filename"]
        source_uri = f.get("source_uri", f"gs://example-bucket/{filename}")
        size_bytes = f.get("size_bytes", 0)
        sha = f.get("sha256", "demo-" + filename)

        tech_meta = tech.get(filename, {})
        audio_rows.append(build_audio_metadata_row(source_uri, filename, size_bytes, sha, tech_meta, processing_version))

        transcript = llm.get(filename, {}).get("transcript_full", f.get("transcript_full", ""))
        structured = extract_structured_from_transcript_demo(parse_audio_id(filename).audio_id, transcript, llm.get(filename, {}))

        call_rows.append({
            "audio_id": structured.audio_id,
            "agent_id": structured.agent_id,
            "call_direction": structured.call_direction,
            "topic": structured.topic,
            "transcript_full": structured.transcript,
            "resolved": structured.resolved,
            "agent_performance_note": structured.agent_performance_note,
            "call_overall_note": structured.call_overall_note,
        })

    audio_df = pd.DataFrame(audio_rows)
    calls_df = pd.DataFrame(call_rows)

    write_tables(Path(outputs_dir), audio_df, calls_df)
    return audio_df, calls_df
