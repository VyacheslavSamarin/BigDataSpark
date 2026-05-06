from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *

spark = SparkSession.builder \
    .appName("BigDataSpark ETL Pipeline") \
    .config("spark.jars", "/opt/spark/jars/postgresql-42.2.23.jar") \
    .getOrCreate()

df = spark.read.option("header", "true").csv("/opt/spark/data/*.csv")

df.printSchema()
df.show(5)

customers_df = df.select(
    col("sale_customer_id").alias("customer_id"),
    col("customer_first_name").alias("first_name"),
    col("customer_last_name").alias("last_name"),
    col("customer_age").alias("age"),
    col("customer_email").alias("email"),
    col("customer_country").alias("country"),
    col("customer_postal_code").alias("postal_code"),
    col("customer_pet_type").alias("pet_type"),
    col("customer_pet_name").alias("pet_name"),
    col("customer_pet_breed").alias("pet_breed")
).distinct()

sellers_df = df.select(
    col("sale_seller_id").alias("seller_id"),
    col("seller_first_name").alias("first_name"),
    col("seller_last_name").alias("last_name"),
    col("seller_email").alias("email"),
    col("seller_country").alias("country"),
    col("seller_postal_code").alias("postal_code")
).distinct()

products_df = df.select(
    col("sale_product_id").alias("product_id"),
    col("product_name").alias("name"),
    col("product_category").alias("category"),
    col("product_price").alias("price"),
    col("product_weight").alias("weight"),
    col("product_color").alias("color"),
    col("product_size").alias("size"),
    col("product_brand").alias("brand"),
    col("product_material").alias("material"),
    col("product_description").alias("description"),
    col("product_rating").alias("rating"),
    col("product_reviews").alias("reviews"),
    col("product_release_date").alias("release_date"),
    col("product_expiry_date").alias("expiry_date")
).distinct()

stores_df = df.select(
    col("store_name").alias("name"),
    col("store_location").alias("location"),
    col("store_city").alias("city"),
    col("store_state").alias("state"),
    col("store_country").alias("country"),
    col("store_phone").alias("phone"),
    col("store_email").alias("email")
).distinct()

stores_df = stores_df.withColumn("store_id", monotonically_increasing_id())

suppliers_df = df.select(
    col("supplier_name").alias("name"),
    col("supplier_contact").alias("contact"),
    col("supplier_email").alias("email"),
    col("supplier_phone").alias("phone"),
    col("supplier_address").alias("address"),
    col("supplier_city").alias("city"),
    col("supplier_country").alias("country")
).distinct()

suppliers_df = suppliers_df.withColumn("supplier_id", monotonically_increasing_id())

dates_df = df.select(
    col("sale_date").alias("date_id")
).distinct()

dates_df = dates_df.withColumn("year", year(col("date_id"))) \
    .withColumn("quarter", quarter(col("date_id"))) \
    .withColumn("month", month(col("date_id"))) \
    .withColumn("day", dayofmonth(col("date_id"))) \
    .withColumn("day_of_week", dayofweek(col("date_id"))) \
    .withColumn("day_name", date_format(col("date_id"), "EEEE")) \
    .withColumn("month_name", date_format(col("date_id"), "MMMM"))

sales_df = df.select(
    col("id").alias("sale_id"),
    col("sale_customer_id").alias("customer_id"),
    col("sale_seller_id").alias("seller_id"),
    col("sale_product_id").alias("product_id"),
    col("sale_quantity").alias("quantity"),
    col("sale_total_price").alias("total_price"),
    col("sale_date").alias("date_id")
)

sales_df = sales_df.join(stores_df, df.store_name == stores_df.name, "left") \
    .select(
        sales_df.sale_id,
        sales_df.customer_id,
        sales_df.seller_id,
        sales_df.product_id,
        sales_df.quantity,
        sales_df.total_price,
        sales_df.date_id,
        stores_df.store_id
    )

sales_df = sales_df.join(suppliers_df, df.supplier_name == suppliers_df.name, "left") \
    .select(
        sales_df.sale_id,
        sales_df.customer_id,
        sales_df.seller_id,
        sales_df.product_id,
        sales_df.quantity,
        sales_df.total_price,
        sales_df.date_id,
        sales_df.store_id,
        suppliers_df.supplier_id
    )

def save_to_postgres(df, table_name):
    df.write \
        .format("jdbc") \
        .option("url", "jdbc:postgresql://postgres:5432/bigdataspark") \
        .option("dbtable", table_name) \
        .option("user", "user") \
        .option("password", "password") \
        .mode("append") \
        .save()

save_to_postgres(customers_df, "customers")
save_to_postgres(sellers_df, "sellers")
save_to_postgres(products_df, "products")
save_to_postgres(stores_df, "stores")
save_to_postgres(suppliers_df, "suppliers")
save_to_postgres(dates_df, "dates")
save_to_postgres(sales_df, "sales")

spark.stop()