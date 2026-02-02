## Estructura del repositorio (ES)

repo2-speech-audio-to-structured-dataset/
├── README.md
├── README.es.md
├── README.en.md
├── requirements.txt
├── src/                         # Componentes reutilizables (modular)
│   ├── __init__.py
│   ├── config.py                # Carga de config/variables (sanitizado)
│   ├── id_parser.py             # Parse de audio_id desde nombre de archivo
│   ├── ingest_gcs.py            # Ingesta desde GCS (referencial)
│   ├── ingest_gmail.py          # Ingesta desde Gmail/Workspace (referencial)
│   ├── llm_extract.py           # Prompting + extracción estructurada (stub demo)
│   ├── writer.py                # Persistencia a CSV/XLSX
│   └── pipeline.py              # Orquestación end-to-end
├── reference/                   # Script monolítico “production-like” (sanitizado)
│   └── production_like_monolith.py
├── examples/                    # Demos ejecutables
│   └── demo_offline_end_to_end.py
├── data/
│   └── fixtures/                # Respuestas simuladas del “modelo” para demo offline
│       ├── sample_audio_files.json
│       ├── sample_audio_metadata.json
│       └── sample_llm_outputs.json
└── outputs/                     # Salidas generadas (ignorado por git)
