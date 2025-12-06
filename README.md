# Orders Analytics Pipeline

This project is a small end-to-end pipeline that takes a raw orders dataset, cleans it, loads it into PostgreSQL, and builds a set of customer analytics. It’s designed to mirror the structure of a typical data workflow: Python for ingestion and cleaning, SQL for modeling, and a notebook for analysis and visualization.

## What the pipeline does
- Reads raw order data from JSON  
- Cleans inconsistent values (null amounts, negative amounts, status formatting)  
- Loads the cleaned output into PostgreSQL  
- Builds an aggregated customer metrics table  
- Produces a few visual summaries in a Jupyter notebook  

## Tools Used
- Python (pandas, psycopg2)
- PostgreSQL
- SQL
- Jupyter Notebook
- Matplotlib / Seaborn for charts

## Outputs
The notebook generates four simple visuals that are exported to the `images/` folder:
- Total spend by customer  
- Order status breakdown  
- Average order amount  
- First → last order timeline  

## Why I built it
I wanted a compact example that shows the full flow of data: extract, clean, load, model, and visualize.  
It’s intentionally simple, but the structure reflects how real data pipelines are organized.

## Project Structure
```text
orders-analytics-pipeline/
│
├── etl.py
├── dashboard.ipynb
├── data.json
├── clean_orders.csv
│
├── images/
│   ├── total_spent_by_customer.png
│   ├── orders_by_status.png
│   ├── avg_order_amount.png
│   └── customer_activity_timeline.png
│
└── README.md
## Notes The project runs locally using a PostgreSQL instance. The notebook connects directly to the database to query the customer_metrics table and create the visuals.