# System Architecture – RayyyInventory

## 1. Overview

RayyyInventory follows a modular architecture in which the dashboard, backend logic, database, machine learning components and data synchronization modules work together to manage inventory operations.

The application is developed using Python, Streamlit and MySQL, with Scikit-learn supporting demand forecasting.

## 2. High-Level Architecture

```text
                 USER
                   |
                   v
          STREAMLIT DASHBOARD
                   |
                   v
             PYTHON BACKEND
                   |
          +--------+--------+
          |        |        |
       Products Suppliers Transactions
          |        |        |
          +--------+--------+
                   |
                   v
              MYSQL DATABASE
                   |
          +--------+--------+
          |                 |
          v                 v
      ML PIPELINE       DATA SYNC
          |                 |
          v              +--+--+
   DEMAND FORECASTING   Excel  Google Sheets
          |
          v
     REORDER ENGINE
          |
          v
   RECOMMENDATIONS
```

## 3. Architecture Components

### A. Presentation Layer

The presentation layer is developed using Streamlit.

Responsibilities:
- Display inventory information.
- Provide forms for product and supplier management.
- Display sales and purchase records.
- Show charts, stock alerts and analytics.
- Present demand forecasts and reorder recommendations.

### B. Backend Layer

The backend is developed using Python.

Responsibilities:
- Process user operations.
- Manage product and supplier records.
- Handle sales and purchase transactions.
- Update stock quantities.
- Communicate with the MySQL database.
- Coordinate data synchronization.

### C. Database Layer

MySQL acts as the primary data storage system.

It stores:
- Product information
- Supplier information
- Sales and purchase transactions
- Purchase orders
- Purchase order items

### D. Machine Learning Layer

The ML module uses historical sales data to estimate future demand.

Main operations:
1. Retrieve historical sales.
2. Prepare daily sales records.
3. Generate time-based features.
4. Train or use the Random Forest Regressor.
5. Generate 7-day and 30-day forecasts.
6. Pass forecast results to the reorder engine.

### E. Data Synchronization Layer

The system supports exporting and synchronizing inventory information.

- Excel: Uses OpenPyXL for spreadsheet generation.
- Google Sheets: Uses gspread and Google Sheets API.
- MySQL remains the primary database.

## 4. Inventory Workflow

### Sales Workflow

```text
Select Product
      |
Enter Quantity
      |
Validate Stock
      |
Record Sale
      |
Reduce Available Stock
      |
Update Inventory
```

### Purchase Workflow

```text
Create Purchase Order
      |
Add Supplier and Products
      |
Set Status: PENDING
      |
Receive Purchase
      |
Increase Available Stock
      |
Record Purchase Transaction
      |
Set Status: RECEIVED
```

## 5. Machine Learning Workflow

The forecasting module uses historical sales transactions and engineered time-series features.

Input features:
- Previous-day sales
- Previous-week sales
- Seven-day rolling average
- Day of the week
- Day of the month

The Random Forest Regressor generates future demand estimates, which are used by the reorder engine to calculate suggested purchase quantities.

## 6. Design Benefits

- Modular organization of application components.
- Centralized inventory data management.
- Separation of business logic and presentation.
- Integration of machine learning with inventory operations.
- Support for external data synchronization.
- Easier maintenance and future expansion.

---

**Project:** RayyyInventory – Smart Inventory Management System  
**Developer:** Aryan Bhardwaj  
**Programme:** MCA Artificial Intelligence  
**University:** Bennett University