from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count
from pyspark.sql.window import Window
from pyspark.sql.functions import row_number
from pyspark.sql.functions import countDistinct
# Initialize Spark session
spark = SparkSession.builder.appName("NGramAnalysis").getOrCreate()

df = spark.read.csv('hdfs:///input/ngram.csv', sep="\t", header=False, inferSchema=True)

df = df.toDF("Ngram", "Year", "Count", "Pages", "Books")

# Register as a temporary SQL table
df.createOrReplaceTempView("ngram_table")

### Queries ###

# 3.1) Return all bigrams where the Count is greater than five.
df.filter(col("Count") > 5).show()

spark.sql("SELECT * FROM ngram_table WHERE Count > 5").show()


# 3.2) Return the total number of bigrams for each year.
df.groupBy("Year").agg(count("Ngram").alias("Total_Bigrams")).show()

spark.sql("SELECT Year, COUNT(Ngram) AS Total_Bigrams FROM ngram_table GROUP BY Year").show()

# 3.3) Return the bigrams with the highest Count for each year.
from pyspark.sql.window import Window
from pyspark.sql.functions import row_number

windowSpec = Window.partitionBy("Year").orderBy(col("Count").desc())
df.withColumn("rank", row_number().over(windowSpec)).filter(col("rank") == 1).drop("rank").show()

spark.sql("""
    SELECT Ngram, Year, Count
    FROM (
        SELECT Ngram, Year, Count, RANK() OVER (PARTITION BY Year ORDER BY Count DESC) AS rank
        FROM ngram_table
    ) WHERE rank = 1
""").show()

# 3.4) Return all bigrams that appeared in 20 different years.
df.groupBy("Ngram").agg(count("Year").alias("Year_Count")).filter(col("Year_Count") == 20).show()

spark.sql("""
    SELECT Ngram FROM ngram_table 
    GROUP BY Ngram HAVING COUNT(DISTINCT Year) = 20
""").show()

# 3.5) Return all bigrams that contain '!' in the first part and '9' in the second part.
from pyspark.sql.functions import split, col

# Split the "Ngram" column into two parts (first_word and second_word)
df_split = df.withColumn("first_word", split(col("Ngram"), " ")[0]) \
             .withColumn("second_word", split(col("Ngram"), " ")[1])

# Filter bigrams where first_word contains '!' and second_word contains '9'
df_filtered = df_split.filter((col("first_word").contains("!")) & (col("second_word").contains("9")))

# Show the results
df_filtered.select("Ngram").show(truncate=False)

spark.sql("""
    SELECT Ngram 
    FROM (
        SELECT Ngram, 
               SPLIT(Ngram, ' ')[0] AS first_word, 
               SPLIT(Ngram, ' ')[1] AS second_word
        FROM ngram_table
    ) 
    WHERE first_word LIKE '%!%' AND second_word LIKE '%9%'
""").show(truncate=False)


# 3.7) Return the total number of pages and books in which each bigram appeared for each year, sorted alphabetically.
import pyspark.sql.functions as F 

df.groupBy("Ngram", "Year").agg(
    F.sum("Pages").alias("Total_Pages"),
    F.sum("Books").alias("Total_Books")
).orderBy("Ngram").show()

spark.sql("""
    SELECT Ngram, Year, SUM(Pages) AS Total_Pages, SUM(Books) AS Total_Books
    FROM ngram_table GROUP BY Ngram, Year ORDER BY Ngram
""").show()

# 3.8) Return the total number of distinct bigrams for each year, sorted in descending order of the year.
df.groupBy("Year").agg(count("Ngram").alias("Distinct_Bigrams")).orderBy(col("Year").desc()).show()

spark.sql("""
    SELECT Year, COUNT(DISTINCT Ngram) AS Distinct_Bigrams 
    FROM ngram_table GROUP BY Year ORDER BY Year DESC
""").show()

#3.6 


# Get the total number of distinct years in the dataset
total_years = df.select("Year").distinct().count()

# Group by "Ngram" and count the number of distinct years it appeared in
df_filtered = df.groupBy("Ngram").agg(countDistinct("Year").alias("year_count"))

# Filter to keep only bigrams that appeared in all years
df_result = df_filtered.filter(col("year_count") == total_years)

# Show the result
df_result.select("Ngram").show(truncate=False)


# Stop Spark session
spark.stop()