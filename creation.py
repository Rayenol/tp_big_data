from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("CountLines").getOrCreate()
sc = spark.sparkContext

# Update this to the correct HDFS path where the file is stored
rdd = sc.textFile("hdfs:///input/arbres.csv")



print("Number of lines:", rdd.count())

spark.stop()
