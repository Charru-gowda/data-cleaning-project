# Data Cleaning and Preprocessing Project

## Overview
This project demonstrates comprehensive data cleaning and preprocessing techniques on an air quality dataset. The project involves identifying and fixing common data quality issues including missing values, duplicates, inconsistent formatting, and data type corrections.

## Dataset Information
- **Dataset**: Air Quality Data (city_day.csv)
- **Size**: 29,000+ records
- **Domain**: Environmental/Air Quality measurements
- **Time Period**: Daily air quality readings with multiple pollutant measurements

## Data Quality Issues Identified

### 1. Missing Values
- Multiple columns had missing/null values
- Numeric columns: Pollutant concentration values
- Categorical columns: Air quality categories

### 2. Data Type Issues
- Date column stored as string instead of datetime
- Mixed data types in some columns

### 3. Text Inconsistencies
- City names had inconsistent capitalization
- Column headers with spaces and mixed cases

### 4. Potential Duplicates
- Checked for duplicate records across all columns

## Cleaning Process

### Step 1: Data Exploration
```python
print("Shape before cleaning:", df.shape)
print("Missing values:", df.isnull().sum())
```

### Step 2: Missing Value Treatment
- **Numeric columns**: Filled with median values (robust against outliers)
- **Categorical columns**: Filled with mode (most frequent value)
- **Rationale**: Median is less sensitive to outliers than mean for numeric data

### Step 3: Duplicate Removal
- Removed duplicate rows using `drop_duplicates()`
- Preserved data integrity while eliminating redundancy

### Step 4: Date Standardization
- Converted date strings to datetime format using `pd.to_datetime()`
- Added error handling with `errors='coerce'`

### Step 5: Text Standardization
- Standardized city names to lowercase
- Removed leading/trailing whitespaces using `str.strip()`

### Step 6: Column Header Cleanup
- Converted all column names to lowercase
- Replaced spaces with underscores for better code compatibility

## Tools and Technologies
- **Python 3.x**
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical operations and data type handling

## Key Code Implementation

```python
# Missing value handling
for col in df.select_dtypes(include=[np.number]):
    if df[col].isnull().sum() > 0:
        median_val = df[col].median()
        df[col] = df[col].fillna(median_val)

# Text standardization
df['City'] = df['City'].str.strip().str.lower()

# Date conversion
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

# Column standardization
df.columns = df.columns.str.lower().str.replace(" ", "_")
```

## Results Summary

| Metric            | Before Cleaning             | After Cleaning                         |
|-------------------|-----------------------------|----------------------------------------|
| Dataset Shape     | 29,000+ rows                | 29,000+ rows (after duplicate removal) |
| Missing Values    | Multiple columns with nulls | 0 missing values                       |
| Data Types        | Mixed/incorrect types       | Properly formatted                     |
| Text Consistency  | Inconsistent formatting     | Standardized lowercase                 |
| Date Format       | String format               | DateTime objects                       |

## Files in Repository

1. **city_day.csv** - Original raw dataset
2. **city_day_cleaned.csv** - Cleaned dataset ready for analysis
3. **data_cleaning.py** - Python script with complete cleaning process
4. **README.md** - This documentation file

## Key Learning Outcomes

- **Data Quality Assessment**: Learned to systematically identify data quality issues
- **Missing Value Strategy**: Implemented appropriate imputation methods (median for numeric, mode for categorical)
- **Data Standardization**: Applied consistent formatting across text and numeric data
- **Automation**: Created reusable code for data cleaning pipeline
- **Best Practices**: Followed industry standards for data preprocessing

## How to Run

1. Clone this repository
2. Install required packages: `pip install pandas numpy`
3. Run the cleaning script: `python data_cleaning.py`
4. The cleaned dataset will be saved as `city_day_cleaned.csv`

## Technical Skills Demonstrated

- Python programming for data analysis
- Pandas library for data manipulation
- NumPy for numerical operations
- Data type conversions and error handling
- Systematic approach to data quality issues
- Documentation and code organization

## Future Enhancements

- Add data visualization to show before/after comparisons
- Implement outlier detection and treatment
- Create automated data quality reports
- Add unit tests for the cleaning functions

---
This project showcases practical data cleaning skills essential for any data analysis or machine learning pipeline.