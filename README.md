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

## Separate account activity from transaction value

Move T3 to a second fictional account. The original account now has only two transactions, so the velocity alert disappears. T1 still meets the amount threshold.

Run from the repository root in Bash or Zsh.

```sh
python <<'PY'
import json
from analyze import analyze

with open("sample.json", encoding="utf-8") as source:
    data = json.load(source)

for account in ("DEMO-A", "DEMO-B"):
    data[2]["account"] = account
    print(account, [a["rule"] for a in analyze(data)])
PY
```

Expected output

```text
DEMO-A ['high_value', 'velocity']
DEMO-B ['high_value']
```

## Limitations

All amounts are assumed EUR and thresholds are illustrative, not legal or AML reporting requirements. Alerts are not proof of fraud. No customer information or live payment data is used. Future work: calibrated thresholds, currency normalization, and analyst feedback.
