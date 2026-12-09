LABTWIN AI

An Adaptive, Evidence-Driven Digital Twin for Electronics Laboratory Intelligence

Project Domain: Edge AI / Artificial Intelligence / Electronics Engineering
Experiment Focus: BJT Common Emitter Amplifier
Platform: Python, Gradio, Adaption Dataset, Render

---

1. Project Overview

LABTWIN AI is an AI-assisted electronics laboratory intelligence platform designed to help students analyze electronics experiments, compare theoretical and observed results, investigate possible faults, and identify the next evidence required for troubleshooting.

The current prototype focuses on the BJT Common Emitter Amplifier experiment.

It combines:

- Deterministic electrical calculations
- Evidence-based, rule-driven diagnostic reasoning
- Retrieval of relevant educational examples from an Adaption dataset
- Experiment case saving and review
- An interactive Gradio dashboard

The system is designed to support engineering students in understanding experimental discrepancies through structured evidence rather than unsupported fault predictions.

2. Problem Statement

Students performing electronics laboratory experiments often face differences between theoretical and observed results.

Common challenges include:

- Incorrect transistor biasing
- Voltage gain discrepancies
- Supply voltage variations
- Incorrect component values
- Measurement and instrument-setting errors
- Difficulty identifying the next useful measurement

Traditional troubleshooting can become trial-and-error based.

LABTWIN AI provides a structured digital assistant that calculates discrepancies, organizes evidence, and suggests possible investigation paths.

3. Proposed Solution

LABTWIN AI provides an interactive workflow:

1. Enter input voltage, expected output voltage, and observed output voltage.
2. Select the evidence checklist statuses.
3. Analyze the experiment.
4. Calculate expected and observed gain magnitudes.
5. Compare the results and calculate percentage error.
6. Generate possible investigation hypotheses.
7. Retrieve similar educational examples from the local Adaption dataset when available.
8. Save and review experiment cases.

4. System Architecture

              USER
                |
                v
       GRADIO WEB DASHBOARD
                |
                v
        EXPERIMENT INPUTS
                |
                v
       EXPERIMENT ANALYSIS
                |
        +-------+-------+
        |               |
        v               v
  GAIN CALCULATION   EVIDENCE CHECKLIST
        |               |
        v               v
  RESULT COMPARISON  RULE-BASED
                    DIAGNOSTICS
        |               |
        +-------+-------+
                |
                v
       ADAPTION REFERENCE
          RETRIEVAL
          (TF-IDF)
                |
                v
        COMBINED REPORT
                |
        +-------+-------+
        |               |
        v               v
     SAVE CASE       VIEW CASES

5. Technologies Used

Technology| Purpose
Python| Core application logic
Gradio| Interactive web dashboard
Adaption| Educational dataset creation and management
JSON / JSONL| Dataset and experiment record storage
Scikit-learn| TF-IDF vectorization and similarity retrieval
Render| Cloud deployment
GitHub| Source code and project version control

6. Adaption Dataset Integration

The project uses an educational dataset named:

"bjt_ce_amplifier_lab_qa"

Dataset details:

- Dataset size: 50 rows
- Dataset ID: "a8a4d4b5-5c04-4683-a35c-e5079173a0fe"
- Quality score shown in Adaption: 8.3
- Grade shown in Adaption: B

Each record contains:

- "enhanced_prompt"
- "enhanced_completion"

The exported JSON dataset is stored locally in the project under:

"data/bjt_ce_amplifier_lab_qa.json"

The application reads the dataset and uses TF-IDF with cosine similarity to retrieve up to three relevant reference examples.

Important: This is retrieval-based integration. It does not mean that the application has fine-tuned or trained a new model using these records.

7. Core Methodology

A. Voltage Gain Calculation

The application calculates voltage-gain magnitude:

[
|A_v| = \left|\frac{V_{out}}{V_{in}}\right|
]

B. Gain Comparison

Absolute gain difference:

[
D = |A_{expected}-A_{observed}|
]

