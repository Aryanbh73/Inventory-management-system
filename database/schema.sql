-- ============================================================
-- Smart Inventory Management System — Database Schema
-- ============================================================

CREATE DATABASE IF NOT EXISTS smart_inventory;
USE smart_inventory;

-- ---------- suppliers ----------
CREATE TABLE IF NOT EXISTS suppliers (
    supplier_id   INT AUTO_INCREMENT PRIMARY KEY,
    supplier_name VARCHAR(255) NOT NULL,
    phone         VARCHAR(50),
    email         VARCHAR(255),
    address       TEXT,
    created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ---------- products ----------
CREATE TABLE IF NOT EXISTS products (
    product_id     INT AUTO_INCREMENT PRIMARY KEY,
    product_name   VARCHAR(255) NOT NULL,
    category       VARCHAR(100),
    supplier_id    INT,
    purchase_price DECIMAL(10, 2) DEFAULT 0.00,
    selling_price  DECIMAL(10, 2) DEFAULT 0.00,
    current_stock  INT DEFAULT 0,
    minimum_stock  INT DEFAULT 0,
    location       VARCHAR(255),
    created_at     TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (supplier_id) REFERENCES suppliers(supplier_id)
        ON DELETE SET NULL
);

-- ---------- transactions ----------
CREATE TABLE IF NOT EXISTS transactions (
    transaction_id   INT AUTO_INCREMENT PRIMARY KEY,
    product_id       INT NOT NULL,
    supplier_id      INT,
    transaction_type ENUM('SALE', 'PURCHASE') NOT NULL,
    quantity         INT NOT NULL,
    price            DECIMAL(10, 2) NOT NULL,
    total_amount     DECIMAL(12, 2) NOT NULL,
    transaction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (product_id) REFERENCES products(product_id)
        ON DELETE CASCADE,
    FOREIGN KEY (supplier_id) REFERENCES suppliers(supplier_id)
        ON DELETE SET NULL
);

-- ---------- purchase_orders ----------
CREATE TABLE IF NOT EXISTS purchase_orders (
    purchase_order_id INT AUTO_INCREMENT PRIMARY KEY,
    supplier_id       INT,
    total_amount      DECIMAL(12, 2) DEFAULT 0.00,
    status            ENUM('PENDING', 'RECEIVED') DEFAULT 'PENDING',
    order_date        TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (supplier_id) REFERENCES suppliers(supplier_id)
        ON DELETE SET NULL
);

-- ---------- purchase_order_items ----------
CREATE TABLE IF NOT EXISTS purchase_order_items (
    item_id           INT AUTO_INCREMENT PRIMARY KEY,
    purchase_order_id INT NOT NULL,
    product_id        INT NOT NULL,
    quantity          INT NOT NULL,
    unit_price        DECIMAL(10, 2) NOT NULL,
    total_price       DECIMAL(12, 2) NOT NULL,
    FOREIGN KEY (purchase_order_id) REFERENCES purchase_orders(purchase_order_id)
        ON DELETE CASCADE,
    FOREIGN KEY (product_id) REFERENCES products(product_id)
        ON DELETE CASCADE
);
