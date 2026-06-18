import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv('books_data.csv')

sns.set_style("whitegrid")
plt.rcParams['figure.dpi'] = 150

fig, axes = plt.subplots(2, 3, figsize=(15, 10))

# Chart 1 - Top 10 Most Expensive Books
top10 = df.nlargest(10, 'Price (£)')
axes[0,0].barh(top10['Title'].str[:30], top10['Price (£)'], color='steelblue')
axes[0,0].set_title('Top 10 Most Expensive Books')
axes[0,0].set_xlabel('Price (£)')

# Chart 2 - Price Distribution by Rating
sns.boxplot(x='Rating', y='Price (£)', data=df, ax=axes[0,1], palette='coolwarm')
axes[0,1].set_title('Price Distribution by Rating')

# Chart 3 - Rating Count
sns.countplot(x='Rating', data=df, ax=axes[0,2], palette='viridis')
axes[0,2].set_title('Books Count per Rating')

# Chart 4 - Price Histogram
sns.histplot(df['Price (£)'], bins=20, ax=axes[1,0], color='coral', kde=True)
axes[1,0].set_title('Price Distribution with KDE')

# Chart 5 - Heatmap
corr = df[['Price (£)', 'Rating']].corr()
sns.heatmap(corr, annot=True, cmap='coolwarm', ax=axes[1,1])
axes[1,1].set_title('Correlation Heatmap')

# Chart 6 - Avg Price per Rating
avg = df.groupby('Rating')['Price (£)'].mean()
axes[1,2].bar(avg.index, avg.values, color='mediumseagreen')
axes[1,2].set_title('Average Price per Rating')
axes[1,2].set_xlabel('Rating')
axes[1,2].set_ylabel('Avg Price (£)')

plt.suptitle('Books Data Visualization — CodeAlpha Internship', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('visualization.png', dpi=150)
plt.show()
