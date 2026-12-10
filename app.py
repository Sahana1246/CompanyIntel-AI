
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
    background: #080f1e;
    color: #f1f5f9;
}

[data-testid="stHeader"] {
    background: #080f1e;
}

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg, #111c30, #080f1e
    );
    border-right: 1px solid #26354d;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

h1 {
    color: #f8fafc !important;
    font-weight: 800 !important;
    letter-spacing: -1px;
}

h2 {
    color: #38bdf8 !important;
    font-weight: 700 !important;
}

h3 {
    color: #e2e8f0 !important;
}

[data-testid="stMetric"] {
    background: linear-gradient(
        135deg, #17263d, #101b2d
    );
    border: 1px solid #334155;
    border-left: 4px solid #38bdf8;
    border-radius: 14px;
    padding: 18px;
    box-shadow: 0 5px 15px #00000030;
}

[data-testid="stMetricValue"] {
    color: #f8fafc;
    font-weight: 700;
    font-size: 30px;
}

[data-testid="stMetricLabel"] {
    color: #94a3b8;
}

.stButton > button,
.stDownloadButton > button,
.stLinkButton > a {
    border-radius: 9px;
    border: 1px solid #38bdf8;
    font-weight: 600;
}

.stButton > button[kind="primary"] {
    background: #0284c7;
    color: white;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 12px;
}

[data-testid="stSidebar"] label {
    font-size: 15px;
}

