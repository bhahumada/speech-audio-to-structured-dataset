from __future__ import annotations
from pathlib import Path
from typing import List
from google.cloud import storage

AUDIO_EXTS = {".mp3", ".wav", ".m4a", ".aac", ".ogg", ".flac", ".wma", ".mp4", ".webm"}

def list_audio_blobs(bucket_name: str, prefix: str = "") -> List[str]:
    client = storage.Client()
    bucket = client.bucket(bucket_name)
    names: List[str] = []
    for blob in bucket.list_blobs(prefix=prefix):
        if Path(blob.name).suffix.lower() in AUDIO_EXTS:
            names.append(blob.name)
    return names

def download_blob_bytes(bucket_name: str, blob_name: str) -> bytes:
    client = storage.Client()
    bucket = client.bucket(bucket_name)
    return bucket.blob(blob_name).download_as_bytes()
