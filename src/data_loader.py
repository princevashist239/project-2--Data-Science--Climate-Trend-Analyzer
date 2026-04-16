import pandas as pd

def load_and_clean(file_path):
    df = pd.read_csv(file_path)
    # Handle missing values: Fill with mean [cite: 542]
    df['Temperature'] = df['Temperature'].fillna(df['Temperature'].mean())
    # Convert dates to datetime 
    df['Date'] = pd.to_datetime(df['Date'])
    df = df.sort_values(by='Date') 
    return df