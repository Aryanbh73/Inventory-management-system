# 🏪 RayyyInventory – Smart Inventory Management System

A smart inventory management application built using **Python, MySQL, Streamlit and Machine Learning**.

RayyyInventory helps businesses manage products, suppliers, sales, purchases and stock levels through a centralized dashboard. It also uses machine learning to forecast future product demand and generate inventory reorder recommendations.

---

## 🚀 Key Features

### 📊 1. Interactive Dashboard
- Total products and available stock
- Low-stock and out-of-stock products
- Total inventory value
- Sales overview and top-selling products
- Visual inventory analytics

### 📦 2. Product Management
- Add, view, update and delete products
- Search and filter products
- Track current stock and minimum stock levels
- Maintain product and supplier information

### 🏢 3. Supplier Management
- Add and manage suppliers
- Update supplier information
- Map products to suppliers
- Maintain supplier records

### 💰 4. Sales Management
- Record product sales
- Automatically reduce available stock
- Maintain sales transaction history
- Identify products approaching minimum stock levels

### 🛒 5. Purchase Management
- Create purchase orders
- Assign suppliers and products
- Track pending purchase orders
- Receive purchases and update stock
- Maintain purchase transaction records

### 🤖 6. Machine Learning & Demand Forecasting
- Predict future product demand using a Random Forest Regressor
- Generate 7-day and 30-day demand forecasts
- Compare historical and predicted demand
- Use recent average demand as a fallback when historical data is insufficient
- Evaluate model performance using MAE and RMSE

### ⚠️ 7. Inventory Alerts & Reorder Recommendations
- Identify low-stock products
- Detect out-of-stock products
- Generate recommended purchase quantities
- Categorize inventory as HEALTHY, REORDER or OUT OF STOCK

### 📈 8. Inventory Analytics
- Sales revenue analysis
- Purchase expense analysis
- Product-wise sales
- Sales and purchase trends
- Inventory analysis and visualizations

### 🔄 9. Data Synchronization
- Export inventory records to Excel
- Synchronize inventory data with Google Sheets
- Support manual data synchronization
- Maintain MySQL as the primary database

---

## 🛠️ Technology Stack

| Component | Technologies |
|---|---|
| Programming Language | Python |
| Frontend & Dashboard | Streamlit |
| Database | MySQL |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| ML Algorithm | Random Forest Regressor |
| Excel Integration | OpenPyXL |
| Google Sheets Integration | gspread, Google Sheets API |
| Version Control | Git and GitHub |

---

## 🏗️ System Architecture

```text
                   USER
                    |
                    v
             STREAMLIT DASHBOARD
                    |
                    v
              PYTHON BACKEND
                    |
          +---------+---------+
          |         |         |
       Products  Suppliers  Transactions
          |         |         |
          +---------+---------+
                    |
               MYSQL DATABASE
                    |
          +---------+---------+
          |                   |
          v                   v
      ML PIPELINE        DATA EXPORT
          |                   |
          v              +----+----+
   DEMAND FORECASTING    Excel   Google Sheets
          |
          v
    REORDER ENGINE
          |
          v
   AI RECOMMENDATIONS
```

---

## 🧠 Machine Learning Methodology

RayyyInventory uses a **Random Forest Regressor** to estimate future product demand from historical sales transactions.

### Data Preparation
- Retrieve historical sales records from MySQL.
- Organize sales into daily time-series data.
- Fill missing dates with zero sales.
- Generate features for model training.

### Features Used
- `lag_1`: Previous day's sales
- `lag_7`: Sales from seven days earlier
- `rolling_7`: Seven-day rolling average
- `day_of_week`: Day of the week
- `day_of_month`: Day of the month

### Forecasting Process

```text
Historical Sales
       |
       v
Data Preprocessing
       |
       v
Feature Engineering
       |
       v
Random Forest Regressor
       |
       v
7-Day / 30-Day Forecast
       |
       v
Reorder Recommendations
```

### Model Evaluation

The model uses two evaluation metrics:

- **MAE (Mean Absolute Error):** Measures the average absolute difference between actual and predicted demand.
- **RMSE (Root Mean Squared Error):** Measures prediction error while giving greater weight to larger errors.

Actual evaluation values depend on the available sales data and testing process.

---

## 📦 Reorder Recommendation Logic

The reorder engine compares predicted demand and current stock to estimate the quantity that should be ordered.

**Formula:**

```text
Recommended Order =
max(0, Forecast Demand + Safety Stock - Current Stock)
```

The system uses minimum stock requirements when determining safety stock.

Inventory status:

- **OUT OF STOCK:** No available inventory.
- **REORDER:** Stock requires replenishment.
- **HEALTHY:** Stock is currently sufficient.

---

## 🗄️ Database Overview

MySQL is used as the central database.

| Table | Purpose |
|---|---|
| Products | Stores product details and stock information |
| Suppliers | Stores supplier information |
| Transactions | Records sales and purchase transactions |
| Purchase Orders | Maintains purchase order details |
| Purchase Order Items | Stores products and quantities in each order |

---

## 📁 Project Structure

```text
Smart-Inventory-Management-System/
│
├── backend/
│   ├── app.py
│   ├── database.py
│   ├── products.py
│   ├── suppliers.py
│   ├── sales.py
│   ├── purchases.py
│   ├── inventory.py
│   ├── purchase_orders.py
│   ├── excel_sync.py
│   └── google_sheets.py
│
├── dashboard/
│   └── dashboard.py
│
├── ml/
│   ├── data_preparation.py
│   ├── forecasting.py
│   └── reorder_engine.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

*The structure above is representative. Keep only filenames and folders that actually exist in your repository.*

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/Aryanbh73/Inventory-management-system.git
```

### 2. Navigate to the project folder

```bash
cd Inventory-management-system
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure MySQL

- Ensure MySQL is installed and running.
- Create the project database.
- Configure database connection details in the project's existing database configuration.
- Ensure the required database tables are available.

### 7. Run the application

```bash
streamlit run dashboard/dashboard.py
```

The application will generally be available at:

```text
http://localhost:8501
```

---

## 🔐 Security Notes

- Keep database passwords and API credentials private.
- Do not upload Google Service Account JSON files to GitHub.
- Store sensitive credentials locally and exclude them through `.gitignore`.
- Avoid sharing private configuration files publicly.

---

## 🔮 Future Scope

- User authentication and role-based access
- Multi-warehouse inventory management
- Improved forecasting with additional historical data
- Automated supplier notifications
- Advanced inventory optimization
- Cloud deployment

---

## 👨‍💻 Developed By

**Aryan Bhardwaj**

MCA – Artificial Intelligence  
Bennett University

**Project:** RayyyInventory – Smart Inventory Management System

---

⭐ If you find this project interesting, consider exploring the repository and its implementation.