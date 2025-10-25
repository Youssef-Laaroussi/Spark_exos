# exercice4_lazy_eval.py
from pyspark.sql import SparkSession
import time

#  1. Créer une session Spark
spark = SparkSession.builder \
    .appName("LazyEvaluationDemo") \
    .getOrCreate()

#  2. Créer et transformer un RDD
data = [10, 20, 30, 40]
rdd = spark.sparkContext.parallelize(data)
rdd2 = rdd.map(lambda x: x / 10)
rdd3 = rdd2.filter(lambda x: x > 2)

# À ce stade, Spark n’a encore rien exécuté
print(" Rien n'est encore exécuté, Spark est en mode lazy evaluation.")

#  3. Déclencher une action
print("\n--- Action : collect() ---")
result = rdd3.collect()
print("Résultat du collect():", result)

#  4. Observer le DAG dans le Spark UI
print("\n Ouvre ton navigateur sur http://localhost:4040 pour voir le DAG (Directed Acyclic Graph).")
print(" Le programme attend 3 minutes avant de se fermer pour te laisser le temps d'observer le Spark UI.")

#  5. Expérimenter le cache()
print("\n--- Expérimentation du cache() ---")
start = time.time()
count1 = rdd3.count()
print(f"Count sans cache: {count1} (temps: {round(time.time() - start, 3)} s)")

rdd3.cache()
start = time.time()
count2 = rdd3.count()
print(f"Count avec cache: {count2} (temps: {round(time.time() - start, 3)} s)")

#  Pause pour observer le Spark UI
print("\n Observation du Spark UI en cours... (attente de 3 minutes)")
time.sleep(180)

#  6. Fermer la session
print("\n Fin de l'observation, fermeture de la session Spark.")
spark.stop()

