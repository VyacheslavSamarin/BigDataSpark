INSERT INTO customers (customer_id, first_name, last_name, age, email, country, postal_code, pet_type, pet_name, pet_breed)
SELECT DISTINCT 
    sale_customer_id,
    customer_first_name,
    customer_last_name,
    customer_age,
    customer_email,
    customer_country,
    customer_postal_code,
    customer_pet_type,
    customer_pet_name,
    customer_pet_breed
FROM temp_data
WHERE sale_customer_id IS NOT NULL;

INSERT INTO sellers (seller_id, first_name, last_name, email, country, postal_code)
SELECT DISTINCT 
    sale_seller_id,
    seller_first_name,
    seller_last_name,
    seller_email,
    seller_country,
    seller_postal_code
FROM temp_data
WHERE sale_seller_id IS NOT NULL;

INSERT INTO products (product_id, name, category, price, weight, color, size, brand, material, description, rating, reviews, release_date, expiry_date)
SELECT DISTINCT 
    sale_product_id,
    product_name,
    product_category,
    product_price,
    product_weight,
    product_color,
    product_size,
    product_brand,
    product_material,
    product_description,
    product_rating,
    product_reviews,
    product_release_date,
    product_expiry_date
FROM temp_data
WHERE sale_product_id IS NOT NULL;

INSERT INTO stores (store_id, name, location, city, state, country, phone, email)
SELECT DISTINCT 
    ROW_NUMBER() OVER (ORDER BY store_name),
    store_name,
    store_location,
    store_city,
    store_state,
    store_country,
    store_phone,
    store_email
FROM temp_data
WHERE store_name IS NOT NULL;

INSERT INTO suppliers (supplier_id, name, contact, email, phone, address, city, country)
SELECT DISTINCT 
    ROW_NUMBER() OVER (ORDER BY supplier_name),
    supplier_name,
    supplier_contact,
    supplier_email,
    supplier_phone,
    supplier_address,
    supplier_city,
    supplier_country
FROM temp_data
WHERE supplier_name IS NOT NULL;

INSERT INTO dates (date_id, year, quarter, month, day, day_of_week, day_name, month_name)
SELECT DISTINCT 
    sale_date,
    EXTRACT(YEAR FROM sale_date),
    EXTRACT(QUARTER FROM sale_date),
    EXTRACT(MONTH FROM sale_date),
    EXTRACT(DAY FROM sale_date),
    EXTRACT(DOW FROM sale_date),
    TRIM(TO_CHAR(sale_date, 'Day')),
    TRIM(TO_CHAR(sale_date, 'Month'))
FROM temp_data
WHERE sale_date IS NOT NULL;

INSERT INTO sales (sale_id, customer_id, seller_id, product_id, store_id, supplier_id, date_id, quantity, total_price)
SELECT 
    id,
    sale_customer_id,
    sale_seller_id,
    sale_product_id,
    (SELECT store_id FROM stores WHERE name = temp_data.store_name),
    (SELECT supplier_id FROM suppliers WHERE name = temp_data.supplier_name),
    sale_date,
    sale_quantity,
    sale_total_price
FROM temp_data;