from __future__ import annotations
"""Sanitized reference module: Gmail/Workspace audio ingestion (placeholder)."""

from dataclasses import dataclass
from typing import List

@dataclass
class GmailAudioAttachment:
    message_id: str
    filename: str
    content_bytes: bytes

def fetch_audio_attachments_reference(query: str) -> List[GmailAudioAttachment]:
    raise NotImplementedError(
        "Sanitized reference. Implement Gmail API locally with private OAuth credentials."
    )
