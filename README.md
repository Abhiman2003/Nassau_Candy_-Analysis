# Nassau Candy – Supply Chain & Business Analytics

## Project Overview
This project analyzes Nassau Candy's sales, profitability, product performance, factory performance, regional distribution, and shipping operations.

The goal is to transform raw business data into meaningful insights and present them through an interactive Streamlit dashboard.

## Tools & Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SQL
- Plotly
- Streamlit
- Jupyter Notebook

## Project Features
- Data cleaning and validation
- Exploratory Data Analysis (EDA)
- Feature engineering
- Sales and gross profit analysis
- Factory performance comparison
- Product performance analysis
- Regional and state-level analysis
- Factory-to-region and factory-to-state route analysis
- Shipping mode analysis
- Interactive dashboard filters
- Downloadable filtered dataset

## Key Business Insights

- Total Sales: $141,783.63
- Total Gross Profit: $93,442.80
- Gross Profit Margin: 65.91%
- Total Orders: 8,549
- Total Units Sold: 38,654

### Additional Findings
- Lot's O' Nuts generated the highest sales and gross profit among the factories.
- Pacific was the leading region by sales.
- Triple Dazzle Caramel was the top product by sales.
- Standard Class was the most frequently used shipping mode.

## Dashboard

The interactive dashboard provides an overview of business performance through KPI cards, charts, filters, and data tables.

## Data Quality Note

The source dataset contains unusually large differences between order dates and shipping dates. Shipping lead-time metrics should therefore be treated cautiously until the original date information is verified.

## Project Structure

```text
Nassau_Candy_-Analysis/
│
├── data/
│   └── raw/
│       └── Nassau Candy Distributor.csv
│
├── notebooks/
│   ├── 01_analysis.ipynb
│   ├── 02_data_validation_cleaning.ipynb
│   ├── 03_feature_engineering.ipynb.ipynb
│   └── feature_engineered_data.csv
│
├── dashboard/
│   └── app.py
│
└── README.md
```

## How to Run the Dashboard

1. Clone the repository.
2. Install the required Python libraries.
3. Open the project folder in Terminal.
4. Run:

streamlit run dashboard/app.py

## Author
Abhiman Guchhait

Aspiring Data Analyst
