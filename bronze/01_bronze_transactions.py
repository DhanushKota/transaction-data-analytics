# Databricks notebook source
raw_path = "/Volumes/txn/txn_db/datasets/transactions_dirty"
df_bronze=(
    spark.read.format('csv')
    .option("header",True)
    .option("inferSchema",True)
    .load(path=raw_path)
)

# COMMAND ----------

(
    df_bronze.write 
     .format("delta") 
     .mode("overwrite") 
     .saveAsTable("txn.txn_db.bronze_transactions")
)