[data-testid="stDataFrame"] {
    border-radius: 12px;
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
    "Data and Automation",
    "Data Quality Center",
    "AI Assistant",
    "Financial Analytics",
    "Location Intelligence",
    "Database Explorer",
    "Employee Hierarchy"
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

from database import create_database, get_leadership

try:
    create_database()
    df = get_leadership()
except Exception:
    df = load_data()


def classify_role(role):
    role = str(role).lower()

    categories = {
        "Founders": ["founder", "co-founder"],
        "Finance": ["financial", "finance", "cfo"],
        "Technology": ["technology", "engineering", "cto"],
        "Human Resources": ["people", "human resources"],
        "Marketing": ["marketing", "cmo"],
        "Legal": ["legal", "counsel"],
        "Board of Directors": ["board member", "director"],
        "Operations": ["operating", "coo"],
        "Executive Management": [
            "executive officer", "ceo",
            "chair", "president"
        ]
    }

    for category, keywords in categories.items():
        if any(k in role for k in keywords):
            return category

    return "Other Leadership"
    for category, keywords in categories.items():
        if any(k in role for k in keywords):
            return category
    return "Other Leadership"

from verification import verify_leadership

df = verify_leadership(df)

df["Category"] = df["Designation"].apply(classify_role)
st.markdown("""
<div style="
    background: linear-gradient(120deg, #102d4c, #15213b);
    padding: 28px;
    border-radius: 16px;
    border: 1px solid #334155;
    margin-bottom: 20px;
">
    <p style="color:#38bdf8; letter-spacing:3px;">
        CORPORATE INTELLIGENCE PLATFORM
    </p>
    <h1 style="margin:0;">
        Microsoft Intelligence
    </h1>
    <p style="color:#94a3b8; margin-top:10px;">
        Research · Automation · Analytics · AI
    </p>
</div>
""", unsafe_allow_html=True)
st.caption("Corporate Research • Automation • Analytics")

a, b, c, d = st.columns(4)
a.metric("Founded", "1975")
b.metric("Headquarters", "Redmond")
c.metric("Leadership Records", len(df))
d.metric("Industry", "IT & Cloud")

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

    
    st.caption(f"Showing {len(filtered)} leadership records")

    cols = st.columns(2)

    for i, (_, person) in enumerate(filtered.iterrows()):

        with cols[i % 2]:

            with st.container(border=True):

                st.subheader(person["Name"])
                st.write(f'**{person["Designation"]}**')
                st.caption(person["Category"])

                st.write(
                    person.get("Summary", "Not available")
                )

                st.caption(
                    person.get("Collection Method", "")
                )

                if person.get("Verification") == "Official source matched":
                    st.success("Official source matched")
                else:
                    st.caption("Independent verification pending")

                st.link_button(
                    "View Source Profile",
                    person["Profile"]
                )
                linkedin_profiles = {
                    "Satya Nadella":
                        "https://www.linkedin.com/in/satyanadella",

                    "Bill Gates":
                        "https://www.linkedin.com/in/williamhgates",

                    "Brad Smith":
                        "https://www.linkedin.com/in/bradsmi",

                    "Penny Pritzker":
                        "https://www.linkedin.com/in/penny-pritzker",

                    "Teri List":
                        "https://www.linkedin.com/in/teri-list-16986510",

                    "Sandi Peterson":
                        "https://www.linkedin.com/in/sandra-peterson"
                }

                linkedin_url = linkedin_profiles.get(
                    person["Name"], ""
                )

                if linkedin_url:
                    st.link_button(
                        "View LinkedIn Profile",
                        linkedin_url
                    )
                else:
                    st.caption(
                        "LinkedIn profile not verified"
                    )

elif page == "Business Network":

    from company_data import get_company_network
    from network_graph import create_network

    st.header("Corporate Network Intelligence")
    st.caption("Documented Microsoft acquisitions")

    network = get_company_network()

    c1, c2, c3 = st.columns(3)

    c1.metric("Selected Acquisitions", len(network))
    c2.metric("Industries", network["Industry"].nunique())
    c3.metric("Gaming Companies",
              int((network["Industry"] == "Gaming").sum()))

    industries = st.multiselect(
        "Filter by industry",
        network["Industry"].unique()
    )

    if industries:
        network = network[
            network["Industry"].isin(industries)
        ]

    st.subheader("Corporate Relationship Graph")

    st.plotly_chart(
        create_network(network),
        use_container_width=True
    )

    st.subheader("Industry Distribution")
    st.bar_chart(network["Industry"].value_counts())

    st.subheader("Acquisition Dataset")
    st.dataframe(network, width="stretch")

    st.download_button(
        "Download Network Dataset",
        network.to_csv(index=False),
        "company_network.csv",
        "text/csv"
    )

    st.link_button(
        "Official Acquisition History",
        "https://www.microsoft.com/en-us/investor/acquisition-history"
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

elif page == "Data Quality Center":
    from data_quality import analyze_quality, column_quality

    st.header("Data Quality & Validation")
    st.caption("Dataset completeness and integrity monitoring")

    quality = analyze_quality(df)

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Total Records",
        quality["Total Records"]
    )

    c2.metric(
        "Unique People",
        quality["Unique People"]
    )

    c3.metric(
        "Completeness",
        f'{quality["Completeness (%)"]}%'
    )

    c4, c5 = st.columns(2)

    c4.metric(
        "Duplicate Records",
        quality["Duplicate Records"]
    )

    c5.metric(
        "Missing Values",
        quality["Missing Values"]
    )

    report = column_quality(df)

    st.subheader("Column Quality Report")
    st.dataframe(report, use_container_width=True)

    st.subheader("Data Completeness Analysis")

    st.bar_chart(
        report.set_index("Column")["Completeness (%)"]
    )

    st.download_button(
        "Download Quality Report",
        report.to_csv(index=False),
        "data_quality_report.csv",
        "text/csv"
    )


    st.info(
        "Data completeness does not guarantee factual accuracy."
    )

elif page == "AI Assistant":
    from ai_engine import ask_question, generate_summary

    st.header("AI Intelligence Assistant")
    st.caption("NLP-powered corporate intelligence")

    st.subheader("Automated Dataset Summary")
    st.info(generate_summary(df))

    st.subheader("Ask about Microsoft")

    question = st.text_input(
        "Enter your question",
        placeholder="Who is the CEO of Microsoft?"
    )

    if st.button("Find Answer", type="primary"):
        results = ask_question(question, df)

        if isinstance(results, list) and results:
            for result in results:
                with st.container(border=True):
                    st.write(result["Answer"])
                    st.caption(
                        f'Relevance: {result["Relevance"]}'
                    )
                    st.link_button(
                        "View Source",
                        result["Source"]
                    )
        else:
            st.warning("No matching information found.")

    st.divider()
    st.subheader("AI Technology")

    st.write("""
    - Natural Language Processing (NLP)
    - TF-IDF vectorization
    - Cosine similarity
    - Information retrieval
    - Automated dataset summaries
    """)

    st.caption(
        "Answers are retrieved from collected data, "
        "not generated by an external LLM."
    )

elif page == "Financial Analytics":
    from financials import get_financial_data

    st.header("Financial Intelligence")
    st.caption("Microsoft annual financial performance")

    financial = get_financial_data()
    latest = financial.iloc[-1]

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Annual Revenue",
        f'${latest["Revenue"]}B',
        f'{latest["Revenue Growth (%)"]}%'
    )

    c2.metric(
        "Net Income",
        f'${latest["Net Income"]}B'
    )

    c3.metric(
        "Operating Income",
        f'${latest["Operating Income"]}B'
    )

    c4.metric(
        "Profit Margin",
        f'{latest["Profit Margin (%)"]}%'
    )

    st.subheader("Financial Year Filter")

    years = st.slider(
        "Select year range",
        2023, 2026, (2023, 2026)
    )

    filtered = financial[
        financial["Year"].between(years[0], years[1])
    ]

    st.subheader("Revenue and Profit Trends")

    st.line_chart(
        filtered.set_index("Year")[
            ["Revenue", "Net Income", "Operating Income"]
        ]
    )

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Annual Revenue Growth (%)")

        st.bar_chart(
            filtered.set_index("Year")[
                "Revenue Growth (%)"
            ].dropna()
        )

    with col2:
        st.subheader("Profitability Analysis (%)")

        st.line_chart(
            filtered.set_index("Year")[
                ["Profit Margin (%)", "Operating Margin (%)"]
            ]
        )

    st.subheader("Key Financial Insights")

    growth = (
        financial.iloc[-1]["Revenue"] /
        financial.iloc[0]["Revenue"] - 1
    ) * 100

    st.info(
        f"Microsoft's annual revenue increased "
        f"by {growth:.2f}% between FY2023 and FY2026."
    )

    st.subheader("Financial Dataset")
    st.dataframe(filtered, use_container_width=True)

    st.download_button(
        "Download Financial Dataset",
        financial.to_csv(index=False),
        "financials.csv",
        "text/csv"
    )

    st.subheader("Official Data Sources")

    st.link_button(
        "Microsoft 2025 Annual Report",
        "https://www.microsoft.com/investor/reports/ar25/"
    )

    st.link_button(
        "Microsoft 2026 Annual Report",
        "https://www.microsoft.com/investor/reports/ar26/"
    )
