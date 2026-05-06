CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    name VARCHAR(255),
    category VARCHAR(255),
    price DECIMAL(10, 2),
    weight DECIMAL(10, 2),
    color VARCHAR(50),
    size VARCHAR(50),
    brand VARCHAR(255),
    material VARCHAR(255),
    description TEXT,
    rating DECIMAL(3, 2),
    reviews INTEGER,
    release_date DATE,
    expiry_date DATE
);