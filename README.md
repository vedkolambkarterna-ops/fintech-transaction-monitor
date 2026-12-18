# Fintech Transaction Monitor

A rule-based transaction monitoring prototype. Flags high-value transactions and unusually frequent activity in a rolling time window for manual review.

## Run

```sh
python analyze.py sample.json
python -m unittest -v
```

Python 3.10+; no third-party dependencies. Inputs are fictional. This is an AI-assisted learning prototype, not a production tool.

## Sample output

T1 meets the amount threshold. T3 reaches the activity threshold for its account. Use a finite positive amount limit and positive whole numbers for the transaction count and window in minutes.

```json
[
  {
    "id": "T1",
    "rule": "high_value"
  },
  {
    "id": "T3",
    "rule": "velocity"
  }
]
```

## Expected result

The fictional sample triggers a high-value alert and a velocity alert.

## Limitations

All amounts are assumed EUR and thresholds are illustrative, not legal or AML reporting requirements. Alerts are not proof of fraud. No customer information or live payment data is used. Future work: calibrated thresholds, currency normalization, and analyst feedback.
