import sys
import codecs
from pyspark.sql import SparkSession

# Force UTF-8 encoding for output
sys.stdout = codecs.getwriter("utf-8")(sys.stdout.buffer)

# Initialize SparkSession
spark = SparkSession.builder.appName("TallestTreeGenus").getOrCreate()
sc = spark.sparkContext

# Read CSV file from HDFS
rdd = sc.textFile("hdfs:///input/arbres.csv")

# Extract header and remove it from the data
header = rdd.first()
data = rdd.filter(lambda row: row != header)

# Function to safely extract height and genus
def extract_height_genus(line):
    try:
        cols = line.split(";")
        height = float(cols[6].strip())  # Column index for height
        genus = cols[2].strip()  # Column index for genus
        return (height, genus)  # (Height, Genus)
    except (IndexError, ValueError):
        return None  # Ignore invalid rows

# Apply extraction and filter out None values
tree_rdd = data.map(extract_height_genus).filter(lambda x: x is not None)

# Find the tallest tree using reduce (faster than sorting)
tallest_tree = tree_rdd.reduce(lambda a, b: a if a[0] > b[0] else b)

# Print the result (ensuring safe encoding)
print("\nTallest tree genus:", tallest_tree[1].encode("utf-8", "replace").decode("utf-8"))
print("Height:", tallest_tree[0])

# Stop SparkSession
spark.stop()
