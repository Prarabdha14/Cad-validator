# CAD Validator Proof-of-Concept

A modular rule-based CAD validation system designed as a Hackathon proof-of-concept. It extracts geometric features (mocked via JSON), evaluates them against design standard compliance criteria, items with poor safety parameters are flagged, and spits out informative fixing cues accompanied by parsed metadata.

---

## 📁 Project Architecture

The workspace strictly follows a modular pipeline flow:

- **`ingest/`**: Ingestion components that simulate reading physical rule books and relationship linkings.
- **`cad/`**: Interface to parse real CAD standards.
- **`models/`**: Common Dataclasses definition of atomic units (violating schemas, rules and extracted types).
- **`validate/`**: Core Rule Engine logic implementing decision thresholds together with Risk Scoring math.
- **`output/`**: Dashboard handlers managing visual shell logs outputs together with persistent backup writes.

---

## ⚙️ Setup & Execution

### 1. Requirements

Since is a rapid-demo stack model, it **runs on native standard Python strictly**.
No installation setups required!

### 2. Run Validator

Simply execute:
```bash
python main.py
```

### 3. Review File Inputs

Update inputs files without coding logic:
- **Configure Rule Bounds**: `data/mock_rules.json`
- **Tweak CAD Geometry Shapes**: `data/mock_cad.json`

Check outputs writes inside:
- Dashboard: Print logging pipeline.
- Persistent Record: `output/report.json`
