"""
optuna_tuning.py

DOES:      Shared protocol for all models: same trials, seed, tuning subsample; objective = validation RMSE on standardized change averaged over BMI and weight.
READS/WRITES: train/val -> best params, history, importance
REPLACES:  04_optuna_weight_learning.py (Study B)

STATUS: stub - not implemented yet.
"""


def main():
    raise NotImplementedError


if __name__ == "__main__":
    main()
