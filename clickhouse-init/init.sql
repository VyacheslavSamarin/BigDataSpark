-- Создание таблиц для отчетов в ClickHouse

-- Таблица для топ-10 самых продаваемых продуктов
CREATE TABLE IF NOT EXISTS top_products (
    name String,
    total_quantity UInt32,
    total_revenue Float64
) ENGINE = MergeTree()
ORDER BY name;

-- Таблица для общей выручки по категориям продуктов
CREATE TABLE IF NOT EXISTS revenue_by_category (
    category String,
    total_revenue Float64
) ENGINE = MergeTree()
ORDER BY category;

-- Таблица для рейтинга и отзывов продуктов
CREATE TABLE IF NOT EXISTS product_ratings (
    name String,
    rating Float64,
    reviews UInt32
) ENGINE = MergeTree()
ORDER BY name;

-- Таблица для топ-10 клиентов по сумме покупок
CREATE TABLE IF NOT EXISTS top_customers (
    customer_id UInt32,
    first_name String,
    last_name String,
    total_spent Float64
) ENGINE = MergeTree()
ORDER BY customer_id;

-- Таблица для распределения клиентов по странам
CREATE TABLE IF NOT EXISTS customers_by_country (
    country String,
    count UInt32
) ENGINE = MergeTree()
ORDER BY country;

-- Таблица для среднего чека по клиентам
CREATE TABLE IF NOT EXISTS avg_check_by_customer (
    customer_id UInt32,
    avg_check Float64
) ENGINE = MergeTree()
ORDER BY customer_id;

-- Таблица для трендов продаж по времени
CREATE TABLE IF NOT EXISTS sales_trends (
    year UInt16,
    month UInt8,
    total_revenue Float64,
    total_quantity UInt32
) ENGINE = MergeTree()
ORDER BY (year, month);

-- Таблица для топ-5 магазинов по выручке
CREATE TABLE IF NOT EXISTS top_stores (
    name String,
    total_revenue Float64
) ENGINE = MergeTree()
ORDER BY name;

-- Таблица для топ-5 поставщиков по выручке
CREATE TABLE IF NOT EXISTS top_suppliers (
    name String,
    total_revenue Float64
) ENGINE = MergeTree()
ORDER BY name;

-- Таблица для продуктов по рейтингу
CREATE TABLE IF NOT EXISTS products_by_rating (
    name String,
    rating Float64
) ENGINE = MergeTree()
ORDER BY name;