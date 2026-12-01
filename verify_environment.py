
import os
import sys
from pyspark.sql import SparkSession

# Configure Python interpreter for local Spark execution
os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

spark = (
    SparkSession.builder
    .appName("PySparkDataEngineeringAcademy")
    .master("local[*]")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("ERROR")

try:
    print("Python version:", sys.version)
    print("Python executable:", sys.executable)
    print("Spark version:", spark.version)
    print("Spark master:", spark.sparkContext.master)

    data = [
        (1, "Python"),
        (2, "PySpark"),
        (3, "SQL"),
        (4, "Data Engineering")
    ]

    df = spark.createDataFrame(
        data, ["id", "technology"]
    )

    df.show()

    print("Environment validation completed successfully.")

finally:
    spark.stop()
