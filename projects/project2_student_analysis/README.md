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



