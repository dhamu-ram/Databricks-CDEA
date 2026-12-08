# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %md
# MAGIC ## Explore Data

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM <catalog_name>.bookstore_etl.cn_daily_customer_books