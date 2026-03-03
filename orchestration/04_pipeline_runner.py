# Databricks notebook source
print("Starting Bronze Layer...")
dbutils.notebook.run("/Workspace/Users/kotadhanush1807@gmail.com/transaction_data_analytics/bronze/01_bronze_transactions", 0)

print("Starting Silver Layer...")
dbutils.notebook.run("/Workspace/Users/kotadhanush1807@gmail.com/transaction_data_analytics/sliver/02_silver_transactions", 0)

print("Starting Gold Layer...")
dbutils.notebook.run("/Workspace/Users/kotadhanush1807@gmail.com/transaction_data_analytics/gold/03_gold_statistics", 0)

print("Pipeline Execution Completed Successfully.")

# COMMAND ----------

dbutils.fs.ls("/Volumes/txn/txn_db/datasets/gold_statistics_output")

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM txn.txn_db.gold_statistics;