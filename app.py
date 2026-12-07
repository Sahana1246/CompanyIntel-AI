
import streamlit as st
import pandas as pd
from scraper import scrape_leadership
from pathlib import Path

st.set_page_config(
    page_title="CompanyIntel AI",
    page_icon="📊",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #0b1120;
    color: #f1f5f9;
}
[data-testid="stSidebar"] {
    background-color: #111827;
}
[data-testid="stMetric"] {
    background: #1e293b;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #334155;
}
</style>
""", unsafe_allow_html=True)

SOURCE = "https://news.microsoft.com/source/leadership/"

st.sidebar.title("📊 CompanyIntel AI")
st.sidebar.caption("Corporate Intelligence Platform")

page = st.sidebar.radio("Navigation", [
    "Company Overview",
    "Leadership Intelligence",
    "Business Network",
    "Analytics",
    "Data and Automation"
])

@st.cache_data(ttl=3600)
def load_data():
    if Path("leadership.csv").exists():
        return pd.read_csv("leadership.csv")
    try:
        return scrape_leadership()
    except Exception:
        return pd.DataFrame(columns=[
            "Name", "Designation", "Profile", "Source"
        ])

df = load_data()

def classify_role(role):
    role = str(role).lower()
    categories = {
        "Executive Management": ["executive officer", "chair"],
        "Finance": ["financial"],
        "Technology": ["technology", "engineering"],
        "Human Resources": ["people", "human resources"],
        "Marketing": ["marketing"],
        "Legal": ["legal"]
    }
    for category, keywords in categories.items():
        if any(k in role for k in keywords):
            return category
    return "Other Leadership"

df["Category"] = df["Designation"].apply(classify_role)

st.title("Microsoft | Company Intelligence")
st.caption("Corporate Research • Automation • Analytics")

a, b, c, d = st.columns(4)
a.metric("Founded", "1975")
b.metric("Headquarters", "Redmond")
c.metric("Collected Leaders", len(df))
d.metric("Industry", "Technology")

if page == "Company Overview":
    st.header("Company Profile")
    st.write("""
    Microsoft is a global technology company offering
    software, cloud computing, artificial intelligence,
    business applications and gaming products.
    """)

    st.subheader("Company Details")
    st.table(pd.DataFrame({
        "Field": [
            "Company", "Founders", "Headquarters",
            "Industry", "Website"
        ],
        "Value": [
            "Microsoft Corporation",
            "Bill Gates and Paul Allen",
            "Redmond, Washington, USA",
            "Information Technology",
            "https://www.microsoft.com"
        ]
    }))

    st.subheader("Products and Services")

    products = {
        "Azure": "Cloud Computing",
        "Windows": "Operating Systems",
        "Microsoft 365": "Productivity",
        "Copilot": "Artificial Intelligence",
        "Xbox": "Gaming",
        "Dynamics 365": "Business Applications"
    }

    cols = st.columns(3)
    for i, (name, category) in enumerate(products.items()):
        with cols[i % 3]:
            st.metric(name, category)

    st.link_button("Official Company Website",
                   "https://www.microsoft.com")

elif page == "Leadership Intelligence":
    st.header("Executive Intelligence")

    query = st.text_input("Search executives")
    categories = st.multiselect(
        "Filter by department",
        df["Category"].unique().tolist()
    )

    filtered = df[
        df["Name"].str.contains(query, case=False, na=False)
    ]

    if categories:
        filtered = filtered[
            filtered["Category"].isin(categories)
        ]

    if filtered.empty:
        st.warning("No matching records. Try refreshing the data.")

    for _, person in filtered.iterrows():
        with st.container(border=True):
            st.subheader(person["Name"])
            st.write(person["Designation"])
            st.caption(person["Category"])
            st.write(person.get("Summary", "Not available"))
            st.link_button("View Official Profile", person["Profile"])

elif page == "Business Network":
    st.header("Company Network")

    network = pd.DataFrame({
        "Organization": [
            "LinkedIn", "GitHub",
            "Mojang Studios", "Activision Blizzard"
        ],
        "Relationship": [
            "Acquired company", "Acquired company",
            "Acquired company", "Acquired company"
        ],
        "Business": [
            "Professional Networking",
            "Software Development",
            "Gaming", "Gaming"
        ]
    })

    st.dataframe(network, use_container_width=True)
    st.bar_chart(network["Business"].value_counts())
    st.link_button(
        "Microsoft Investor Relations",
        "https://www.microsoft.com/en-us/investor"
    )

elif page == "Analytics":
    st.header("Leadership Analytics")

    if df.empty:
        st.warning("Collect leadership data first.")
    else:
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Department Distribution")
            st.bar_chart(df["Category"].value_counts())

        with col2:
            st.subheader("Data Completeness")
            st.bar_chart(df.notna().sum())

        st.subheader("Executive Dataset")
        st.dataframe(df, use_container_width=True)

elif page == "Data and Automation":
    st.header("Automated Data Pipeline")

    st.code(
        "Website → Scraping → Cleaning → "
        "Classification → CSV/JSON → Dashboard"
    )

    if st.button("Refresh Live Data", type="primary"):
        try:
            with st.spinner("Collecting public information..."):
                refreshed = scrape_leadership()
                st.cache_data.clear()
                st.success(f"Collected {len(refreshed)} records.")
                st.rerun()
        except Exception as error:
            st.error(str(error))

    st.subheader("Structured Dataset")
    st.dataframe(df, use_container_width=True)

    st.download_button(
        "Download CSV",
        df.to_csv(index=False),
        "leadership.csv",
        "text/csv"
    )

    st.download_button(
        "Download JSON",
        df.to_json(orient="records", indent=4),
        "leadership.json",
        "application/json"
    )

    st.subheader("Data Processing")
    st.write("""
    - Automated public website extraction.
    - Duplicate record removal.
    - Rule-based executive classification.
    - Missing information identification.
    - AI-assisted code development using ChatGPT.
    """)

    st.link_button("Original Data Source", SOURCE)

st.sidebar.divider()
st.sidebar.caption("Developed by Sahana")
st.sidebar.caption("Stage-X Space Technical Assessment")