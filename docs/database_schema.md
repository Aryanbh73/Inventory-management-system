# Database Schema – RayyyInventory

## 1. Introduction

RayyyInventory uses MySQL as its primary database to store and manage inventory-related information. The database maintains product details, supplier records, sales transactions, purchase records and purchase order information.

The database helps maintain consistent inventory records and supports dashboard analytics and machine learning-based demand forecasting.

## 2. Database Tables

### A. Products

Stores information about products available in the inventory.

| Column | Description |
|---|---|
| product_id | Unique product identifier |
| product_name | Name of the product |
| category | Product category |
| supplier_id | Associated supplier |
| purchase_price | Product purchase price |
| selling_price | Product selling price |
| current_stock | Available stock quantity |
| minimum_stock | Minimum required stock |
| location | Product storage location |

**Purpose:** Maintains product information and current inventory levels.

### B. Suppliers

Stores supplier information.

| Column | Description |
|---|---|
| supplier_id | Unique supplier identifier |
| supplier_name | Supplier name |
| phone | Contact number |
| email | Email address |
| address | Supplier address |

**Purpose:** Maintains supplier details and supports product procurement.

### C. Transactions

Records inventory-related sales and purchase activities.

| Column | Description |
|---|---|
| transaction_id | Unique transaction identifier |
| product_id | Associated product |
| transaction_type | SALE or PURCHASE |
| quantity | Transaction quantity |
| price | Unit transaction price |
| total_amount | Total transaction value |
| transaction_date | Date of transaction |

**Purpose:** Maintains transaction history and provides historical sales data for demand forecasting.

### D. Purchase Orders

Stores purchase order information.

| Column | Description |
|---|---|
| purchase_order_id | Unique purchase order identifier |
| supplier_id | Associated supplier |
| order_date | Purchase order date |
| status | Order status |
| total_amount | Total order value |

**Purpose:** Tracks purchase orders and their receiving status.

### E. Purchase Order Items

Stores individual products included in purchase orders.

| Column | Description |
|---|---|
| item_id | Unique item identifier |
| purchase_order_id | Associated purchase order |
| product_id | Associated product |
| quantity | Ordered quantity |
| unit_price | Price per unit |
| total_price | Total item price |

**Purpose:** Maintains product-level details within each purchase order.

## 3. Database Relationships

The main relationships are:

- One supplier can be associated with multiple products.
- One product can have multiple transactions.
- One supplier can have multiple purchase orders.
- One purchase order can contain multiple purchase order items.
- One product can appear in multiple purchase order items.

## 4. Relationship Diagram

```text
SUPPLIERS
    |
    | 1 : Many
    |
PRODUCTS
    |
    +-------------------+
    |                   |
    | 1 : Many          | 1 : Many
    |                   |
TRANSACTIONS      PURCHASE_ORDER_ITEMS
                        |
                        | Many : 1
                        |
                  PURCHASE_ORDERS
                        |
                        | Many : 1
                        |
                    SUPPLIERS
```

## 5. Database Usage in the Application

MySQL supports the following operations:

- Product and supplier management.
- Stock updates after sales and purchases.
- Purchase order tracking.
- Transaction history.
- Dashboard calculations and analytics.
- Historical sales retrieval for machine learning forecasting.

## 6. Data Flow

1. Users perform operations through the Streamlit dashboard.
2. Python application logic processes the requested operations.
3. MySQL stores or retrieves the relevant information.
4. Inventory data is used by dashboard analytics.
5. Historical sales records are passed to the ML forecasting module.
6. Inventory data can also be exported to Excel and synchronized with Google Sheets.

## 7. Conclusion

The MySQL database provides centralized storage for RayyyInventory. Its structured tables support inventory operations, transaction tracking, reporting and demand forecasting.

---

**Project:** RayyyInventory – Smart Inventory Management System  
**Developer:** Aryan Bhardwaj  
**Programme:** MCA Artificial Intelligence  
**University:** Bennett University