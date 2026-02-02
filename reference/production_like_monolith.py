"""
Production-like MONOLITHIC script (SANITIZED) — Portfolio Reference

This single file intentionally resembles an end-to-end operational script:

- Ingest audio files from Google Cloud Storage (GCS) (or other sources)
- Extract technical metadata (ffprobe) + traceability (SHA256)
- Optionally normalize audio (ffmpeg)
- Transcribe + extract business fields via a model (e.g., Gemini) using a prompt
- Output two structured tables:
    A) audio_metadata
    B) calls_structured

IMPORTANT
- This file contains NO real bucket names, NO credentials, NO institutional identifiers.
- Real model calls / prompts must be implemented locally with private config.
- This file is provided to demonstrate realistic flow and complexity, NOT as a runnable drop-in script.

Author: Bárbara Hurtado Ahumada
"""

from __future__ import annotations

import os, json, hashlib, tempfile, datetime, subprocess
from pathlib import Path
from multiprocessing import Pool, cpu_count
from typing import Dict, Any, List, Tuple, Optional

import pandas as pd

try:
    from google.cloud import storage
except Exception:
    storage = None

AUDIO_EXTS = {".mp3", ".wav", ".m4a", ".aac", ".ogg", ".flac", ".wma", ".mp4", ".webm"}

def sha256_bytes(data: bytes) -> str:
    h = hashlib.sha256()
    h.update(data)
    return h.hexdigest()

def parse_audio_id_from_filename(filename: str) -> Dict[str, Optional[str]]:
    stem = Path(filename).stem
    parts = stem.split("_")
    date = parts[0] if parts and parts[0].isdigit() and len(parts[0]) == 8 else None
    direction, agent_id = None, None
    for p in parts[1:4]:
        pl = p.lower()
        if pl in ("inbound", "in"):
            direction = "inbound"
        elif pl in ("outbound", "out"):
            direction = "outbound"
        elif p.isdigit():
            agent_id = p
    return {"audio_id": stem, "created_date_yyyymmdd": date, "call_direction": direction, "agent_id": agent_id}

def list_audio_blobs(bucket: str, prefix: str = "") -> List[str]:
    if storage is None:
        raise RuntimeError("google-cloud-storage not available. Install requirements and configure credentials.")
    client = storage.Client()
    b = client.bucket(bucket)
    names = []
    for blob in b.list_blobs(prefix=prefix):
        if Path(blob.name).suffix.lower() in AUDIO_EXTS:
            names.append(blob.name)
    return names

def download_blob_bytes(bucket: str, blob_name: str) -> bytes:
    if storage is None:
        raise RuntimeError("google-cloud-storage not available. Install requirements and configure credentials.")
    client = storage.Client()
    b = client.bucket(bucket)
    return b.blob(blob_name).download_as_bytes()

def run(cmd: List[str]) -> str:
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"Command failed: {' '.join(cmd)}\n{p.stderr}")
    return p.stdout

def ffprobe_metadata(local_path: str) -> Dict[str, Any]:
    out = run([
        "ffprobe", "-v", "error",
        "-print_format", "json",
        "-show_format",
        "-show_streams",
        local_path
    ])
    return json.loads(out)

def normalize_audio_to_wav(local_in: str, local_out: str) -> None:
    run([
        "ffmpeg", "-y",
        "-i", local_in,
        "-ac", "1",
        "-ar", "16000",
        "-vn",
        local_out
    ])

def extract_tech_meta(ffprobe_json: Dict[str, Any]) -> Dict[str, Any]:
    fmt = ffprobe_json.get("format", {}) or {}
    streams = ffprobe_json.get("streams", []) or []
    astream = next((s for s in streams if s.get("codec_type") == "audio"), None)

    def _to_float(x):
        try: return float(x)
        except: return None

    def _to_int(x):
        try: return int(x)
        except: return None

    return {
        "container": fmt.get("format_name"),
        "duration_sec": _to_float(fmt.get("duration")),
        "bit_rate": _to_int(fmt.get("bit_rate")),
        "codec_name": (astream.get("codec_name") if astream else None),
        "sample_rate_hz": (_to_int(astream.get("sample_rate")) if astream else None),
        "channels": (_to_int(astream.get("channels")) if astream else None),
    }

def build_prompt_template() -> str:
    return (
        "Task: Transcribe the call and extract structured fields.\n"
        "Return JSON with keys: agent_id, call_direction, topic, resolved, "
        "agent_performance_note, call_overall_note, transcript_full.\n"
    )

