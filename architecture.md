# Architecture

1. **User interface:** Gradio collects input/output voltage values and evidence states.
2. **Calculation layer:** deterministic Python functions calculate gain magnitudes and percentage error.
3. **Diagnostic layer:** explicit rules convert evidence states into investigation hypotheses and a next evidence request.
4. **Retrieval layer:** optional TF-IDF vectorization retrieves similar examples from a local Adaption JSONL export.
5. **Case layer:** valid reports can be stored as JSON on the app host.

The retrieval layer supports explanations; it does not override deterministic calculations or establish a confirmed diagnosis.
