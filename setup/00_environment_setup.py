# Databricks notebook source
# MAGIC %md
# MAGIC # Environment Setup
# MAGIC
# MAGIC ## Objective
# MAGIC Create Unity Catalog structure for Medallion Architecture project.
# MAGIC
# MAGIC ## Structure
# MAGIC Catalog: txn
# MAGIC Schema: txn_db
# MAGIC Volume: datasets

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC -- Create Catalog
# MAGIC CREATE CATALOG IF NOT EXISTS txn;
# MAGIC
# MAGIC -- Create Schema (Database)
# MAGIC CREATE SCHEMA IF NOT EXISTS txn.txn_db;
# MAGIC
# MAGIC -- Create Volume for raw data storage
# MAGIC CREATE VOLUME IF NOT EXISTS txn.txn_db.datasets;

# COMMAND ----------

# MAGIC %sql
# MAGIC SHOW CATALOGS;
# MAGIC SHOW SCHEMAS IN txn;
# MAGIC SHOW VOLUMES IN txn.txn_db;