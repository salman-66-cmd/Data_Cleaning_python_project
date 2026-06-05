import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("C:/Users/acer/OneDrive/Documents/Data Cleaning/Mall_Customers.csv")

# Check Missing Values
print(df.isnull().sum())

# Remove Duplicates
df.drop_duplicates(inplace=True)

# Dataset Information
print(df.info())

# Age Distribution
plt.figure(figsize=(6,4))
sns.histplot(df["Age"], kde=True)
plt.title("Age Distribution")
plt.savefig("age_distribution.png")
plt.show()

# Gender Distribution
plt.figure(figsize=(6,4))
sns.countplot(x="Gender", data=df)
plt.title("Gender Distribution")
plt.savefig("gender_distribution.png")
plt.show()

# Income vs Spending Score
plt.figure(figsize=(6,4))
sns.scatterplot(
    x="Annual Income (k$)",
    y="Spending Score (1-100)",
    hue="Gender",
    data=df
)
plt.title("Income vs Spending Score")
plt.savefig("income_vs_spending.png")
plt.show()
