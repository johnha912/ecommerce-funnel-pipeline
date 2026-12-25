from pathlib import Path

import pandas as pd

def explore_data(df):
    """
    Explore the given DataFrame by displaying basic information and statistics.

    Parameters:
    df (pd.DataFrame): The DataFrame to explore.

    Returns:
    None
    """
    print("DataFrame Info:")
    df.info()
    print("\nDataFrame Description:")
    print(df.describe())
    print("\nMissing Values:")
    print(df.isnull().sum())

if __name__ == "__main__":
    # Load the dataset
    data_path = Path(__file__).resolve().parent / "data" / "raw" / "events.csv"
    df = pd.read_csv(data_path)

    # Explore the dataset
    explore_data(df)