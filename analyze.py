"""Flag synthetic transactions for manual review."""
from datetime import datetime, timedelta
from collections import defaultdict, deque
from decimal import Decimal

def analyze(transactions, amount_threshold=1000, velocity=3, window_minutes=10):
    limit = Decimal(str(amount_threshold))
    if not limit.is_finite() or limit <= 0:
        raise ValueError("Amount threshold must be finite and positive")
    if any(type(n) is not int or n < 1 for n in (velocity, window_minutes)):
        raise ValueError("Thresholds must be positive")
    def time(t):
        result = datetime.fromisoformat(t["timestamp"].replace("Z","+00:00"))
        if result.tzinfo is None:
            raise ValueError("Timezone required")
        return result
    history = defaultdict(deque)
    alerts = []
    ids = set()
    for t in sorted(transactions, key=time):
        if t["id"] in ids:
            raise ValueError("Duplicate transaction ID")
        ids.add(t["id"])
        amount = Decimal(str(t["amount_eur"]))
        if not amount.is_finite() or amount < 0:
            raise ValueError("Invalid amount")
        now = time(t)
        queue = history[t["account"]]
        while queue and now - queue[0] > timedelta(minutes=window_minutes):
            queue.popleft()
        queue.append(now)
        if amount >= limit:
            alerts.append({"id":t["id"],"rule":"high_value"})
        if len(queue) == velocity:
            alerts.append({"id":t["id"],"rule":"velocity"})
    return alerts

if __name__ == "__main__":
    import argparse
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input")
    args = parser.parse_args()
    with open(args.input, encoding="utf-8") as handle:
        print(json.dumps(analyze(json.load(handle)), indent=2))
