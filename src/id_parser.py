from __future__ import annotations
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

@dataclass
class ParsedAudioId:
    audio_id: str
    created_date: Optional[str] = None  # YYYYMMDD
    call_direction: Optional[str] = None  # inbound/outbound
    agent_id: Optional[str] = None

_PATTERN = re.compile(
    r"""
    (?P<date>\d{8})?      # optional date YYYYMMDD
    .*?
    (?P<dir>inbound|outbound|in|out)?  # optional direction token
    .*?
    (?P<agent>agent\d+|ag\d+|\d{3,})? # optional agent-like id
    """
    , re.IGNORECASE | re.VERBOSE
)

def parse_audio_id(filename: str) -> ParsedAudioId:
    name = Path(filename).stem
    m = _PATTERN.search(name)
    date = m.group("date") if m else None
    dir_raw = (m.group("dir") if m else None)
    agent_raw = (m.group("agent") if m else None)

    if dir_raw:
        d = dir_raw.lower()
        call_dir = "inbound" if d in ("in", "inbound") else "outbound"
    else:
        call_dir = None

    return ParsedAudioId(audio_id=name, created_date=date, call_direction=call_dir, agent_id=agent_raw)
