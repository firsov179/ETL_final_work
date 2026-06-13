import ydb
import ydb.iam
import pandas as pd
import time

endpoint = "grpcs://ydb.serverless.yandexcloud.net:2135"
database = "/ru-central1/b1gri173ev7p8pd2g276/etneqbdmsejvnh7jpk52"

driver = ydb.Driver(
    endpoint=endpoint,
    database=database,
    credentials=ydb.iam.ServiceAccountCredentials.from_file("authorized_key.json"),
)
driver.wait(timeout=10)

column_types = (
    ydb.BulkUpsertColumns()
    .add_column("call_id", ydb.OptionalType(ydb.PrimitiveType.Utf8))
    .add_column("call_time", ydb.OptionalType(ydb.PrimitiveType.Utf8))
    .add_column("client_id", ydb.OptionalType(ydb.PrimitiveType.Utf8))
    .add_column("region_code", ydb.OptionalType(ydb.PrimitiveType.Utf8))
    .add_column("campaign_type", ydb.OptionalType(ydb.PrimitiveType.Utf8))
    .add_column("call_status", ydb.OptionalType(ydb.PrimitiveType.Utf8))
    .add_column("client_response", ydb.OptionalType(ydb.PrimitiveType.Utf8))
    .add_column("duration_sec", ydb.OptionalType(ydb.PrimitiveType.Int64))
    .add_column("follow_up_required", ydb.OptionalType(ydb.PrimitiveType.Utf8))
)

df = pd.read_csv("transactions_v2.csv")

BATCH_SIZE = 5000
SLEEP = 0.5
START_FROM = 0

def upsert_with_retry(rows):
    for attempt in range(10):
        try:
            driver.table_client.bulk_upsert(
                database + "/transactions_v2",
                rows,
                column_types,
            )
            return
        except Exception as e:
            wait = min(2 ** attempt, 60)
            print(f"  retry {attempt + 1}, wait {wait}s")
            time.sleep(wait)
    print("  FAILED, skipping")

for i in range(START_FROM, len(df), BATCH_SIZE):
    batch = df.iloc[i:i + BATCH_SIZE]
    rows = [
        {
            "call_id": str(row["call_id"]),
            "call_time": str(row["call_time"]),
            "client_id": str(row["client_id"]),
            "region_code": str(row["region_code"]),
            "campaign_type": str(row["campaign_type"]),
            "call_status": str(row["call_status"]),
            "client_response": str(row["client_response"]),
            "duration_sec": int(row["duration_sec"]),
            "follow_up_required": str(row["follow_up_required"]),
        }
        for _, row in batch.iterrows()
    ]
    upsert_with_retry(rows)
    print(f"uploaded: {min(i + BATCH_SIZE, len(df)):,} / {len(df):,}")
    time.sleep(SLEEP)

print("done")
driver.stop()
