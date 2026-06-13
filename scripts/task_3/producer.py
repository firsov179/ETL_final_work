from kafka import KafkaProducer
import json
import time

KAFKA_HOST = "rc1b-q6ukhqmufqufn9ba.mdb.yandexcloud.net:9091"
TOPIC = "loan-applications"

producer = KafkaProducer(
    bootstrap_servers=KAFKA_HOST,
    security_protocol="SASL_SSL",
    sasl_mechanism="SCRAM-SHA-512",
    sasl_plain_username="kafka-user",
    sasl_plain_password="Aboba123!",
    ssl_cafile="YandexInternalRootCA.crt",
    value_serializer=lambda v: json.dumps(v).encode("utf-8"),
)

with open("/Users/firsov179/FirsovFedorDE/data/task_3/kafka_messages.json") as f:
    for i, line in enumerate(f):
        msg = json.loads(line)
        producer.send(TOPIC, msg)
        if i % 1000 == 0:
            print(f"sent: {i:,}")
            time.sleep(0.1)

producer.flush()
print("done")
