import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ---1. Understand the Data ---
try:
    # Load the dataset
    df = pd.read_csv(r"C:\Users\safna\Downloads\greendestination (1) (1).csv")
    print("Successfully loaded the dataset.\n")

    # --- 2. Calculate Attrition Rate ---
    print("--- Attrition Rate Analysis ---")
    total_employees = len(df)
    employees_left = df['Attrition'].value_counts().get('Yes', 0)
    attrition_rate = (employees_left / total_employees) * 100

    print(f"Total Employees: {total_employees}")
    print(f"Number of Employees Who Left: {employees_left}")
    print(f"Attrition Rate: {attrition_rate:.2f}%\n")


    # --- 3. Explore Factors (Age, Years, Income) ---
    print("--- Generating Visualizations ---")

    # Set the style for the plots
    sns.set_style("whitegrid")

    # Age vs. Attrition
    plt.figure(figsize=(12, 7))
    sns.histplot(data=df, x='Age', hue='Attrition', multiple='stack', kde=True, palette={'Yes': '#FF5733', 'No': '#33C1FF'})
    plt.title('Age Distribution by Attrition', fontsize=16)
    plt.xlabel('Age', fontsize=12)
    plt.ylabel('Number of Employees', fontsize=12)
    plt.savefig('age_vs_attrition.png')
    print("Saved chart: age_vs_attrition.png")

    # Years at Company vs. Attrition
    plt.figure(figsize=(12, 7))
    sns.histplot(data=df, x='YearsAtCompany', hue='Attrition', multiple='stack', kde=True, palette={'Yes': '#FF5733', 'No': '#33C1FF'})
    plt.title('Years at Company by Attrition', fontsize=16)
    plt.xlabel('Years at Company', fontsize=12)
    plt.ylabel('Number of Employees', fontsize=12)
    plt.savefig('years_at_company_vs_attrition.png')
    print("Saved chart: years_at_company_vs_attrition.png")

    # Monthly Income vs. Attrition
    plt.figure(figsize=(12, 7))
    sns.histplot(data=df, x='MonthlyIncome', hue='Attrition', multiple='stack', kde=True, palette={'Yes': '#FF5733', 'No': '#33C1FF'})
    plt.title('Monthly Income Distribution by Attrition', fontsize=16)
    plt.xlabel('Monthly Income', fontsize=12)
    plt.ylabel('Number of Employees', fontsize=12)
    plt.savefig('income_vs_attrition.png')
    print("Saved chart: income_vs_attrition.png\n")

    print("Analysis complete. All charts have been saved to your directory.")

except FileNotFoundError:
    print("Error: 'greendestination (1).csv' not found.")
    print("Please make sure the CSV file is in the same directory as the script.")