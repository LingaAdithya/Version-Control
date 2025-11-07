import pandas as pd

def load_csv(path):
    return pd.read_csv(path)

def drop_na(df):
    return df.dropna()

if __name__ == "__main__":
    print("This is a sample data cleaning script.")
