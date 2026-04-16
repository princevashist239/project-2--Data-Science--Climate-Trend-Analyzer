import pandas as pd

def get_trends(df):
    # 12-month rolling average to smooth noise [cite: 600]
    df['Rolling_Avg'] = df['Temperature'].rolling(window=12).mean()
    
    # Anomaly Detection using IQR [cite: 557]
    Q1 = df['Temperature'].quantile(0.25)
    Q3 = df['Temperature'].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    df['is_anomaly'] = (df['Temperature'] < lower_bound) | (df['Temperature'] > upper_bound)
    return df