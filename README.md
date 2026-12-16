# obesity-ai-model-Dec16
A research pipeline for multidimensional obesity phenotyping, four-domain severity scoring, patient characterization, validation, and machine learning analysis using MBSAQIP data.

## Structure

Three parts: **A. Scoring system** (four-domain scores, flag-increment weights, MBSAQIP vs NHANES phenotyping), **B. Prediction system** (baselines, RF/XGBoost/MLP, ensembles, literature benchmark, SHAP), **C. Digital twin** (one patient: start state, predicted 30-day state, why).

Raw patient data is NOT in this repo. Set `DTWIN_DATA_ROOT` to the data folder. Run order: `scripts/00` to `scripts/19`. Every file is currently a stub whose docstring states its purpose, inputs, outputs and the older file it replaces.
