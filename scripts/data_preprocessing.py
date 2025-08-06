import pandas as pd

def load_data(filepath):
    """Load data from a CSV file."""
    return pd.read_csv(filepath)

def clean_data(df):
    """Placeholder for data cleaning logic."""
    # TODO: Implement data cleaning steps
    return df

if __name__ == "__main__":
    # Example usage
    df = load_data("../data/loan_data.csv")
    df_clean = clean_data(df)
    print(df_clean.head()) 