Percentage error:

[
E = \frac{D}{A_{expected}}\times100
]

C. Evidence-Based Diagnosis

The diagnostic engine evaluates four checklist categories:

- Supply voltage
- Transistor bias
- Component values
- Measurement conditions

It generates investigation hypotheses and suggests evidence to collect.

These are not confirmed physical fault diagnoses.

D. Reference Retrieval

The retrieval engine:

1. Loads available dataset records.
2. Combines prompt and completion text.
3. Converts the text into TF-IDF vectors.
4. Calculates cosine similarity against the experiment query.
5. Returns the top three matching examples.

E. Case Management

The application supports:

- Saving analyzed experiment records
- Displaying previously saved cases
- Reviewing recorded gain values and verification status

8. Application Features

- Interactive experiment dashboard
- Input validation
- Expected versus observed gain comparison
- Percentage error calculation
- Evidence checklist
- Rule-based diagnostic hypotheses
- Adaption dataset reference retrieval
- Save Case functionality
- View Saved Cases functionality
- Cloud-hosted web application

9. How to Run the Project Locally

Clone the repository:

git clone https://github.com/shagun-tomarr/LABTWIN-AI.git
cd LABTWIN-AI

Install dependencies:

pip install gradio scikit-learn

Run the application:

python app.py

Open the local Gradio URL displayed in the terminal.

10. Cloud Deployment

The application is deployed using Render.

Live application:

https://labtwin-ai.onrender.com

Source repository:

https://github.com/shagun-tomarr/LABTWIN-AI

The application launches using the port supplied by the deployment environment.

11. Demonstration Workflow

For a project demonstration:

1. Open the deployed LABTWIN AI dashboard.
2. Enter clearly labelled measured or simulated experiment values.
3. Select evidence checklist statuses.
4. Click Analyze Experiment.
5. Explain expected gain, observed gain, difference, and percentage error.
6. Show the evidence-based investigation section.
7. Show retrieved Adaption reference examples.
8. Click Save Case.
9. Click View Saved Cases to show the stored record.

Use clearly labelled synthetic values if actual laboratory measurements are unavailable.

12. Limitations

The current prototype has the following limitations:

- It focuses on one experiment: the BJT Common Emitter Amplifier.
- Its diagnostic engine is rule-based, not a trained diagnostic model.
- TF-IDF retrieval is not model fine-tuning.
- The application does not simulate a physical electronic circuit.
- Diagnostic outputs are hypotheses requiring laboratory verification.
- Gain is represented as magnitude; phase inversion is not represented.
- Saved cases use local JSON storage. On a free cloud deployment, local files may be lost after a restart or redeployment.
- Dataset retrieval depends on the reference file being present and readable.

13. Future Scope

Possible future improvements include:

- Support for additional electronics laboratory experiments.
- Integration with real sensor and instrument data.
- Persistent database storage for experiment records.
- Improved semantic retrieval.
- Experiment-specific diagnostic models evaluated on verified datasets.
- Hardware-assisted laboratory monitoring.
- Edge AI deployment for suitable embedded platforms.
- Visualization of experimental trends and measurement history.

14. Safety and Reliability

LABTWIN AI is an educational decision-support prototype.

It does not replace:

- Laboratory supervision
- Instrument calibration
- Verified circuit measurements
- Engineering judgement
- Electrical safety procedures

Possible causes must not be presented as confirmed faults without supporting evidence.

15. Conclusion

LABTWIN AI demonstrates how deterministic engineering calculations, structured diagnostic reasoning, educational dataset retrieval, and an interactive dashboard can be combined into a digital assistant for electronics laboratory learning.

The prototype provides a foundation for developing more advanced evidence-driven and eventually edge-deployed laboratory intelligence systems.

---

Project: LABTWIN AI
Developer: Shagun Tomar
Repository: https://github.com/shagun-tomarr/LABTWIN-AI
Live Demo: https://labtwin-ai.onrender.com