def call_model_reference(prompt: str, audio_or_transcript: str) -> Dict[str, Any]:
    raise NotImplementedError("Model call is sanitized. Implement locally with private Vertex/Gemini setup.")

def process_one(bucket: str, blob_name: str, processing_version: str = "v1") -> Tuple[Dict[str, Any], Dict[str, Any]]:
    audio_bytes = download_blob_bytes(bucket, blob_name)
    sha = sha256_bytes(audio_bytes)
    size_bytes = len(audio_bytes)

    filename = Path(blob_name).name
    parsed = parse_audio_id_from_filename(filename)

    with tempfile.TemporaryDirectory() as td:
        suffix = Path(filename).suffix.lower() or ".bin"
        local_in = os.path.join(td, f"input{suffix}")
        with open(local_in, "wb") as f:
            f.write(audio_bytes)

        original_ff = ffprobe_metadata(local_in)
        original_meta = extract_tech_meta(original_ff)

        local_wav = os.path.join(td, "normalized.wav")
        normalize_audio_to_wav(local_in, local_wav)

        norm_ff = ffprobe_metadata(local_wav)
        norm_meta = extract_tech_meta(norm_ff)

        prompt = build_prompt_template()
        # model_out = call_model_reference(prompt, local_wav)  # private implementation
        model_out = {
            "agent_id": parsed.get("agent_id"),
            "call_direction": parsed.get("call_direction"),
            "topic": "placeholder-topic",
            "resolved": None,
            "agent_performance_note": "placeholder",
            "call_overall_note": "placeholder",
            "transcript_full": "placeholder transcript (sanitized)"
        }

    audio_row = {
        "audio_id": parsed["audio_id"],
        "source_uri": f"gs://{bucket}/{blob_name}",
        "filename": filename,
        "created_date_yyyymmdd": parsed.get("created_date_yyyymmdd"),
        "call_direction_from_name": parsed.get("call_direction"),
        "agent_id_from_name": parsed.get("agent_id"),
        "size_bytes": size_bytes,
        "sha256": sha,
        "original_audio_meta": original_meta,
        "normalized_audio_meta": norm_meta,
        "processing_version": processing_version,
        "processing_timestamp_utc": datetime.datetime.utcnow().isoformat() + "Z",
    }

    call_row = {
        "audio_id": parsed["audio_id"],
        "agent_id": model_out.get("agent_id"),
        "call_direction": model_out.get("call_direction"),
        "topic": model_out.get("topic"),
        "transcript_full": model_out.get("transcript_full"),
        "resolved": model_out.get("resolved"),
        "agent_performance_note": model_out.get("agent_performance_note"),
        "call_overall_note": model_out.get("call_overall_note"),
    }

    return audio_row, call_row

def main():
    bucket = os.getenv("PIPE_GCS_BUCKET", "example-bucket")
    prefix = os.getenv("PIPE_GCS_PREFIX", "calls/")
    processing_version = os.getenv("PIPE_PROCESSING_VERSION", "v1")

    out_dir = Path("outputs")
    out_dir.mkdir(exist_ok=True)

    print(f"Listing blobs from gs://{bucket}/{prefix} ...")
    blob_names = list_audio_blobs(bucket, prefix=prefix)

    if not blob_names:
        print("No audio blobs found (expected in sanitized public repo).")
        print("Use the offline demo in examples/ for a runnable version.")
        return

    workers = min(cpu_count(), 4)
    print(f"Processing {len(blob_names)} items with {workers} workers...")

    audio_rows, call_rows = [], []
    with Pool(processes=workers) as pool:
        for audio_row, call_row in pool.starmap(process_one, [(bucket, bn, processing_version) for bn in blob_names]):
            audio_rows.append(audio_row)
            call_rows.append(call_row)

    audio_df = pd.DataFrame(audio_rows)
    calls_df = pd.DataFrame(call_rows)

    audio_df.to_json(out_dir / "audio_metadata_table.jsonl", orient="records", lines=True, force_ascii=False)
    calls_df.to_json(out_dir / "calls_structured_table.jsonl", orient="records", lines=True, force_ascii=False)

    with pd.ExcelWriter(out_dir / "calls_structured_table.xlsx", engine="openpyxl") as writer:
        calls_df.to_excel(writer, index=False, sheet_name="calls_structured")
        audio_df.to_excel(writer, index=False, sheet_name="audio_metadata")

    print("Done. Outputs written to ./outputs")

if __name__ == "__main__":
    main()
