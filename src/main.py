from data_loader import load_and_clean
from analyzer import get_trends
import matplotlib.pyplot as plt

# 1. Load Data
df = load_and_clean('data/GlobalTemperatures.csv')

# 2. Analyze
df = get_trends(df)

# 3. Visualize [cite: 585]
plt.figure(figsize=(12,6))
plt.plot(df['Date'], df['Temperature'], alpha=0.3, label='Actual Temp')
plt.plot(df['Date'], df['Rolling_Avg'], color='red', label='12-Month Trend')
plt.title('Climate Trend Analysis')
plt.legend()
plt.savefig('outputs/trend_plot.png')
print("Analysis Complete. Check outputs folder.")