from pyspark.sql import SparkSession
import time

spark = SparkSession.builder.appName("Exercice2").getOrCreate()

data = [1, 2, 3, 4, 5]
rdd = spark.sparkContext.parallelize(data)
print("Sum =", rdd.sum())

# Pause pour observer le Spark Web UI
print("Open Spark UI at http://localhost:4041 (or 4040)")
time.sleep(600)  # garde le job en vie 600 secondes

