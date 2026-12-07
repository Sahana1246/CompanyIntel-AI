
import pandas as pd

def analyze_quality(df):
    total = len(df)

    duplicates = int(
        df.duplicated(
            subset=["Name", "Designation"]
        ).sum()
    )

    missing = int(df.isna().sum().sum())
    cells = df.shape[0] * df.shape[1]

    completeness = (
        round((1 - missing / cells) * 100, 2)
        if cells else 0
    )

    return {
        "Total Records": total,
        "Unique People": df["Name"].nunique(),
        "Duplicate Records": duplicates,
        "Missing Values": missing,
        "Completeness (%)": completeness
    }

def column_quality(df):
    return pd.DataFrame({
        "Column": df.columns,
        "Available": df.notna().sum().values,
        "Missing": df.isna().sum().values,
        "Completeness (%)": (
            df.notna().mean() * 100
        ).round(2).values
    })

if __name__ == "__main__":
    df = pd.read_csv("leadership.csv")

    print("DATA QUALITY REPORT")
    print(analyze_quality(df))

    report = column_quality(df)
    print(report)

    report.to_csv(
        "data_quality_report.csv",
        index=False
    )