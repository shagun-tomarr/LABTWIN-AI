# Methodology

## Voltage gain

The application reports gain magnitude:

`|Av| = |Vout / Vin|`

It compares expected and observed gain magnitudes:

`Difference = |Expected gain - Observed gain|`

`Percentage error = Difference / Expected gain × 100`

## Evidence reasoning

Each evidence item is marked **Not checked**, **Verified**, or **Needs attention**. Items marked Needs attention are reported as areas to investigate. The first unchecked item is selected as the next evidence request when no item is marked Needs attention.

## Reference retrieval

When a supported Adaption JSONL file is present, TF-IDF vectors and cosine similarity identify up to three textually similar examples. The score is a text similarity measure, not a probability or diagnostic confidence.

## Data provenance

The application does not label user-entered readings as measured unless the user has actually measured them. Demo values must be identified as simulated. Adaption reference records must remain traceable to the exported dataset.
