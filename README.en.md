# Repo 2 — Audio → Transcription → Structured Extraction (Portfolio)

This repository demonstrates a **Speech Intelligence pipeline** that converts audio files into **structured datasets** ready for analytics/BI/ML.

**What it does (main flow):**
1) Audio ingestion (e.g., Google Cloud Storage / Gmail Workspace)  
2) Technical metadata extraction (duration, codec, sample rate) + traceability (hash)  
3) Optional normalization to WAV 16 kHz mono  
4) Transcription + business-field extraction via a model (e.g., Gemini) using prompting  
5) Outputs **two tables**:
   - Table A: `audio_metadata` (technical metadata + traceability)
   - Table B: `calls_structured` (audio_id, transcript, topic, agent_id, inbound/outbound, resolved, notes)

>  **Sanitized:** no real URLs, credentials, selectors, or institutional data.

## How to run the offline demo (reproducible)
A demo is included that **does not require GCP**; it uses JSON fixtures.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
pip install -r requirements.txt
python examples/demo_offline_end_to_end.py
```


On Windows, run the demo as a module so Python can resolve the `src/` package:
python -m examples.demo_offline_end_to_end


Outputs are written to `outputs/`:
- `audio_metadata_table.csv`
- `calls_structured_table.csv`
- `calls_structured_table.xlsx`

## Structure
See `docs/STRUCTURE.en.md`.


