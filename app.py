import pandas as pd

df = pd.read_csv("dataset/chennai_tech_career_intelligence_2026_1.csv")

print(df.head())
print(df.shape)
print(df.info())
print("\nMissing Values:")
print(df.isnull().sum())

# Handle missing values

df['probation_period'] = df['probation_period'].fillna('Not Specified')


# Check missing values again

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nDataset Shape:")
print(df.shape)

#  Job Categories

print("\nJob Categories:")
print(df['job_category'].value_counts().head(10))


# Job Category Analysis

print("\nJob Categories:")
category_count = df['job_category'].value_counts().head(10)
print(category_count)


# Salary Analysis

print("\nSalary Analysis:")
print("Average Minimum Salary:", df['salary_minimum'].mean())
print("Average Maximum Salary:", df['salary_maximum'].mean())
print("Highest Salary:", df['salary_maximum'].max())
print("Lowest Salary:", df['salary_minimum'].min())


 #LOCATION ANALYSIS


print("\nJOB LOCATIONS")
print(df['location_city'].value_counts().head(10))


#WORK MODE ANALYSIS

print("\n WORK MODE ANALYSIS")
print(df['work_mode'].value_counts())


# EXP LVL ANALYSIS

print("\n EXPERIENCE LEVEL ANALYSIS ")
print(df['experience_level'].value_counts())


# COMPANY ANALYSIS

print("\n TOP 10 COMPANIES")
print(df['company_name'].value_counts().head(10))


#EMP TYPE ANALYSIS

print("\n EMPLOYMENT TYPE ANALYSIS ")
print(df['employment_type'].value_counts())

#TECH DOMAIN ANALYSIS

print("\n TECHNICAL DOMAIN ANALYSIS ")
print(df['technical_domain'].value_counts().head(10))


#SKILLS ANALYSIS

print("\n TOP 10 REQUIRED SKILLS ")
skills = (
    df['skills_extracted']
    .dropna()
    .str.split(',')
    .explode()
    .str.strip()
)

print(skills.value_counts().head(10))


#ACTIVE JOB ANALYSIS

print("\n ACTIVE JOB ANALYSIS")
print(df['is_active'].value_counts())


#CAREER GROWTH ANALYSIS

print("\n CAREER GROWTH ANALYSIS")
growth = pd.to_numeric(
    df['career_growth_index'].str.replace('%', ''),
    errors='coerce'
)
print("Average Career Growth:", growth.mean())
print("Highest Career Growth:", growth.max())
print("Lowest Career Growth:", growth.min())


#FINALLY

print("\n FINAL DATASET SUMMARY")
print("Total Job Records:", len(df))
print("Total Columns:", len(df.columns))
print("Total Missing Values:", df.isnull().sum().sum())
print("\nDATA ANALYSIS COMPLETED SUCCESSFULLY!")









