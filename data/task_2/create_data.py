import pandas as pd
import random
from datetime import datetime, timedelta

def generate(n):
    regions = ["DE-HE", "DE-BY", "DE-BE", "FR-IDF", "PL-MA", "ES-MD", "IT-LO"]
    products = ["cash_loan", "mortgage", "car_loan", "credit_card", "refinancing"]
    risk_levels = ["low", "medium", "high"]
    decisions = ["approved", "rejected", "manual_review"]
    channels = ["mobile", "web", "branch", "call_center"]

    base = datetime(2026, 1, 1)
    rows = []
    for i in range(1, n + 1):
        decision = random.choice(decisions)
        requested = random.randint(1000, 50000)
        approved = requested if decision == "approved" else 0

        rows.append({
            "application_id": f"app_20260501_{str(i).zfill(6)}",
            "event_time": (base + timedelta(minutes=random.randint(0, 525600))).strftime("%Y-%m-%d %H:%M:%S"),
            "customer_id": f"cust_{random.randint(10000, 99999)}",
            "region_code": random.choice(regions),
            "product_type": random.choice(products),
            "requested_amount": requested,
            "term_months": random.choice([6, 12, 24, 36, 48, 60]),
            "credit_score": random.randint(300, 850),
            "risk_level": random.choice(risk_levels),
            "decision_status": decision,
            "approved_amount": approved,
            "channel": random.choice(channels),
            "employee_review_flag": random.choice(["true", "false"]),
            "processing_time_sec": random.randint(5, 300),
        })
    return pd.DataFrame(rows)

df = generate(500_000)
df.to_csv("applications.csv", index=False)

import os
print(f"rows: {len(df):,} | size: {os.path.getsize('applications.csv') / 1024**2:.1f} MB")
