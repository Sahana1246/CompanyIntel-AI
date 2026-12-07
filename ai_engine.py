
import pandas as pd
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def prepare_documents(df):
    return [
        f"{row['Name']} | {row['Designation']} | "
        f"{row.get('Summary', '')}"
        for _, row in df.iterrows()
    ]


def ask_question(question, df):
    question = question.lower().strip()

    if df.empty or not question:
        return []

    role_mapping = {
        "ceo": "Chief Executive Officer",
        "chief executive officer": "Chief Executive Officer",
        "founder": "Founder",
        "founded": "Founder",
        "board member": "Board Member",
        "chairperson": "Chairperson",
        "cfo": "Chief Financial Officer",
        "cto": "Chief Technology Officer",
        "coo": "Chief Operating Officer"
    }

    for keyword, role in role_mapping.items():
        if re.search(r"\b" + keyword + r"s?\b", question):
            matched = df[
                df["Designation"].str.lower() == role.lower()
            ].drop_duplicates(subset=["Name"])

            return [
                {
                    "Answer": (
                        f"{row['Name']} — "
                        f"{row['Designation']} of Microsoft."
                    ),
                    "Relevance": 1.0,
                    "Source": row["Profile"]
                }
                for _, row in matched.iterrows()
            ]

    documents = prepare_documents(df)

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    matrix = vectorizer.fit_transform(documents)
    query = vectorizer.transform([question])
    scores = cosine_similarity(query, matrix)[0]

    results = []
    seen = set()

    for index in scores.argsort()[::-1]:
        person = df.iloc[index]
        name = person["Name"]

        if scores[index] < 0.15 or name in seen:
            continue

        seen.add(name)

        results.append({
            "Answer": documents[index],
            "Relevance": round(float(scores[index]), 3),
            "Source": person["Profile"]
        })

        if len(results) == 3:
            break

    return results


def generate_summary(df):
    roles = df["Designation"].value_counts()

    details = ", ".join(
        f"{count} {role} record(s)"
        for role, count in roles.items()
    )

    return (
        f"Microsoft's collected dataset contains "
        f"{len(df)} leadership records and "
        f"{df['Name'].nunique()} unique individuals. "
        f"Role distribution: {details}."
    )
