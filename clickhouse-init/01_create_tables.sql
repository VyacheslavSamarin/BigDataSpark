-- Создание таблицы для топ-10 самых продаваемых продуктов
CREATE TABLE top_products (
    name String,
    total_quantity UInt32,
    total_revenue Float64
) ENGINE = MergeTree()
ORDER BY name;

-- Создание таблицы для общей выручки по категориям продуктов
CREATE TABLE revenue_by_category (
    category String,
    total_revenue Float64
) ENGINE = MergeTree()
ORDER BY category;

-- Создание таблицы для рейтинга и отзывов продуктов
CREATE TABLE product_ratings (
    name String,
    rating Float64,
    reviews UInt32
) ENGINE = MergeTree()
ORDER BY name;

-- Создание таблицы для топ-10 клиентов по сумме покупок
CREATE TABLE top_customers (
    customer_id UInt32,
    first_name String,
    last_name String,
    total_spent Float64
) ENGINE = MergeTree()
ORDER BY customer_id;

-- Создание таблицы для распределения клиентов по странам
CREATE TABLE customers_by_country (
    country String,
    count UInt32
) ENGINE = MergeTree()
ORDER BY country;

-- Создание таблицы для среднего чека по клиентам
CREATE TABLE avg_check_by_customer (
    customer_id UInt32,
    avg_check Float64
) ENGINE = MergeTree()
ORDER BY customer_id;

-- Создание таблицы для трендов продаж по времени
CREATE TABLE sales_trends (
    year UInt16,
    month UInt8,
    total_revenue Float64,
    total_quantity UInt32
) ENGINE = MergeTree()
ORDER BY (year, month);

-- Создание таблицы для топ-5 магазинов по выручке
CREATE TABLE top_stores (
    name String,
    total_revenue Float64
) ENGINE = MergeTree()
ORDER BY name;

-- Создание таблицы для топ-5 поставщиков по выручке
CREATE TABLE top_suppliers (
    name String,
    total_revenue Float64
) ENGINE = MergeTree()
ORDER BY name;

-- Создание таблицы для продуктов по рейтингу
CREATE TABLE products_by_rating (
    name String,
    rating Float64
) ENGINE = MergeTree()
ORDER BY name;