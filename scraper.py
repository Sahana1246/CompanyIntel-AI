
import requests
import pandas as pd
from datetime import datetime

API = "https://www.wikidata.org/w/api.php"
SOURCE = "https://www.wikidata.org/wiki/Q2283"

HEADERS = {
    "User-Agent": "CompanyIntel/1.0 (Educational research project)"
}

def fetch_entities(ids):
    response = requests.get(
        API,
        params={
            "action": "wbgetentities",
            "ids": "|".join(ids),
            "languages": "en",
            "format": "json"
        },
        headers=HEADERS,
        timeout=30
    )
    response.raise_for_status()
    return response.json()["entities"]

def scrape_leadership():
    company = fetch_entities(["Q2283"])["Q2283"]
    claims = company["claims"]

    properties = {
        "P112": "Founder",
        "P169": "Chief Executive Officer",
        "P488": "Chairperson",
        "P3320": "Board Member",
        "P1789": "Chief Operating Officer",
        "P2828": "Corporate Officer"
    }

    records = []

    for prop, role in properties.items():
        for claim in claims.get(prop, []):
            if claim.get("rank") == "deprecated":
                continue

            if "P582" in claim.get("qualifiers", {}):
                continue

            value = claim["mainsnak"].get(
                "datavalue", {}
            ).get("value", {})

            if isinstance(value, dict) and "id" in value:
                records.append({
                    "ID": value["id"],
                    "Designation": role
                })

    if not records:
        raise ValueError("No leadership records available.")

    ids = list(set(r["ID"] for r in records))
    people = {}

    for i in range(0, len(ids), 40):
        people.update(fetch_entities(ids[i:i+40]))

    for record in records:
        person = people.get(record["ID"], {})

        record["Name"] = person.get(
            "labels", {}
        ).get("en", {}).get("value", record["ID"])

        record["Profile"] = (
            "https://www.wikidata.org/wiki/" + record["ID"]
        )

        record["Summary"] = person.get(
            "descriptions", {}
        ).get("en", {}).get("value", "Not available")

        record["Source"] = SOURCE
        record["Collected"] = datetime.now().isoformat()

    df = pd.DataFrame(records)

    df = df.drop_duplicates(
        subset=["Name", "Designation"]
    )

    df.to_csv("leadership.csv", index=False)

    df.to_json(
        "leadership.json",
        orient="records",
        indent=4
    )

    print(df[["Name", "Designation"]])
    print(f"Successfully collected {len(df)} records")

    return df

if __name__ == "__main__":
    scrape_leadership()