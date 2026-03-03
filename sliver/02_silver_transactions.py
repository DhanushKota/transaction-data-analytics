# Databricks notebook source
df_bronze=spark.read.table("txn.txn_db.bronze_transactions")


# COMMAND ----------

from pyspark.sql.functions import col

df_silver = (
    df_bronze
        .filter(col("customer_id").isNotNull())
        .filter(col("unit_price").isNotNull())
        .filter(col("amount").isNotNull())
        .filter(col("unit_price") > 0)
        .filter(col("amount") > 0)
        .filter(col("quantity") > 0)
        .dropDuplicates()
)

df_silver.display()

# COMMAND ----------

df_bronze.count()

# COMMAND ----------

df_silver.count()


# COMMAND ----------

df_silver.printSchema()

# COMMAND ----------

df_silver = (
    df_silver
        .withColumn("customer_id", col("customer_id").cast("int"))
        .withColumn("unit_price", col("unit_price").cast("double"))
        .withColumn("quantity", col("quantity").cast("int"))
        .withColumn("amount", col("amount").cast("double"))
)

# COMMAND ----------

(
    df_silver.write 
        .format("delta") 
        .mode("overwrite") 
        .saveAsTable("txn.txn_db.silver_transactions")
)

# COMMAND ----------

