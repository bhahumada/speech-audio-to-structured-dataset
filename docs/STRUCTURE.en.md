## Repository structure (EN)

repo2-speech-audio-to-structured-dataset/
├── README.md
├── README.es.md
├── README.en.md
├── requirements.txt
├── src/                         # Reusable components (modular)
│   ├── __init__.py
│   ├── config.py                # Config/env loading (sanitized)
│   ├── id_parser.py             # Parse audio_id from file name
│   ├── ingest_gcs.py            # GCS ingestion (reference)
│   ├── ingest_gmail.py          # Gmail/Workspace ingestion (reference)
│   ├── llm_extract.py           # Prompting + structured extraction (demo stub)
│   ├── writer.py                # CSV/XLSX output
│   └── pipeline.py              # End-to-end orchestration
├── reference/                   # Production-like monolithic script (sanitized)
│   └── production_like_monolith.py
├── examples/                    # Runnable demos
│   └── demo_offline_end_to_end.py
├── data/
│   └── fixtures/                # Mock model outputs for offline demo
│       ├── sample_audio_files.json
│       ├── sample_audio_metadata.json
│       └── sample_llm_outputs.json
└── outputs/                     # Generated outputs (gitignored)
