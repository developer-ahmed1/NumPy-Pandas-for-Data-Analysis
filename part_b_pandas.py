import pandas as pd

# 1. Series and DataFrame Creation
print("=== Series & DataFrame ===")
sales = pd.Series([100, 250, 300, 450], index=['Q1', 'Q2', 'Q3', 'Q4'], name="Sales")
print(sales)

df = pd.DataFrame({
    'Emp_ID': [101, 102, 103, 104, 105],
    'Name': ['Alice', 'Bob', 'Charlie', 'Diana', 'Ethan'],
    'Department': ['HR', 'Engineering', 'Marketing', 'Engineering', 'HR'],
    'Salary': [55000, 85000, 62000, 90000, 48000],
    'Bonus': [3000, 5000, 4000, 6000, 2000]
})
df['Total_Comp'] = df['Salary'] + df['Bonus']
df = df.rename(columns={'Name': 'Emp_Name'})
print("\nDataFrame:\n", df)

# 2. Indexing, Filtering, and Sorting
print("\n=== Indexing, Filtering, Sorting ===")
print("Columns selection:\n", df[['Emp_Name', 'Department']])
print("Loc selection:\n", df.loc[1:2, ['Emp_Name', 'Salary']])
print("Iloc selection:\n", df.iloc[0:2, 0:3])
print("Filtered (Engineering & Salary > 80k):\n", df[(df['Department'] == 'Engineering') & (df['Salary'] > 80000)])
print("Sorted by Salary:\n", df.sort_values(by='Salary', ascending=False))

# 3. Groupby
print("\n=== Groupby ===")
summary = df.groupby('Department').agg(
    Avg_Salary=('Salary', 'mean'),
    Total_Bonus=('Bonus', 'sum'),
    Count=('Emp_Name', 'count')
).reset_index()
print(summary)

# 4. Merging and Joining
print("\n=== Joins ===")
df_emps = pd.DataFrame({
    'Emp_ID': [201, 202, 203, 204, 205],
    'Name': ['Liam', 'Noah', 'Oliver', 'Emma', 'Sophia'],
    'Dept_ID': [10, 20, 10, 30, 40]
})
df_depts = pd.DataFrame({
    'Dept_ID': [10, 20, 30, 50],
    'Dept_Name': ['Finance', 'IT', 'Operations', 'Sales']
})

print("Inner:\n", pd.merge(df_emps, df_depts, on='Dept_ID', how='inner'))
print("Left:\n", pd.merge(df_emps, df_depts, on='Dept_ID', how='left'))
print("Right:\n", pd.merge(df_emps, df_depts, on='Dept_ID', how='right'))
print("Outer:\n", pd.merge(df_emps, df_depts, on='Dept_ID', how='outer'))
