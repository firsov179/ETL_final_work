from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql.types import (
    StructType, StructField, StringType, IntegerType, ArrayType
)

spark = SparkSession.builder \
    .appName("kafka-flatten") \
    .getOrCreate()

schema = StructType([
    StructField("application_id", StringType()),
    StructField("customer", StructType([
        StructField("customer_id", StringType()),
        StructField("region", StringType()),
    ])),
    StructField("loan", StructType([
        StructField("amount", IntegerType()),
        StructField("term_months", IntegerType()),
    ])),
    StructField("scoring", StructType([
        StructField("score", IntegerType()),
        StructField("risk_level", StringType()),
    ])),
    StructField("documents", ArrayType(StructType([
        StructField("type", StringType()),
        StructField("status", StringType()),
    ]))),
    StructField("decision_status", StringType()),
    StructField("submitted_at", StringType()),
])

df = (
    spark.read
    .format("kafka")
    .option("kafka.bootstrap.servers", "rc1b-q6ukhqmufqufn9ba.mdb.yandexcloud.net:9091")
    .option("kafka.security.protocol", "SASL_SSL")
    .option("kafka.sasl.mechanism", "SCRAM-SHA-512")
    .option("kafka.sasl.jaas.config",
            'org.apache.kafka.common.security.scram.ScramLoginModule required '
            'username="kafka-user" password="Aboba123!";')
    .option("subscribe", "loan-applications")
    .option("startingOffsets", "earliest")
    .load()
)

parsed = df.select(
    F.from_json(F.col("value").cast("string"), schema).alias("data")
).select(
    F.col("data.application_id"),
    F.col("data.customer.customer_id"),
    F.col("data.customer.region"),
    F.col("data.loan.amount"),
    F.col("data.loan.term_months"),
    F.col("data.scoring.score"),
    F.col("data.scoring.risk_level"),
    F.col("data.documents")[0]["type"].alias("document_type"),
    F.col("data.documents")[0]["status"].alias("document_status"),
    F.col("data.decision_status"),
    F.col("data.submitted_at"),
)

parsed.write.parquet(
    "s3a://call-center-bucket/output/kafka_result/",
    mode="overwrite",
)

spark.stop()
