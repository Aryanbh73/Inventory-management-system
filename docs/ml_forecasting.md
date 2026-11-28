# Machine Learning & Demand Forecasting – RayyyInventory

## 1. Introduction

RayyyInventory incorporates a Machine Learning module to estimate future product demand using historical sales information.

The forecasting system helps identify expected inventory requirements and supports better stock replenishment decisions.

The model is developed using Python and Scikit-learn.

## 2. Machine Learning Algorithm

The project uses the **Random Forest Regressor** algorithm.

Random Forest is an ensemble learning algorithm that combines predictions from multiple decision trees to generate a final numerical prediction.

It is suitable for regression problems such as estimating future product sales.

The implemented model uses:
- Number of estimators: 100
- Random state: 42

## 3. Data Collection

Historical sales transactions are retrieved from the MySQL database.

The sales data is organized into daily records for individual products.

The preprocessing stage includes:
- Retrieving historical sales.
- Grouping transactions by date.
- Creating a continuous date range.
- Filling missing sales dates with zero.

This creates a consistent time-series dataset for forecasting.

## 4. Feature Engineering

The model uses the following features:

| Feature | Description |
|---|---|
| lag_1 | Previous day's sales |
| lag_7 | Sales from seven days earlier |
| rolling_7 | Seven-day rolling average |
| day_of_week | Day of the week |
| day_of_month | Day of the month |

These features help the model identify recent sales patterns and time-based trends.

## 5. Forecasting Workflow

```text
Historical Sales Data
         |
         v
Data Preprocessing
         |
         v
Daily Sales Time Series
         |
         v
Feature Engineering
         |
         v
Random Forest Regressor
         |
         v
Future Demand Prediction
         |
         v
7-Day / 30-Day Forecast
```

## 6. Forecasting Horizons

The system supports two forecasting periods:

**7-Day Forecast**
- Estimates product demand for the next seven days.
- Helps with short-term inventory planning.
- Supports near-term replenishment decisions.

**30-Day Forecast**
- Estimates demand over the next thirty days.
- Helps with longer-term stock planning.
- Provides an overview of expected inventory requirements.

## 7. Fallback Forecasting

Machine learning models require sufficient historical data to generate meaningful predictions.

When the available historical sales data is insufficient, the system uses a recent-average-demand fallback approach.

This allows the forecasting functionality to remain available even when a product has limited sales history.

## 8. Model Evaluation

The forecasting module uses two regression evaluation metrics.

### Mean Absolute Error (MAE)

MAE calculates the average absolute difference between actual and predicted values.

A lower MAE indicates smaller average prediction errors.

### Root Mean Squared Error (RMSE)

RMSE measures prediction errors while penalizing larger errors more heavily.

A lower RMSE generally indicates better prediction performance.

Actual evaluation values depend on the available dataset and testing results.

## 9. Integration with Inventory Management

The forecasting module is connected to the reorder recommendation engine.

Predicted demand is considered alongside current inventory and safety stock to estimate the recommended purchase quantity.

This connects historical sales analysis with practical inventory planning.

## 10. Conclusion

The machine learning component makes RayyyInventory more than a traditional inventory tracking application.

By using historical sales data, feature engineering and Random Forest regression, the system provides future demand estimates that support inventory monitoring and replenishment decisions.

---

**Project:** RayyyInventory – Smart Inventory Management System  
**Algorithm:** Random Forest Regressor  
**Framework:** Scikit-learn  
**Developer:** Aryan Bhardwaj