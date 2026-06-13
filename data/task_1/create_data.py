import pandas as pd
import random
from datetime import datetime, timedelta

def generate(n):
    regions = ["DE-HE", "DE-BY", "DE-BE", "FR-IDF", "PL-MA", "ES-MD", "IT-LO"]
    campaigns = ["credit_card_offer", "loan_offer", "insurance", "deposit", "mortgage"]
    statuses = ["answered", "no_answer", "busy", "voicemail"]
    responses = ["interested", "not_interested", "callback", "rejected"]

    base = datetime(2026, 1, 1)
    rows = []
    for i in range(1, n + 1):
        status = random.choice(statuses)
        rows.append({
            "call_id": f"call_{base.strftime('%Y%m%d')}_{str(i).zfill(6)}",
            "call_time": (base + timedelta(minutes=random.randint(0, 525600))).strftime("%Y-%m-%d %H:%M:%S"),
            "client_id": f"client_{random.randint(1000, 9999)}",
            "region_code": random.choice(regions),
            "campaign_type": random.choice(campaigns),
            "call_status": status,
            "client_response": random.choice(responses) if status == "answered" else "none",
            "duration_sec": random.randint(10, 600) if status == "answered" else 0,
            "follow_up_required": random.choice(["true", "false"]),
        })
    return pd.DataFrame(rows)

df = generate(500_000)
df.to_csv("transactions_v2.csv", index=False)
print(f"rows: {len(df):,} | size: {df.memory_usage().sum() / 1024**2:.1f} MB")
