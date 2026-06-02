import numpy as np
import pandas as pd


def replace_null_values(df):

    return df.replace({np.nan: None})


def normalize_date_column(df, column_name, date_format):

    df[column_name] = pd.to_datetime(df[column_name], errors="coerce")

    df[column_name] = df[column_name].dt.strftime(date_format)

    return df


def print_dataset_info(df, dataset_name):

    print("\n" + "=" * 60)
    print(dataset_name)
    print("=" * 60)

    print(f"Rows: {len(df):,}")

    print(f"Columns: {len(df.columns)}")

    print("\nColumns:")

    for column in df.columns:
        print(f"- {column}")

    print("\nSample Data:")

    print(df.head())
