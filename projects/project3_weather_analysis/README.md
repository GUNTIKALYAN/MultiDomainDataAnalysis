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