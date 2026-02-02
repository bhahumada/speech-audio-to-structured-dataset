# Repo 2 — Audio → Transcripción → Extracción estructurada (Portfolio)

Este repositorio demuestra un **pipeline de Speech Intelligence** para convertir audios en **datasets estructurados** listos para analítica/BI/ML.

**Qué hace (flujo principal):**
1) Ingesta de audios (ej.: Google Cloud Storage / Gmail Workspace)  
2) Extracción de metadata técnica (duración, codec, sample rate) y trazabilidad (hash)  
3) Normalización opcional a WAV 16 kHz mono  
4) Transcripción + extracción de campos de negocio con un modelo (ej.: Gemini) usando un prompt  
5) Salida en **2 tablas**:
   - Tabla A: `audio_metadata` (metadata técnica + trazabilidad)
   - Tabla B: `calls_structured` (audio_id, transcript, asunto, agent_id, inbound/outbound, resolved, notas)

>  **Sanitizado:** no incluye URLs reales, credenciales, selectores ni datos institucionales.

## Cómo correr el demo offline 
Este repo incluye un demo que **no requiere GCP**: usa fixtures JSON.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
pip install -r requirements.txt
python examples/demo_offline_end_to_end.py
```



**podría ser necesario : python -m examples.demo_offline_end_to_end

Genera outputs en `outputs/`:
- `audio_metadata_table.csv`
- `calls_structured_table.csv`
- `calls_structured_table.xlsx`

## Estructura
Ver `docs/STRUCTURE.es.md`.

