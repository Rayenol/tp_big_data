import sys
import codecs
from pyspark.sql import SparkSession

# Force UTF-8 encoding for output
sys.stdout = codecs.getwriter("utf-8")(sys.stdout.buffer)

# Initialize SparkSession
spark = SparkSession.builder.appName("AvgTreeHeight").getOrCreate()
sc = spark.sparkContext

# Read the input CSV file from HDFS
rdd = sc.textFile("hdfs:///input/arbres.csv")

# Extract the header and remove it from the data
header = rdd.first()
data = rdd.filter(lambda row: row != header)

# Print first few rows after filtering header (encoding fixed)
print("Sample rows after removing header:")
for line in data.take(5):
    print(line.encode("utf-8", "replace").decode("utf-8"))  # Safe encoding

# Split using the correct delimiter (';')
data_split = data.map(lambda line: line.split(";"))
print("\nSample split rows:")
for row in data_split.take(5):
    print([col.encode("utf-8", "replace").decode("utf-8") for col in row])  # Safe encoding

# Extract and convert height values safely
def extract_height(cols):
    if len(cols) > 6:
        try:
            return float(cols[6].strip())  # Convert height to float safely
        except ValueError:
            return None
    return None

# Apply the method
heights = data_split.map(extract_height).filter(lambda h: h is not None)

# Check if heights contain data before computing mean
if heights.isEmpty():
    print("No valid tree height data found.")
else:
    average_height = heights.mean()
    print("\nAverage tree height:", average_height)

# Stop SparkSession
spark.stop()
