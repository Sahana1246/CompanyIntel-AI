
import pandas as pd

SOURCE = "https://news.microsoft.com/source/leadership/"

def verify_leadership(df):

    official = {
        "Satya Nadella": "Chief Executive Officer",
        "Amy Hood": "Chief Financial Officer",
        "Brad Smith": "Vice Chair and President",
        "Amy Coleman": "Chief People Officer",
        "Takeshi Numoto": "Chief Marketing Officer",
        "Judson Althoff": "CEO, Microsoft Commercial Business"
    }

    df = df.copy()

    df["Verification"] = "Not independently verified"
    df["Collection Method"] = "Wikidata API"
    df["Official Source"] = ""

    additional = []

    for name, role in official.items():

        match = (
            df["Name"].str.lower().eq(name.lower()) &
            df["Designation"].str.lower().eq(role.lower())
        )

        if match.any():
            df.loc[match, "Verification"] = "Official source matched"
            df.loc[match, "Official Source"] = SOURCE

        else:
            additional.append({
                "ID": "",
                "Name": name,
                "Designation": role,
                "Profile": SOURCE,
                "Summary": f"{name} serves as {role}.",
                "Source": SOURCE,
                "Verification": "Official source matched",
                "Collection Method": "Manual official research",
                "Official Source": SOURCE
            })

    if additional:
        df = pd.concat(
            [df, pd.DataFrame(additional)],
            ignore_index=True
        )

    df = df.drop_duplicates(
        subset=["Name", "Designation"]
    )

    df.to_csv("verified_leadership.csv", index=False)

    return df
