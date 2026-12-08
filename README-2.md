# LABTWIN AI — Evidence-Driven Electronics Laboratory Intelligence

**Prototype scope:** BJT Common Emitter Amplifier experiment twin.

LABTWIN AI compares expected and observed voltage-gain magnitudes, calculates the absolute difference and percentage error, gathers an evidence checklist, proposes investigation steps, and can retrieve similar educational reference examples from a locally supplied Adaption JSONL dataset.

## Current capabilities

- Deterministic voltage-gain magnitude calculation and comparison.
- Input validation for invalid and non-finite numeric values.
- Evidence checklist with three states: Not checked, Verified, Needs attention.
- Rule-based diagnostic hypotheses and next-best-evidence suggestion.
- Optional TF-IDF retrieval over local Adaption-generated records.
- Save and view experiment cases as JSON.

## Run locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open the local Gradio URL printed in the terminal.

## Add the Adaption dataset

Place the existing JSONL export in `data/` using either filename:

- `labtwin_adaption_training.jsonl` (preferred), with `prompt` and `completion` fields; or
- `adaption_labtwin_dataset.jsonl`, with `enhanced_prompt` and `enhanced_completion` fields.

The application reads the first supported file it finds. Do not commit API keys, tokens, or other secrets. The app does not need an Adaption API key at runtime when using the exported JSONL file.

## Test

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
LABTWIN_AI_Professional/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/
│   └── README.md
├── docs/
│   ├── architecture.md
│   ├── methodology.md
│   └── limitations.md
└── tests/
    └── test_engine.py
```

## Honest technical description

The prototype uses deterministic Python calculations, a rule-based evidence checklist, and optional TF-IDF similarity retrieval. TF-IDF retrieval is **not model training or fine-tuning**. The Adaption dataset is used as a source of educational reference examples only. Similarity scores are not diagnosis confidence scores.

## Data and persistence notes

Only save data that is appropriate to share. Saved cases are written to `data/saved_cases.json` on the host running the app. Some free hosting services use temporary filesystems, so saved cases may disappear after restart or redeployment. Use a persistent database/storage service before relying on this for long-term records.

## Safety and scope

This is an educational software prototype, not a validated diagnostic instrument or circuit simulator. Diagnostic suggestions are hypotheses and must be checked against actual measurements and instructor guidance. Demonstration values must be labelled as simulated; do not present them as real laboratory measurements.
