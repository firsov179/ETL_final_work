from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.appName("call-center-processing").getOrCreate()

df = spark.read.csv(
    "s3a://call-center-bucket/input/applications.csv",
    header=True,
    inferSchema=True,
)

result = (
    df.groupBy("region_code", "decision_status")
    .agg(
        F.count("application_id").alias("total_applications"),
        F.avg("requested_amount").alias("avg_requested_amount"),
        F.avg("credit_score").alias("avg_credit_score"),
        F.avg("processing_time_sec").alias("avg_processing_time"),
    )
    .orderBy("region_code")
)

result.write.parquet(
    "s3a://call-center-bucket/output/applications_result/",
    mode="overwrite",
)

spark.stop()
