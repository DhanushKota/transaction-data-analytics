# Databricks notebook source
df_silver=spark.read.table("txn.txn_db.silver_transactions")

# COMMAND ----------

from pyspark.sql.functions import mean,median,mode,variance,stddev
df_gold=df_silver.agg(
    mean("amount").alias("mean_total"),
    median("amount").alias("median_total"),
    variance("amount").alias("variance_total"),
    stddev("amount").alias("std_total")
                           
)

# COMMAND ----------

df_silver.describe().display()

# COMMAND ----------

from pyspark.sql.functions import round, desc

df_bucketed = df_silver.withColumn("amount_bucket", round("amount", -1))

df_mode = (
    df_bucketed
    .groupBy("amount_bucket")
    .count()
    .orderBy(desc("count"))
    .limit(1)
)

# COMMAND ----------

from pyspark.sql.functions import col

df_mode_clean = (
    df_mode
        .select(col("amount_bucket").alias("mode_amount_range"))
)

# COMMAND ----------

df_gold_final = df_gold.crossJoin(df_mode_clean)


# COMMAND ----------

df_gold_final.display()

# COMMAND ----------

(
    df_gold_final.write 
        .format("delta") 
        .mode("overwrite") 
        .saveAsTable("txn.txn_db.gold_statistics")
)

# COMMAND ----------

(
    df_gold_final.write 
        .mode("overwrite") 
        .option("header", True) 
        .csv("/Volumes/txn/txn_db/datasets/gold_statistics_output")
)