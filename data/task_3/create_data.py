import json
import random
from datetime import datetime, timedelta

def generate_message(i):
    return {
        "application_id": f"loan_{random.randint(100000, 999999)}",
        "customer": {
            "customer_id": f"cust_{random.randint(100, 9999)}",
            "region": random.choice(["DE-HE", "DE-BY", "FR-IDF", "PL-MA", "ES-MD"])
        },
        "loan": {
            "amount": random.randint(1000, 50000),
            "term_months": random.choice([6, 12, 24, 36, 48, 60])
        },
        "scoring": {
            "score": random.randint(300, 850),
            "risk_level": random.choice(["low", "medium", "high"])
        },
        "documents": [
            {
                "type": random.choice(["passport", "driver_license", "id_card"]),
                "status": random.choice(["verified", "pending", "rejected"])
            }
        ],
        "decision_status": random.choice(["approved", "rejected", "manual_review"]),
        "submitted_at": (datetime(2026, 1, 1) + timedelta(minutes=random.randint(0, 525600))).strftime("%Y-%m-%dT%H:%M:%SZ")
    }

messages = [generate_message(i) for i in range(100_000)]

with open("kafka_messages.json", "w") as f:
    for msg in messages:
        f.write(json.dumps(msg) + "\n")

import os
print(f"messages: {len(messages):,} | size: {os.path.getsize('kafka_messages.json') / 1024**2:.1f} MB")
