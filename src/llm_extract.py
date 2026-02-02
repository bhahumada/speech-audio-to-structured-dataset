from __future__ import annotations
from dataclasses import dataclass
from typing import Dict, Any, Optional

@dataclass
class CallStructured:
    audio_id: str
    agent_id: Optional[str]
    call_direction: Optional[str]  # inbound/outbound
    topic: Optional[str]
    transcript: str
    resolved: Optional[bool]
    agent_performance_note: Optional[str]
    call_overall_note: Optional[str]

def build_prompt() -> str:
    return (
        "You are given a call transcript. Return JSON with keys: "
        "agent_id, call_direction (inbound/outbound), topic, resolved (true/false), "
        "agent_performance_note, call_overall_note, transcript_full."
    )

def extract_structured_from_transcript_demo(audio_id: str, transcript: str, parsed: Dict[str, Any]) -> CallStructured:
    return CallStructured(
        audio_id=audio_id,
        agent_id=parsed.get("agent_id"),
        call_direction=parsed.get("call_direction"),
        topic=parsed.get("topic"),
        transcript=transcript,
        resolved=parsed.get("resolved"),
        agent_performance_note=parsed.get("agent_performance_note"),
        call_overall_note=parsed.get("call_overall_note"),
    )

def extract_structured_with_model_reference(transcript: str) -> Dict[str, Any]:
    raise NotImplementedError("Sanitized reference. Implement with private Vertex/Gemini setup locally.")
