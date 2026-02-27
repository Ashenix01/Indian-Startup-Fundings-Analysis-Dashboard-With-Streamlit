
# Indian Startup Funding Analysis

## Overview
This project analyzes Indian startup funding data using data cleaning, processing, and interactive visualization techniques. The analysis covers funding trends, investor patterns, and startup performance across multiple years.

## Project Structure
```
├── startup_funding.csv           # Raw funding data
├── startup_cleaned.csv           # Cleaned data
├── data_processing.ipynb         # Data cleaning script
└── app.py                        # Streamlit dashboard
```

## Data Processing

### Cleaning Steps
- **Column Renaming**: Standardized column names for consistency
- **Data Validation**: Removed invalid amounts and undisclosed values
- **Currency Conversion**: Converted USD amounts to INR (₹1 USD = ₹89.92)
- **Date Parsing**: Fixed malformed dates and converted to datetime format
- **Missing Values**: Dropped rows with missing critical information
- **Deduplication**: Cleaned investor and startup names

### Key Transformations
```python
# Amount cleaning: Removed commas, '+' signs, and invalid entries
# Date standardization: Fixed format inconsistencies
# Currency conversion: USD to INR
# Time features: Extracted year and month for trend analysis
```

## Dashboard Features

### 1. Overall Analysis
- **Key Metrics**: Total investment, maximum investment, average investment, startup count, investor count
- **Month-by-Month Trends**: Analyze funding activity by month or year
- **Visualizations**: Line charts for trends over time

### 2. Startup Analysis
- **Investment Summary**: Total funding, rounds, investors
- **Funding History**: Detailed timeline of all rounds
- **Investor Breakdown**: Which investors backed the startup

### 3. Investor Analysis
- **Investment Portfolio**: Startups, sectors, and cities invested in
- **Sector Analysis**: Pie charts showing sector distribution
- **Round Distribution**: Funding stage preferences
- **Geographic Spread**: City-wise investment breakdown
- **Investment Trends**: Year-wise investment patterns

## Technologies Used
- **Python**: Data processing and analysis
- **Pandas**: Data manipulation
- **Matplotlib**: Visualizations
- **Streamlit**: Interactive dashboard
- **NumPy**: Numerical computations

## How to Run

### Setup
```bash
pip install pandas matplotlib streamlit numpy
```

### Execute
```bash
streamlit run app.py
```

## Data Insights
- Tracks funding from 2015-2020
- Multiple investment rounds per startup
- Geographic distribution across Indian cities
- Sector-wise investment trends
- Investor preference patterns
