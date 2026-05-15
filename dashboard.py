import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# Load Dataset
df = pd.read_csv("data/sales_data.csv")

# Convert Date Column
df['Date'] = pd.to_datetime(df['Date'])

# Extract Month
df['Month'] = df['Date'].dt.month

print("Dataset Loaded Successfully")

# =========================
# SET SEABORN STYLE
# =========================

sns.set_style("darkgrid")

# =========================
# BAR CHART
# =========================

plt.figure(figsize=(8,5))
sns.barplot(x='Product', y='Total_Sales', data=df)

plt.title("Product-wise Sales")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("visualizations/bar_chart.png")
plt.show()

# =========================
# BOX PLOT
# =========================

plt.figure(figsize=(8,5))
sns.boxplot(x='Product', y='Total_Sales', data=df)

plt.title("Sales Distribution by Product")

plt.tight_layout()
plt.savefig("visualizations/box_plot.png")
plt.show()

# =========================
# VIOLIN PLOT
# =========================

plt.figure(figsize=(8,5))
sns.violinplot(x='Region', y='Total_Sales', data=df)

plt.title("Region-wise Sales Distribution")

plt.tight_layout()
plt.savefig("visualizations/violin_plot.png")
plt.show()

# =========================
# HEATMAP
# =========================

correlation = df[['Quantity', 'Price', 'Total_Sales']].corr()

plt.figure(figsize=(6,5))
sns.heatmap(correlation, annot=True, cmap='coolwarm')

plt.title("Correlation Heatmap")

plt.tight_layout()
plt.savefig("visualizations/heatmap.png")
plt.show()

# =========================
# LINE CHART
# =========================

monthly_sales = df.groupby('Month')['Total_Sales'].sum()

plt.figure(figsize=(8,5))
sns.lineplot(x=monthly_sales.index, y=monthly_sales.values, marker='o')

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.tight_layout()
plt.savefig("visualizations/line_chart.png")
plt.show()

# =========================
# INTERACTIVE PLOTLY CHART
# =========================

fig = px.bar(
    df,
    x='Product',
    y='Total_Sales',
    color='Region',
    title='Interactive Product Sales Dashboard'
)

fig.show()

print("Dashboard Created Successfully!")