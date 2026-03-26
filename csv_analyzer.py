from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

def load_csv(file_path):
    if not file_path.exists():
        print("file not exist")
        return None
    if not file_path.is_file():
        print("is not a file")
        return None
    if file_path.suffix.lower() != ".csv":
        print("file is not a csv")
        return None
    df = pd.read_csv(file_path)
    return df

def numeric_state(df, column_name):
    if column_name not in df.columns:
        print("not exist")
        return
    if not pd.api.types.is_numeric_dtype(df[column_name]):
        print("not numeric column")
        return
    print(f"{column_name}")
    print(f"average: {df[column_name].mean()}")
    print(f"max: {df[column_name].max()}")
    print(f"min: {df[column_name].min()}")

def category_count(df, column_name):
    if column_name not in df.columns:
        print("not exist")
        return
    count = df[column_name].value_counts()
    print(f"value count for {column_name}")
    print(count)

    count.plot(kind = "bar")
    plt.title(f"Value Counts for {column_name}")
    plt.xlabel(column_name)
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show()
    
    
    
def main():
    file_input = input("input csv file path: ").strip()
    file_path = Path(file_input)

    df = load_csv(file_path)
    if df is None:
        return
    print("First 5 row")
    print (df.head())
    print("column")
    print (df.columns)

    input_column = input("enter a column name: ").strip()
    numeric_state(df, input_column)

    input2_column = input("enter a column name: ").strip()
    category_count(df, input2_column)

if __name__ == "__main__":
    main()
