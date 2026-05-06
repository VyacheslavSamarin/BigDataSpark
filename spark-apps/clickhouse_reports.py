from pyspark.sql import SparkSession
from pyspark.sql.functions import *

spark = SparkSession.builder \
    .appName("BigDataSpark ClickHouse Reports") \
    .config("spark.jars", "/opt/spark/jars/postgresql-42.2.23.jar,/opt/spark/jars/clickhouse-jdbc-0.3.2.jar") \
    .getOrCreate()

def load_from_postgres(table_name):
    return spark.read \
        .format("jdbc") \
        .option("url", "jdbc:postgresql://postgres:5432/bigdataspark") \
        .option("dbtable", table_name) \
        .option("user", "user") \
        .option("password", "password") \
        .load()

customers_df = load_from_postgres("customers")
sellers_df = load_from_postgres("sellers")
products_df = load_from_postgres("products")
stores_df = load_from_postgres("stores")
suppliers_df = load_from_postgres("suppliers")
dates_df = load_from_postgres("dates")
sales_df = load_from_postgres("sales")

top_products = sales_df.join(products_df, sales_df.product_id == products_df.product_id) \
    .groupBy(products_df.name) \
    .agg(
        sum(sales_df.quantity).alias("total_quantity"),
        sum(sales_df.total_price).alias("total_revenue")
    ) \
    .orderBy(desc("total_quantity")) \
    .limit(10)

revenue_by_category = sales_df.join(products_df, sales_df.product_id == products_df.product_id) \
    .groupBy(products_df.category) \
    .agg(sum(sales_df.total_price).alias("total_revenue")) \
    .orderBy(desc("total_revenue"))

product_ratings = products_df.select(
    col("name"),
    col("rating"),
    col("reviews")
)

top_customers = sales_df.join(customers_df, sales_df.customer_id == customers_df.customer_id) \
    .groupBy(
        customers_df.customer_id,
        customers_df.first_name,
        customers_df.last_name
    ) \
    .agg(sum(sales_df.total_price).alias("total_spent")) \
    .orderBy(desc("total_spent")) \
    .limit(10)

customers_by_country = customers_df.groupBy(col("country")) \
    .count() \
    .orderBy(desc("count"))

avg_check_by_customer = sales_df.groupBy(col("customer_id")) \
    .agg(avg(col("total_price")).alias("avg_check")) \
    .orderBy(desc("avg_check"))

sales_trends = sales_df.join(dates_df, sales_df.date_id == dates_df.date_id) \
    .groupBy(dates_df.year, dates_df.month) \
    .agg(
        sum(sales_df.total_price).alias("total_revenue"),
        sum(sales_df.quantity).alias("total_quantity")
    ) \
    .orderBy(dates_df.year, dates_df.month)

top_stores = sales_df.join(stores_df, sales_df.store_id == stores_df.store_id) \
    .groupBy(stores_df.name) \
    .agg(sum(sales_df.total_price).alias("total_revenue")) \
    .orderBy(desc("total_revenue")) \
    .limit(5)

top_suppliers = sales_df.join(suppliers_df, sales_df.supplier_id == suppliers_df.supplier_id) \
    .groupBy(suppliers_df.name) \
    .agg(sum(sales_df.total_price).alias("total_revenue")) \
    .orderBy(desc("total_revenue")) \
    .limit(5)

products_by_rating = products_df.select(
    col("name"),
    col("rating")
).orderBy(desc("rating"))

def save_to_clickhouse(df, table_name):
    df.write \
        .format("jdbc") \
        .option("driver", "ru.yandex.clickhouse.ClickHouseDriver") \
        .option("url", "jdbc:clickhouse://clickhouse:8123/default") \
        .option("dbtable", table_name) \
        .option("user", "default") \
        .option("password", "") \
        .mode("overwrite") \
        .save()

save_to_clickhouse(top_products, "top_products")
save_to_clickhouse(revenue_by_category, "revenue_by_category")
save_to_clickhouse(product_ratings, "product_ratings")
save_to_clickhouse(top_customers, "top_customers")
save_to_clickhouse(customers_by_country, "customers_by_country")
save_to_clickhouse(avg_check_by_customer, "avg_check_by_customer")
save_to_clickhouse(sales_trends, "sales_trends")
save_to_clickhouse(top_stores, "top_stores")
save_to_clickhouse(top_suppliers, "top_suppliers")
save_to_clickhouse(products_by_rating, "products_by_rating")

spark.stop()