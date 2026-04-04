from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt


def load_csv(file_path: Path):
    if not file_path.exists():
        print("Error: file does not exist.")
        return None
    if not file_path.is_file():
        print("Error: path is not a file.")
        return None
    if file_path.suffix.lower() != ".csv":
        print("Error: file is not a CSV.")
        return None

    try:
        df = pd.read_csv(file_path)
        return df
    except Exception as e:
        print(f"Error reading CSV: {e}")
        return None


def show_basic_info(df: pd.DataFrame):
    print("\n=== Dataset Info ===")
    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")
    print("\nColumns:")
    for col in df.columns:
        print(f"- {col} ({df[col].dtype})")

    print("\nFirst 5 rows:")
    print(df.head())


def numeric_stats(df: pd.DataFrame, column_name: str):
    if column_name not in df.columns:
        print("Error: column does not exist.")
        return

    if not pd.api.types.is_numeric_dtype(df[column_name]):
        print("Error: column is not numeric.")
        return

    series = df[column_name].dropna()

    print(f"\n=== Statistics for {column_name} ===")
    print(f"Count   : {series.count()}")
    print(f"Mean    : {series.mean():.2f}")
    print(f"Median  : {series.median():.2f}")
    print(f"Max     : {series.max():.2f}")
    print(f"Min     : {series.min():.2f}")
    print(f"Std Dev : {series.std():.2f}")


def category_count(df: pd.DataFrame, column_name: str):
    if column_name not in df.columns:
        print("Error: column does not exist.")
        return

    counts = df[column_name].value_counts(dropna=False)

    print(f"\n=== Value Counts for {column_name} ===")
    print(counts)


def plot_category_count(df: pd.DataFrame, column_name: str):
    if column_name not in df.columns:
        print("Error: column does not exist.")
        return

    counts = df[column_name].value_counts(dropna=False)

    counts.plot(kind="bar")
    plt.title(f"Value Counts for {column_name}")
    plt.xlabel(column_name)
    plt.ylabel("Count")
    plt.tight_layout()

    save_choice = input("Save chart as PNG? (y/n): ").strip().lower()
    if save_choice == "y":
        output_name = f"{column_name}_chart.png"
        plt.savefig(output_name)
        print(f"Chart saved as {output_name}")

    plt.show()


def missing_value_report(df: pd.DataFrame):
    print("\n=== Missing Value Report ===")
    missing = df.isnull().sum()
    for column, count in missing.items():
        print(f"{column}: {count}")


def save_summary_report(df: pd.DataFrame):
    output_file = Path("summary_report.txt")

    with open(output_file, "w", encoding="utf-8") as file:
        file.write("=== Dataset Summary Report ===\n")
        file.write(f"Rows: {df.shape[0]}\n")
        file.write(f"Columns: {df.shape[1]}\n\n")

        file.write("Columns and Data Types:\n")
        for col in df.columns:
            file.write(f"- {col} ({df[col].dtype})\n")

        file.write("\nMissing Values:\n")
        missing = df.isnull().sum()
        for col, count in missing.items():
            file.write(f"- {col}: {count}\n")

    print(f"Summary report saved to {output_file}")


def main():
    file_input = input("Input CSV file path: ").strip()
    file_path = Path(file_input)

    df = load_csv(file_path)
    if df is None:
        return

    while True:
        print("\n=== CSV Data Analysis Tool ===")
        print("1. Show dataset info")
        print("2. Numeric column statistics")
        print("3. Category value counts")
        print("4. Plot category chart")
        print("5. Missing value report")
        print("6. Save summary report")
        print("7. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            show_basic_info(df)

        elif choice == "2":
            column_name = input("Enter a numeric column name: ").strip()
            numeric_stats(df, column_name)

        elif choice == "3":
            column_name = input("Enter a category column name: ").strip()
            category_count(df, column_name)

        elif choice == "4":
            column_name = input("Enter a category column name: ").strip()
            plot_category_count(df, column_name)

        elif choice == "5":
            missing_value_report(df)

        elif choice == "6":
            save_summary_report(df)

        elif choice == "7":
            print("Goodbye.")
            break

        else:
            print("Invalid choice. Please enter 1-7.")


if __name__ == "__main__":
    main()