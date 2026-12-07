
import pandas as pd

ACQUISITION_SOURCE = (
    "https://www.microsoft.com/en-us/investor/acquisition-history"
)

LOCATION_SOURCE = (
    "https://www.microsoft.com/en-us/hub/locations"
)

INDIA_SOURCE = "https://www.microsoft.com/en-in/msidc"


def get_company_network():
    data = [
        ["LinkedIn", "Acquisition", 2016,
         "Professional Networking"],
        ["GitHub", "Acquisition", 2018,
         "Software Development"],
        ["Mojang", "Acquisition", 2014,
         "Gaming"],
        ["Activision Blizzard", "Acquisition", 2023,
         "Gaming"],
        ["Nuance Communications", "Acquisition", 2022,
         "Artificial Intelligence"],
        ["ZeniMax Media", "Acquisition", 2021,
         "Gaming"]
    ]

    df = pd.DataFrame(data, columns=[
        "Organization", "Relationship",
        "Completion Year", "Industry"
    ])

    df["Source"] = ACQUISITION_SOURCE

    df.to_csv("company_network.csv", index=False)

    return df


def get_locations():
    data = [
        ["Redmond", "United States", "North America",
         47.6740, -122.1215, "Headquarters"],
        ["Bengaluru", "India", "Asia",
         12.9716, 77.5946, "Development Center"],
        ["Hyderabad", "India", "Asia",
         17.3850, 78.4867, "Development Center"],
        ["Noida", "India", "Asia",
         28.5355, 77.3910, "Development Center"],
        ["London", "United Kingdom", "Europe",
         51.5072, -0.1276, "Office"],
        ["Singapore", "Singapore", "Asia",
         1.3521, 103.8198, "Office"],
        ["Tokyo", "Japan", "Asia",
         35.6762, 139.6503, "Office"]
    ]

    df = pd.DataFrame(data, columns=[
        "City", "Country", "Region",
        "lat", "lon", "Type"
    ])

    df["Source"] = LOCATION_SOURCE

    df.loc[df["Country"] == "India", "Source"] = (
        INDIA_SOURCE
    )

    df.loc[df["City"] == "Redmond", "Source"] = (
        "https://www.microsoft.com/en-us/about/office-locations"
    )

    df.to_csv("locations.csv", index=False)

    return df


if __name__ == "__main__":
    print(get_company_network())
    print(get_locations())
