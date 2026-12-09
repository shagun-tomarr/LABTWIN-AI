from __future__ import annotations

import json
import math
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import gradio as gr

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
CASE_FILE = DATA_DIR / "saved_cases.json"
REFERENCE_FILES = [
    DATA_DIR / "labtwin_adaption_training.jsonl",
    DATA_DIR / "adaption_labtwin_dataset.jsonl",
    DATA_DIR / "bjt_ce_amplifier_lab_qa.json",
]


def calculate_gain(input_voltage: float, output_voltage: float) -> float:
    """Return voltage-gain magnitude for non-zero input voltage."""
    if not math.isfinite(float(input_voltage)) or input_voltage <= 0:
        raise ValueError("Input voltage must be a finite value greater than zero.")
    if not math.isfinite(float(output_voltage)):
        raise ValueError("Output voltage must be a finite number.")
    return abs(float(output_voltage) / float(input_voltage))


def compare_gains(expected_gain: float, observed_gain: float) -> tuple[float, float]:
    """Return absolute gain difference and percentage error."""
    if not math.isfinite(expected_gain) or expected_gain <= 0:
        raise ValueError("Expected gain must be a finite value greater than zero.")
    if not math.isfinite(observed_gain) or observed_gain < 0:
        raise ValueError("Observed gain must be a finite value greater than or equal to zero.")
    difference = abs(expected_gain - observed_gain)
    percentage_error = difference / expected_gain * 100.0
    return difference, percentage_error


def diagnose_evidence(evidence: dict[str, str]) -> tuple[list[str], str]:
    checks = [
        ("bias", "Transistor bias", "Measure and record the base-emitter and collector-emitter DC voltages."),
        ("components", "Component values", "Verify resistor and capacitor values against the circuit design."),
        ("measurement", "Measurement conditions", "Verify input amplitude, frequency, probe connections and instrument settings."),
        ("supply", "Supply voltage", "Measure the DC supply voltage and compare it with the experiment specification."),
    ]
    hypotheses = []
    next_question = "All checklist items are marked verified. Review the complete measurement record before drawing a conclusion."
    for key, label, next_step in checks:
        status = evidence.get(key, "Not checked")
        if status == "Needs attention":
            hypotheses.append(f"{label}: requires investigation; {next_step}")
        elif status == "Not checked" and next_question.startswith("All checklist"):
            next_question = next_step
    if not hypotheses:
        hypotheses = ["No issue is indicated by the current checklist. Unchecked items and actual measurements still need review."]
    return hypotheses, next_question



def load_reference_records() -> list[dict[str, str]]:
    records: list[dict[str, str]] = []

    for path in REFERENCE_FILES:
        if not path.exists():
            continue

        try:
            with path.open("r", encoding="utf-8") as handle:
                if path.suffix.lower() == ".json":
                    data = json.load(handle)
                    items = data if isinstance(data, list) else [data]
                else:
                    items = []
                    for line in handle:
                        if line.strip():
                            try:
                                items.append(json.loads(line))
                            except json.JSONDecodeError:
                                continue

            for item in items:
                if not isinstance(item, dict):
                    continue

                prompt = (
                    item.get("enhanced_prompt")
                    or item.get("prompt")
                    or ""
                )
                completion = (
                    item.get("enhanced_completion")
                    or item.get("completion")
                    or ""
                )

                if prompt and completion:
                    records.append({
                        "prompt": str(prompt),
                        "completion": str(completion)
                    })

        except (OSError, json.JSONDecodeError):
            continue

        if records:
            break

    return records
    


def retrieve_reference_cases(query: str, top_k: int = 3) -> list[dict[str, Any]]:
    records = load_reference_records()
    if not records or not query.strip():
        return []
    try:
        from sklearn.feature_extraction.text import TfidfVectorizer
        from sklearn.metrics.pairwise import cosine_similarity
        docs = [f"{r['prompt']} {r['completion']}" for r in records]
        vectorizer = TfidfVectorizer(stop_words="english")
        matrix = vectorizer.fit_transform(docs)
        scores = cosine_similarity(vectorizer.transform([query]), matrix).ravel()
        indices = scores.argsort()[::-1][:top_k]
        return [
            {
                "prompt": records[int(i)]["prompt"],
                "completion": records[int(i)]["completion"],
                "similarity": round(float(scores[int(i)]), 3),
            }
            for i in indices
        ]
    except (ImportError, ValueError):
        return []


