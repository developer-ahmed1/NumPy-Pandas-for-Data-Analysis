# NumPy & Pandas for Data Analysis - Task 04

This repository contains the source code and generated report for PKCERT Task 04, which covers NumPy and Pandas fundamentals, along with a mini-project for exploratory data analysis.

## Repository Contents

- **`part_a_numpy.py`**: Covers basic NumPy array creation, slicing, reshaping, broadcasting, vectorization vs loops benchmark, and linear algebra operations.
- **`part_b_pandas.py`**: Covers Pandas Series/DataFrame creation, column manipulation, sorting, filtering, aggregations, and inner/left/right/outer joins.
- **`part_c_analysis.py`**: Automatically downloads, cleans, and analyzes the public Titanic dataset using Pandas.
- **`generate_report.py`**: Python script that programmatically compiles the Microsoft Word report (`Task_04_Data_Analysis_Report.docx`) with custom styling, explanations, and placeholder boxes for console screenshots.
- **`Task_04_Data_Analysis_Report.docx`**: The generated final report document ready for screenshots.

---

## Part C: Titanic Dataset Data Analysis Project

### 1. Dataset Overview
The dataset contains information about 891 passengers on the Titanic. The key variables analyzed are:
- `PassengerId`, `Name` (Identifiers)
- `Survived` (0 = No, 1 = Yes)
- `Pclass` (Passenger ticket class: 1st, 2nd, or 3rd)
- `Sex` (Gender)
- `Age` (Age in years)
- `Fare` (Ticket price)
- `Embarked` (Port of embarkation: C = Cherbourg, Q = Queenstown, S = Southampton)
- `Cabin` (Cabin number)

### 2. Data Cleaning Process
The raw Titanic dataset contained missing entries in three columns:
- **`Age` (177 missing)**: Replaced missing values with the median age (28) of all passengers to prevent skewing the distribution.
- **`Embarked` (2 missing)**: Replaced missing entries with the mode port ('S' for Southampton), which is the most frequent value.
- **`Cabin` (687 missing)**: Since ~77% of rows were null, deleting this column or rows would remove valuable data. Missing entries were filled with 'Unknown'.

### 3. Key Findings & Insights
- **Gender and Survival**: Female passengers had a survival rate of **74.2%**, compared to only **18.9%** for male passengers. This shows the clear priority given to women and children during evacuation.
- **Socio-Economic Class and Survival**: First-class passengers had a **63.0%** survival rate, second-class had **47.3%**, and third-class had **24.2%**. This highlights the impact of socio-economic status on evacuation outcomes.
- **Fares by Port**: Passengers who embarked at Cherbourg paid the highest average fare of **$59.95**, compared to Southampton (**$27.24**) and Queenstown (**$13.28**), showing that a higher proportion of wealthy travelers boarded at Cherbourg.

---

## How to Run the Scripts

Ensure you have Python 3 installed, along with `numpy`, `pandas`, and `python-docx` for document generation:

```bash
pip install numpy pandas python-docx
```

### Run NumPy Fundamentals:
```bash
python part_a_numpy.py
```

### Run Pandas Fundamentals:
```bash
python part_b_pandas.py
```

### Run Mini Project Analysis:
```bash
python part_c_analysis.py
```

### Re-generate the Word Report Document:
```bash
python generate_report.py
```