elif page == "Business Network":
    st.caption(
        "All financial figures are rounded USD billions. "
        "Fiscal years end on June 30."
    )


elif page == "Location Intelligence":

    from company_data import get_locations

    st.header("Global Location Intelligence")
    st.caption("Selected Microsoft operating locations")

    locations = get_locations()

    a, b, c = st.columns(3)

    a.metric("Listed Cities", len(locations))
    b.metric("Countries", locations["Country"].nunique())
    c.metric("Regions", locations["Region"].nunique())

    region = st.selectbox(
        "Filter by region",
        ["All"] + locations["Region"].unique().tolist()
    )

    if region != "All":
        locations = locations[
            locations["Region"] == region
        ]

    st.subheader("Geographical Presence")

    
    import plotly.express as px

    fig = px.scatter_geo(
        locations,
        lat="lat",
        lon="lon",
        hover_name="City",
        hover_data=["Country", "Type"],
        color="Region",
        projection="natural earth"
    )

    fig.update_traces(marker=dict(size=12))

    fig.update_layout(
        template="plotly_dark",
        height=500,
        paper_bgcolor="#0b1120",
        geo=dict(
            bgcolor="#0b1120",
            showland=True,
            landcolor="#334155",
            showocean=True,
            oceancolor="#0f172a"
        ),
        margin=dict(l=0, r=0, t=0, b=0)
    )

    st.plotly_chart(fig, width="stretch")


    st.subheader("Location Distribution")

    st.bar_chart(
        locations["Country"].value_counts()
    )

    st.subheader("Location Dataset")

    st.dataframe(locations, use_container_width=True)

    st.download_button(
        "Download Location Dataset",
        locations.to_csv(index=False),
        "locations.csv",
        "text/csv"
    )

    st.link_button(
        "Microsoft Official Locations",
        "https://www.microsoft.com/en-us/about/office-locations"
    )

    st.caption(
        "Selected locations only. Coordinates represent "
        "approximate city centers, not exact office addresses."
    )

