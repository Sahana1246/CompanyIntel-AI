
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def get_financial_data():
    data = {
        "Year": [2023, 2024, 2025, 2026],
        "Revenue": [211.9, 245.1, 281.7, 331.8],
        "Operating Income": [88.5, 109.4, 128.5, 155.2],
        "Net Income": [72.4, 88.1, 101.8, 133.7],
        "Source": [
            "https://www.microsoft.com/investor/reports/ar25/",
            "https://www.microsoft.com/investor/reports/ar25/",
            "https://www.microsoft.com/investor/reports/ar26/",
            "https://www.microsoft.com/investor/reports/ar26/"
        ]
    }

    df = pd.DataFrame(data)

    df["Revenue Growth (%)"] = (
        df["Revenue"].pct_change() * 100
    ).round(2)

    df["Profit Margin (%)"] = (
        df["Net Income"] / df["Revenue"] * 100
    ).round(2)

    df["Operating Margin (%)"] = (
        df["Operating Income"] / df["Revenue"] * 100
    ).round(2)

    df.to_csv(BASE_DIR / "financials.csv", index=False)

    return df


if __name__ == "__main__":
    print(get_financial_data())
