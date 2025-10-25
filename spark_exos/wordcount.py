# wordcount.py
import findspark
findspark.init()

from pyspark.sql import SparkSession
import os, time

spark = SparkSession.builder.master("local[*]").appName("WordCount").getOrCreate()
sc = spark.sparkContext

# Téléchargement du texte si absent
if not os.path.exists("alice.txt"):
    os.system("wget -q https://www.gutenberg.org/files/11/11-0.txt -O alice.txt")

linesRDD = sc.textFile("alice.txt")
wordsRDD = linesRDD.flatMap(lambda line: line.split())
wordPairsRDD = wordsRDD.map(lambda word: (word, 1))
wordCountsRDD = wordPairsRDD.reduceByKey(lambda a, b: a + b)

# Affiche 10 premiers couples (clé, compte)
print(wordCountsRDD.take(10))

#  Garde l'interface Spark (http://localhost:4040) ouverte pendant 2 minutes
print("\nInterface Spark disponible sur : http://localhost:4040")
print("Attente de 2 minutes avant arrêt automatique...")
time.sleep(400)  # pause de 400 secondes

spark.stop()

