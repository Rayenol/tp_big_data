import sys
import codecs
from pyspark.sql import SparkSession

# Force UTF-8 encoding for output
sys.stdout = codecs.getwriter("utf-8")(sys.stdout.buffer)

# Initialize SparkSession
spark = SparkSession.builder.appName("TreeCountByGenus").getOrCreate()
sc = spark.sparkContext

# Read CSV file without HDFS
rdd = sc.textFile("file:///root/arbres.csv")


# Extract header and remove it
header = rdd.first()
data = rdd.filter(lambda row: row != header)

# Function to extract genus safely
def extract_genus(line):
    cols = line.split(";")  # Adjusted for semicolon delimiter
    if len(cols) > 2 and cols[2].strip():  # Ensure genus column exists
        return (cols[2].strip(), 1)  # (Genus, Count)
    return None  # Ignore invalid rows

# Apply extraction and filter out None values
genus_count = data.map(extract_genus).filter(lambda x: x is not None).reduceByKey(lambda a, b: a + b)

# Collect and print results safely
for genus, count in genus_count.collect():
    print(genus.encode("utf-8", "replace").decode("utf-8"), count)

# Stop SparkSession
spark.stop()

