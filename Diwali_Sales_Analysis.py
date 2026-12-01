# Diwali Sales Data Analysis
# Source: code extracted from the user's pasted notebook text.
# Place sales_data (4).csv in the same directory as this script.

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# Load data
df = pd.read_csv("sales_data (4).csv", encoding="latin1")

# Inspect data
print(df.head())
print("Dataset shape:", df.shape)
print("Missing values before cleaning:")
print(df.isna().sum())
print("Duplicate rows before cleaning:", df.duplicated().sum())

# Remove unwanted columns
df.drop(["Status", "unnamed1"], axis=1, inplace=True)

# Remove rows with missing values
df.dropna(inplace=True)

# Convert gender values
df["Gender"] = df["Gender"].map({"M": "Male", "F": "Female"})

# Convert marital status values
df["Marital_Status"] = df["Marital_Status"].map(
    {0: "Single", 1: "Married"}
)

# Remove duplicate rows
df.drop_duplicates(inplace=True)

print("Dataset shape after cleaning:", df.shape)
print("Missing values after cleaning:")
print(df.isna().sum())
print(df.head())


# Helper function to display bar labels
def label_bars(ax):
    for container in ax.containers:
        ax.bar_label(container)


# Gender count
fig, axes = plt.subplots(
    nrows=1, ncols=2, facecolor="#DDFEDB", figsize=(15, 7)
)

gender_count = sns.countplot(
    x="Gender",
    data=df,
    hue="Gender",
    palette="magma",
    ax=axes[0],
)
axes[0].set_facecolor("#FEF3C6")
label_bars(gender_count)
axes[0].set_title("Customer Count by Gender")

# Total amount by gender
gender_amount = df.groupby("Gender")["Amount"].sum()

axes[1].pie(
    gender_amount,
    labels=gender_amount.index,
    autopct="%1.1f%%",
)
axes[1].set_title("Sales Amount by Gender")
plt.tight_layout()
plt.show()


# Sales amount by age group and state
fig, axes = plt.subplots(ncols=2, nrows=1, figsize=(25, 10))

sns.barplot(
    x="Age Group",
    y="Amount",
    data=df,
    errorbar=None,
    hue="Age Group",
    estimator="sum",
    palette="Set2",
    ax=axes[0],
)
axes[0].set_title("Sales Amount by Age Group")

sns.barplot(
    x="State",
    y="Amount",
    data=df,
    errorbar=None,
    hue="State",
    estimator="sum",
    palette="Set2",
    ax=axes[1],
)
axes[1].set_title("Sales Amount by State")
axes[1].tick_params(axis="x", rotation=90)

plt.tight_layout()
plt.show()


# Sales amount by product category and marital status
fig, axes = plt.subplots(ncols=2, nrows=1, figsize=(25, 10))

sns.barplot(
    x="Product_Category",
    y="Amount",
    data=df,
    errorbar=None,
    hue="Product_Category",
    estimator="sum",
    palette="Set2",
    ax=axes[0],
)
axes[0].set_title("Sales Amount by Product Category")
axes[0].tick_params(axis="x", rotation=90)

sns.barplot(
    x="Marital_Status",
    y="Amount",
    data=df,
    errorbar=None,
    hue="Marital_Status",
    estimator="sum",
    palette="Set2",
    ax=axes[1],
)
axes[1].set_title("Sales Amount by Marital Status")
plt.tight_layout()
plt.show()


# Conclusion from the original notebook:
# The notebook's analysis suggests that female customers aged 26-35,
# particularly from Uttar Pradesh, Maharashtra, and Karnataka, spend
# more on food, clothing, footwear, and electronic gadgets.
# Verify this conclusion against the charts and data before publishing.
