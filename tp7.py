from pyspark.sql import SparkSession
from pyspark.sql.functions import expr

spark = SparkSession.builder \
    .appName("KafkaSparkStreamingExample") \
    .getOrCreate()

# Read from Kafka
df = spark.readStream.format("kafka") \
    .option("kafka.bootstrap.servers", "localhost:29092") \
    .option("subscribe", "season_length_changes") \
    .load()

# Convert the value column (which is in binary) to string
df_parsed = df.selectExpr("CAST(value AS STRING) as json_data")

# Example transformation: count updates by value
query = df_parsed.groupBy("json_data").count() \
    .writeStream \
    .outputMode("complete") \
    .format("console") \
    .start()

query.awaitTermination()
