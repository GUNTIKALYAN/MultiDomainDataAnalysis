# Supermarket Sales Analysis

## Project Overview
This project analyzes supermarket sales data to uncover patterns in customer behavior, product performance, and revenue trends. The goal is to generate actionable business insights to improve sales and decision-making.

---

## Dataset Information
- Total Records: 2000
- Features: 14 (expanded to 24 after feature engineering)
- Key Columns:
  - Product_Line
  - Total
  - Customer_Type
  - Payment
  - Rating

---

## Workflow

1. Data Loading & Validation  
2. Data Cleaning & Feature Engineering  
3. Exploratory Data Analysis (EDA)  
4. Business Insights & Recommendations  
5. Report Generation  

---

## Key Insights

- Health & Beauty is the top-performing product line (~₹96,970 revenue)
- Peak sales occur on **Thursday**
- **Afternoon** is the highest revenue time period
- **Ewallet** is the most preferred payment method
- Yangon generates the highest revenue

---

## Business Recommendations

- Increase stock for high-performing product lines
- Run targeted promotions during peak hours
- Improve sales strategies on low-performing days
- Promote digital payments
- Improve low-rated product categories

---

## Project Structure
```
project1_sales_analysis/
│
├── notebook.ipynb
├── outputs/
│ ├── cleaned_data.csv
│ ├── summary_stats.csv
│ └── insights.txt
├── config.yaml
├── logs/
└── README.md
```


---

## Tools Used
- Python
- Pandas
- Matplotlib / Seaborn
- ReportLab

---

## Outcome
This project demonstrates end-to-end data analysis including preprocessing, visualization, and business decision-making.

---

# Student Performance Analysis

## Project Overview
This project analyzes student performance data to identify key factors influencing academic outcomes such as study habits, attendance, parental support, and online learning.

---

## Objectives
- Analyze the relationship between study hours and academic performance
- Evaluate the impact of attendance on final grades
- Understand the role of parental support
- Assess the effectiveness of online classes
- Generate actionable educational insights

---

## Dataset Information
- Rows: 1000 students
- Features: 12+ attributes including attendance, grades, study hours, etc.
- Data includes missing values and inconsistencies (cleaned during preprocessing)

---

## Process Workflow

### 1. Data Cleaning
- Handled missing values
- Removed invalid data (negative study hours)
- Dropped inconsistent columns
- Standardized column names

### 2. Feature Engineering
- Created performance categories
- Created attendance categories
- Calculated grade improvement

### 3. Exploratory Data Analysis
- Study vs performance
- Attendance impact
- Parental support analysis
- Online classes effect
- Correlation analysis

### 4. Insights & Findings
- No strong correlation between study hours and performance
- Attendance alone does not significantly impact grades
- Online learning has minimal measurable effect
- Performance depends on hidden factors beyond dataset

---

## Key Results
- Average Grade: ~80
- Average Attendance: ~85%
- Weak correlation across major features

---

## Recommendations
- Focus on quality of learning over quantity
- Implement personalized learning approaches
- Improve student engagement strategies
- Identify hidden factors affecting performance

---

## Project Structure
```
project2_student_analysis/
│
├── notebook.ipynb
├── outputs/
│ ├── cleaned_data.csv
│ ├── summary_stats.csv
│ └── insights.txt
├── config.yaml
├── logs/
└── README.md
```

---

## Outputs
- Cleaned dataset
- Visualizations
- PDF report
- Insights document

---

## Technologies Used
- Python
- Pandas
- Matplotlib / Seaborn
- ReportLab

---

# Weather Data Analysis Project

## Overview
This project analyzes multi-city weather data to uncover patterns in temperature, humidity, rainfall, and weather conditions. The goal is to extract meaningful insights and support data-driven decision-making for environmental and operational planning.

---

## Dataset
- Source: Simulated / Multi-city dataset
- Records: ~5400+
- Features:
  - Temperature (°C)
  - Humidity (%)
  - Wind Speed (km/h)
  - Precipitation (mm)
  - Weather Condition
  - Date & City

---

## Project Workflow

### 1. Data Cleaning
- Removed inconsistencies
- Standardized column names
- Converted date formats

### 2. Feature Engineering
- Temperature categories (Cold / Moderate / Hot)
- Weather severity score
- Rain indicator
- Day type (Weekday / Weekend)

### 3. Exploratory Data Analysis
- City-wise temperature comparison
- Rainfall distribution
- Time-series temperature trends
- Weather condition frequency
- Correlation analysis

### 4. Insights & Findings
- Identified high-risk weather regions
- Detected dominant weather factors
- Analyzed climate variability across cities

### 5. Report Generation
- Generated structured PDF report
- Exported visualizations
- Saved processed datasets

---

## Key Insights
- Temperature is the strongest driver of weather severity
- Certain cities show consistent extreme conditions
- Rainfall distribution is uneven across regions
- Weather patterns vary significantly by geography

---

## Applications
- Urban planning
- Disaster management
- Logistics optimization
- Climate monitoring

---

## Project Structure

```
project3_weather_analysis/
│
├── notebook.ipynb
├── README.md
├── config.yaml
├── outputs/
│ ├── cleaned_data.csv
│ ├── summary_stats.csv
│ └── insights.txt
├── logs/
│ └── pipeline.log
```
---

# Supermarket Sales Analysis

## Overview
This project performs data analysis on a real-world dataset to extract meaningful insights and support decision-making.

## Objectives
- Clean and preprocess raw data
- Perform exploratory data analysis (EDA)
- Identify key patterns and trends
- Generate actionable insights and recommendations
- Create visualizations and reports

## Tech Stack
- Python
- Pandas
- NumPy
- Matplotlib / Seaborn
- ReportLab (for PDF generation)

## Project Structure

```
project_name/
│
├── notebook.ipynb
├── config.yaml
├── outputs/
│ ├── cleaned_data.csv
│ ├── summary_stats.csv
│ └── insights.txt
└── logs/
```
---

# Finance Market Analysis Project

## Overview
This project performs a comprehensive financial data analysis on stock market data. It includes data cleaning, feature engineering, trend analysis, volatility measurement, and actionable trading insights.

The goal is to transform raw financial data into meaningful insights and decision-making strategies.

---

## Project Structure
```
project5_finance_analysis/
│
├── notebook.ipynb
├── README.md
├── config.yaml
├── outputs/
│ ├── cleaned_data.csv
│ ├── summary_stats.csv
│ └── insights.txt
├── logs/
│ └── run.log
```


---

## Key Features

- Data Cleaning & Preprocessing
- Time-Series Analysis
- Moving Averages (MA_7, MA_30)
- Daily Returns Calculation
- Volatility Measurement
- Trend Detection (Uptrend / Downtrend)
- Correlation Analysis
- Trading Strategy Insights

---

## Key Insights

- Market exhibits cyclical trends (uptrend & downtrend phases)
- Volatility indicates short-term risk fluctuations
- Moving averages help identify trend reversals
- Volume spikes align with major price movements

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn



