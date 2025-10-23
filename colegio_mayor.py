#Se realiza la importación de sparksession y las funciones de Suma y Conteo
from pyspark.sql import SparkSession
from pyspark.sql.functions import sum, count
 
#Crear sesión Spark
spark = SparkSession.builder.appName("ColegioM").getOrCreate()
 
#Cargar dataset desde CSV
df = spark.read.csv("jy9a-ve59.csv", header=True, inferSchema=True)
 
#Se imprime el esquema general
print("Schema original:")
df.printSchema()
 
#Eliminar filas con valores nulos (Limpieza de datos)
df_clean = df.dropna()
 
#Resumen estadístico
df.describe().show()

sudo cp /home/hadoop/jy9a-ve59.csv /home/vboxuser/

sudo chown vboxuser:vboxuser /home/vboxuser/jy9a-ve59.csv

df = spark.read.csv("/home/vboxuser/jy9a-ve59.csv", header=True, inferSchema=True)

df_pxt = df.groupBy("programa").agg(count("sexo_biologico").alias("genero_por_programa")).show()
