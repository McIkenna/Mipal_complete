CREATE SCHEMA mipal_schema;


CREATE TABLE inventory (
    id SERIAL PRIMARY KEY,
    product_name VARCHAR(100),
    quantity INT,
    price FLOAT
);

CREATE TABLE region (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100)
);

CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    role VARCHAR(50)
);

CREATE TABLE sales_record (
    id SERIAL PRIMARY KEY,
    sale_date DATE NOT NULL,
    amount NUMERIC(10, 2) NOT NULL, 
    quantity_sold INT NOT NULL,
    user_id INT REFERENCES users(id),
    product_id INT REFERENCES inventory(id),
    region_id INT REFERENCES region(id)
);

CREATE TABLE buyer_review (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id),
    product_id INT REFERENCES inventory(id),
    rating INT CHECK (rating BETWEEN 1 AND 5),
    review_text VARCHAR(300),
    review_date DATE NOT NULL
);

CREATE TABLE customer_search (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id),
    search_query VARCHAR(300),
    results_count INT,
    search_timestamp TIMESTAMP NOT NULL
);