elif page == "Database Explorer":

    import sqlite3
    from database import create_database, database_stats, DB_NAME

    st.header("Database Intelligence")
    st.caption("SQLite relational data storage")

    create_database()

    stats = database_stats()

    a, b = st.columns(2)

    a.metric("Database Tables", len(stats))
    b.metric("Total Stored Rows", int(stats["Records"].sum()))

    st.subheader("Database Overview")

    st.dataframe(stats, width="stretch")

    st.bar_chart(
        stats.set_index("Table")["Records"]
    )

    st.subheader("Explore SQL Tables")

    table = st.selectbox(
        "Select a database table",
        stats["Table"].tolist()
    )

    with sqlite3.connect(DB_NAME) as conn:

        result = pd.read_sql_query(
            f'SELECT * FROM "{table}"',
            conn
        )

    st.code(
        f'SELECT * FROM "{table}";',
        language="sql"
    )

    st.dataframe(result, width="stretch")

    st.download_button(
        "Export Selected Table",
        result.to_csv(index=False),
        f"{table}.csv",
        "text/csv"
    )

    st.download_button(
        "Download SQLite Database",
        DB_NAME.read_bytes(),
        "companyintel.db",
        "application/octet-stream"
    )
elif page == "Employee Hierarchy":

    st.header("Microsoft Employee Hierarchy")

    st.caption(
        "Publicly available professional profiles "
        "organized by role category."
    )

    employees = [
        ("Chairman", "Satya Nadella",
         "Chairman",
         "https://www.linkedin.com/in/satyanadella"),

        ("CEO", "Satya Nadella",
         "Chief Executive Officer",
         "https://www.linkedin.com/in/satyanadella"),

                ("Directors", "Penny Pritzker",
         "Board Director",
         "https://www.linkedin.com/in/penny-pritzker"),

        ("Directors", "Teri List",
         "Board Director",
         "https://www.linkedin.com/in/teri-list-16986510"),

        ("Directors", "Sandi Peterson",
         "Lead Independent Director",
         "https://www.linkedin.com/in/sandra-peterson"),

        ("Directors", "Carmine Di Sibio",
         "Board Director",
         "https://www.linkedin.com/in/carminedisibio"),

        ("Stakeholders", "Vanguard",
         "Institutional Shareholder",
         "https://www.linkedin.com/company/vanguard"),

        ("Stakeholders", "BlackRock",
         "Institutional Shareholder",
         "https://www.linkedin.com/company/blackrock"),
         
        ("Project Manager", "Shubhangi Pandey",
         "Project Manager",
         "https://in.linkedin.com/in/shubhangi-pandey-649a5112b"),

        ("Project Manager", "Priyanka Paul",
         "Project Manager",
         "https://in.linkedin.com/in/priyanka-paul-4ba9aaaa"),

        ("Manager", "Vinay Kumar",
         "Principal Software Engineering Manager",
         "https://www.linkedin.com/in/vinay-kumar-7093ab5"),

        ("Manager", "Mahendra Patel",
         "Principal Software Engineering Manager",
         "https://www.linkedin.com/in/mahendra-patel"),

        ("Manager", "Sasikumar V I",
         "Engineering Manager",
         "https://www.linkedin.com/in/sasikumarvi"),

        ("TL", "Harshal Nayak",
         "Technical Lead",
         "https://in.linkedin.com/in/harshalnayak"),

        ("TL", "Vlad Zarytovskii",
         "Principal Software Engineering Lead",
         "https://cz.linkedin.com/in/vzaritovsky"),

        ("TL", "Mary Kate Comer",
         "Principal Software Engineering Lead",
         "https://uk.linkedin.com/in/mary-kate-comer"),

        ("Senior employees", "Mathangi Srinivasan",
         "Senior Software Engineer",
         "https://in.linkedin.com/in/mathangi-srinivasan"),

        ("Senior employees", "Steph Burg",
         "Senior Software Engineer",
         "https://www.linkedin.com/in/stephburg"),

        ("Junior employees", "Piyush G.",
         "Software Engineer",
         "https://in.linkedin.com/in/piyush644"),

        ("Junior employees", "Dheeraj Kumar",
         "Software Engineer",
         "https://in.linkedin.com/in/dheeraj-kumar-598b39202")
    ]

    hierarchy_df = pd.DataFrame(
        employees,
        columns=[
            "Level",
            "Employee Name",
            "Designation",
            "LinkedIn"
        ]
    )

    levels = [
        "Chairman",
        "CEO",
        "Directors",
        "Stakeholders",
        "Project Manager",
        "Manager",
        "TL",
        "Senior employees",
        "Junior employees"
    ]

    col1, col2, col3 = st.columns(3)

    col1.metric("Hierarchy Levels", len(levels))

    col2.metric(
        "Unique Entries",
        hierarchy_df["Employee Name"].nunique()
    )

    col3.metric(
        "LinkedIn Links",
        hierarchy_df["LinkedIn"].ne("").sum()
    )

    st.warning(
        "This is a role-based classification, "
        "not Microsoft's official reporting hierarchy. "
        "Stakeholders include institutional shareholders. "
        "Employee roles and LinkedIn profiles require "
        "current verification. Junior classifications "
        "are provisional."
    )

    search = st.text_input(
        "Search by name or designation"
    )

    for index, level in enumerate(levels):

        level_df = hierarchy_df[
            hierarchy_df["Level"] == level
        ]

        if search:

            level_df = level_df[
                level_df["Employee Name"].str.contains(
                    search,
                    case=False,
                    regex=False
                )
                |
                level_df["Designation"].str.contains(
                    search,
                    case=False,
                    regex=False
                )
            ]

        with st.expander(
            f"{index + 1}. {level} ({len(level_df)})",
            expanded=True
        ):

            st.dataframe(
                level_df[
                    [
                        "Employee Name",
                        "Designation",
                        "LinkedIn"
                    ]
                ],
                column_config={
                    "LinkedIn": st.column_config.LinkColumn(
                        "LinkedIn Profile",
                        display_text="View Profile"
                    )
                },
                hide_index=True,
                use_container_width=True
            )

        if index < len(levels) - 1:
            st.markdown("⬇️")

    st.download_button(
        label="Download Employee Hierarchy",
        data=hierarchy_df.to_csv(index=False),
        file_name="microsoft_employee_hierarchy.csv",
        mime="text/csv"
    )    
st.sidebar.divider()
st.sidebar.caption("Developed by Sahana")
st.sidebar.caption("Stage-X Space Technical Assessment")