def analyze_experiment(
    input_voltage: float,
    expected_output: float,
    observed_output: float,
    supply_status: str,
    bias_status: str,
    components_status: str,
    measurement_status: str,
) -> tuple[str, dict[str, Any] | None]:
    try:
        expected_gain = calculate_gain(input_voltage, expected_output)
        observed_gain = calculate_gain(input_voltage, observed_output)
        difference, error = compare_gains(expected_gain, observed_gain)
    except (TypeError, ValueError, OverflowError) as exc:
        return f"**Input validation:** {exc}", None

    evidence = {
        "supply": supply_status,
        "bias": bias_status,
        "components": components_status,
        "measurement": measurement_status,
    }
    hypotheses, next_question = diagnose_evidence(evidence)
    query = (
        "BJT common emitter amplifier expected gain compared with observed gain. "
        "Investigate possible bias, component, supply and measurement causes."
    )
    references = retrieve_reference_cases(query)

    report = f"""# LABTWIN AI — Experiment Twin Report

**Experiment:** BJT Common Emitter Amplifier

| Metric | Result |
|---|---:|
| Expected gain magnitude | {expected_gain:.3f} |
| Observed gain magnitude | {observed_gain:.3f} |
| Absolute gain difference | {difference:.3f} |
| Percentage error | {error:.2f}% |

## Evidence-based investigation
"""
    report += "\n".join(f"- {item}" for item in hypotheses)
    report += f"\n\n## Next best evidence\n{next_question}\n"
    if references:
        report += "\n## Retrieved Adaption reference examples\n"
        for idx, item in enumerate(references, 1):
            report += (
                f"\n**Reference {idx}** (TF-IDF similarity: {item['similarity']:.3f})\n\n"
                f"{item['completion'][:700]}\n"
            )
    else:
        report += (
            "\n## Reference examples\n"
            "No local Adaption reference dataset was found. The diagnostic report above "
            "does not depend on retrieval.\n"
        )
    report += (
        "\n---\n**Interpretation note:** Diagnoses are investigation hypotheses, not "
        "confirmed circuit faults. Gain is reported as a magnitude; phase inversion is "
        "not represented. Enter measured or clearly labelled simulated values only.\n"
    )

    record = {
        "case_id": "LT-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ"),
        "created_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "experiment": "BJT Common Emitter Amplifier",
        "source": "user_input_demo",
        "input_voltage": float(input_voltage),
        "expected_output_voltage": float(expected_output),
        "observed_output_voltage": float(observed_output),
        "evidence": evidence,
        "expected_gain_magnitude": expected_gain,
        "observed_gain_magnitude": observed_gain,
        "gain_difference": difference,
        "percentage_error": error,
        "hypotheses": hypotheses,
        "next_evidence": next_question,
        "verification_status": "unverified",
    }
    return report, record


def save_case(record: dict[str, Any] | None) -> str:
    if not record:
        return "No valid analysis is available to save. Run Analyze Experiment first."
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    try:
        existing = []
        if CASE_FILE.exists():
            with CASE_FILE.open("r", encoding="utf-8") as handle:
                loaded = json.load(handle)
                if isinstance(loaded, list):
                    existing = loaded
        existing.append(record)
        with CASE_FILE.open("w", encoding="utf-8") as handle:
            json.dump(existing, handle, indent=2, ensure_ascii=False)
        return f"Saved successfully. Total saved cases in this deployment: {len(existing)}."
    except (OSError, json.JSONDecodeError) as exc:
        return f"Could not save this case: {exc}"


def view_cases() -> str:
    if not CASE_FILE.exists():
        return "No saved cases yet."
    try:
        with CASE_FILE.open("r", encoding="utf-8") as handle:
            cases = json.load(handle)
    except (OSError, json.JSONDecodeError):
        return "Saved-case file could not be read."
    if not cases:
        return "No saved cases yet."
    lines = ["## Saved experiment cases"]
    for case in reversed(cases[-30:]):
        lines.append(
            f"- **{case.get('case_id', 'Unknown ID')}** — "
            f"observed gain {case.get('observed_gain_magnitude', 'N/A')}; "
            f"status: {case.get('verification_status', 'unverified')}"
        )
    return "\n".join(lines)


def build_app() -> gr.Blocks:
    with gr.Blocks(title="LABTWIN AI | Electronics Lab Intelligence", theme=gr.themes.Soft()) as demo:
        gr.Markdown(
            "# LABTWIN AI\n"
            "### Evidence-driven electronics laboratory intelligence\n"
            "**Current scope:** BJT Common Emitter Amplifier experiment twin"
        )
        gr.Markdown(
            "Enter measured values or clearly identified simulated demo values. "
            "The tool calculates gain differences and suggests checks; it does not "
            "confirm physical faults."
        )
        last_record = gr.State(None)
        with gr.Row():
            input_voltage = gr.Number(value=0.1, label="Input voltage (V)")
            expected_output = gr.Number(value=1.0, label="Expected output voltage (V)")
            observed_output = gr.Number(value=0.12, label="Observed output voltage (V)")
        gr.Markdown("## Evidence checklist")
        with gr.Row():
            supply_status = gr.Dropdown(
                ["Not checked", "Verified", "Needs attention"],
                value="Not checked", label="Supply voltage"
            )
            bias_status = gr.Dropdown(
                ["Not checked", "Verified", "Needs attention"],
                value="Not checked", label="Transistor bias"
            )
        with gr.Row():
            components_status = gr.Dropdown(
                ["Not checked", "Verified", "Needs attention"],
                value="Not checked", label="Component values"
            )
            measurement_status = gr.Dropdown(
                ["Not checked", "Verified", "Needs attention"],
                value="Not checked", label="Measurement conditions"
            )
        with gr.Row():
            analyze_button = gr.Button("Analyze Experiment", variant="primary")
            save_button = gr.Button("Save Case")
            view_button = gr.Button("View Saved Cases")
        save_status = gr.Markdown()
        saved_cases = gr.Markdown()
        report = gr.Markdown()
        analyze_button.click(
            analyze_experiment,
            inputs=[
                input_voltage, expected_output, observed_output,
                supply_status, bias_status, components_status, measurement_status
            ],
            outputs=[report, last_record],
        )
        save_button.click(save_case, inputs=[last_record], outputs=[save_status])
        view_button.click(view_cases, inputs=[], outputs=[saved_cases])
        gr.Markdown(
            "---\n"
            "**Method:** deterministic gain calculation + rule-based evidence checklist "
            "+ optional TF-IDF retrieval over locally supplied Adaption records.\n\n"
            "**Limitations:** this prototype is not a circuit simulator, trained diagnostic "
            "model, or substitute for supervised laboratory measurements."
        )
    return demo


if __name__ == "__main__":
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    build_app().launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", "7860")),
    )
