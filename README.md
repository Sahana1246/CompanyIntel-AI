
# CompanyIntel AI 2.0

## Microsoft Corporate Intelligence Platform

Developed for the Stage-X Space Data Analyst Practical Technical Assessment.

## Project Overview

CompanyIntel AI is an interactive corporate intelligence platform that combines automated data collection, data processing, natural language processing, financial analytics, geographical visualization, corporate relationship analysis and structured database management.

The project demonstrates an end-to-end data analytics workflow, from collecting publicly available company information to presenting insights through an interactive website.

## Live Website

https://companyintel-ai.streamlit.app/

## GitHub Repository

https://github.com/Sahana1246/CompanyIntel-AI

## Project Objectives

- Automate publicly available company data collection.
- Clean, categorize and organize collected information.
- Implement NLP-based intelligent information retrieval.
- Store structured datasets in a SQLite database.
- Develop interactive analytical visualizations.
- Build and deploy a professional corporate intelligence website.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive website development |
| Pandas | Data cleaning and transformation |
| Requests | API data extraction |
| BeautifulSoup | Initial web scraping implementation |
| SQLite | Structured database storage |
| Scikit-learn | NLP and information retrieval |
| Plotly | Interactive visualizations |
| NetworkX | Corporate relationship graphs |
| Wikidata API | Automated data collection |
| GitHub | Version control |
| Streamlit Cloud | Website deployment |
| ChatGPT | AI-assisted development |

## Dashboard Features

### 1. Company Overview

- Company background
- Founders and headquarters
- Industry classification
- Products and services
- Corporate information
- Key performance indicators

### 2. Leadership Intelligence

- Executive and founder profiles
- Leadership search
- Department-based filtering
- Executive descriptions
- Public source links
- Verification status
- Collection method identification

### 3. Business Network

- Six selected Microsoft acquisitions
- Acquisition completion years
- Industry classification
- Interactive corporate relationship graph
- Industry distribution analysis
- Downloadable acquisition dataset

### 4. Analytics

- Leadership distribution
- Department classification
- Data availability analysis
- Interactive charts
- Structured leadership dataset

### 5. Data and Automation

- Automated Wikidata API extraction
- Live data refresh
- Duplicate removal
- Structured data processing
- CSV and JSON downloads

### 6. Data Quality Center

- Total record count
- Unique person count
- Duplicate detection
- Missing-value analysis
- Data completeness percentage
- Column-level quality reports
- Downloadable quality report

### 7. AI Intelligence Assistant

- Natural Language Processing
- TF-IDF vectorization
- Cosine similarity
- Role-based information retrieval
- Duplicate answer prevention
- Relevance-based filtering
- Automated template-based dataset summaries
- Source-linked responses

Example questions:

- Who is the CEO of Microsoft?
- Who founded Microsoft?
- Who is the CFO of Microsoft?
- Who are the board members?

### 8. Financial Analytics

- Financial performance from FY2023 to FY2026
- Annual revenue analysis
- Net income analysis
- Operating income analysis
- Revenue growth calculation
- Profit margin calculation
- Operating margin calculation
- Interactive financial year filtering
- Downloadable financial dataset

### 9. Location Intelligence

- Seven selected operating cities
- Five countries
- Three geographical regions
- Interactive world map
- Region-based filtering
- Location distribution analysis
- Downloadable geographical dataset

### 10. Database Explorer

- SQLite database integration
- Database table exploration
- SQL-based data retrieval
- Table-level record counts
- Database visualization
- CSV table exports
- SQLite database download

## Project Architecture

    Public Data Sources
            |
            v
    Automated API Extraction
            |
            v
    Python Data Processing
            |
            v
    Cleaning and Deduplication
            |
            v
    Official Source Enrichment
            |
            v
    CSV / JSON / SQLite Database
            |
            v
    NLP and Analytical Processing
            |
            v
    Interactive Streamlit Dashboard
            |
            v
    GitHub and Streamlit Cloud

## Project Folder Structure

    CompanyIntel/
    |
    |-- app.py
    |-- scraper.py
    |-- ai_engine.py
    |-- database.py
    |-- financials.py
    |-- company_data.py
    |-- network_graph.py
    |-- data_quality.py
    |-- verification.py
    |
    |-- leadership.csv
    |-- leadership.json
    |-- verified_leadership.csv
    |-- financials.csv
    |-- company_network.csv
    |-- locations.csv
    |-- data_quality_report.csv
    |-- companyintel.db
    |
    |-- requirements.txt
    |-- README.md
    |-- .gitignore

## Automated Data Collection

The automated data collection pipeline uses the Wikidata API to retrieve publicly available Microsoft leadership information.

The extraction process includes:

1. Sending HTTP requests to the Wikidata API.
2. Retrieving Microsoft company entity information.
3. Extracting founder, executive and board member records.
4. Retrieving names and public descriptions.
5. Removing duplicate name and designation combinations.
6. Generating structured CSV and JSON datasets.
7. Loading the datasets into SQLite.
8. Presenting collected information through the dashboard.

The initial automated extraction collected 14 leadership records.

Additional executive information was manually researched using Microsoft's official leadership sources.

## AI and NLP Methodology

The project implements a hybrid information retrieval system using Natural Language Processing and rule-based role matching.

### TF-IDF Vectorization

Term Frequency-Inverse Document Frequency converts textual leadership information into numerical vectors based on the importance of words.

### Cosine Similarity

Cosine similarity measures the similarity between a user question and the collected leadership documents.

### Role-Based Matching

Role-based matching improves retrieval accuracy for specific executive positions such as CEO, CFO and founder.

### Result Filtering

Duplicate individuals and low-relevance results are filtered to improve the usefulness of responses.

The AI assistant retrieves information from the collected dataset instead of relying on an external generative AI model.

## Database Design

The SQLite database contains five structured tables.

| Table Name | Records |
|---|---:|
| leadership | 14 |
| verified_leadership | 19 |
| financials | 4 |
| company_network | 6 |
| locations | 7 |
| Total Stored Rows | 50 |

The enriched leadership dataset contains both automatically collected records and manually researched official executive information.

The total stored rows include overlapping raw and enriched leadership records and do not represent 50 unique entities.

## Data Quality and Validation

The project performs the following data quality operations:

- Duplicate record detection
- Missing-value detection
- Unique individual counting
- Column-level completeness analysis
- Structured field validation
- Source tracking
- Collection method identification
- Manual official source matching

Data completeness measures the availability of information and does not guarantee factual accuracy.

## Financial Calculations

### Revenue Growth

Revenue Growth (%) = ((Current Revenue - Previous Revenue) / Previous Revenue) * 100

### Net Profit Margin

Net Profit Margin (%) = (Net Income / Revenue) * 100

### Operating Margin

Operating Margin (%) = (Operating Income / Revenue) * 100

Financial figures are manually researched from Microsoft annual reports, while growth percentages and profitability metrics are calculated automatically using Python.

## Installation and Execution

### Step 1: Clone the Repository

    git clone https://github.com/Sahana1246/CompanyIntel-AI.git

### Step 2: Open the Project Directory

    cd CompanyIntel-AI

### Step 3: Install Dependencies

    pip install -r requirements.txt

### Step 4: Run Automated Data Collection

    python scraper.py

### Step 5: Generate Financial Dataset

    python financials.py

### Step 6: Generate Company Network and Location Datasets

    python company_data.py

### Step 7: Generate Data Quality Report

    python data_quality.py

### Step 8: Initialize SQLite Database

    python database.py

### Step 9: Launch the Application

    python -m streamlit run app.py

### Local Application URL

http://localhost:8501

## Challenges Faced and Solutions

### Challenge 1: HTTP 403 Forbidden Error

Microsoft's official leadership website blocked automated HTTP requests.

Solution:

The data collection pipeline was switched to the publicly accessible Wikidata API.

### Challenge 2: Duplicate Leadership Results

The initial NLP assistant returned multiple records for the same individual.

Solution:

Role-based matching and unique-person filtering were implemented to reduce duplicate results.

### Challenge 3: Irrelevant NLP Responses

The initial search returned executives whose descriptions contained matching keywords but whose Microsoft roles were unrelated to the question.

Solution:

Exact designation matching and relevance filtering were introduced.

### Challenge 4: Map Visualization

The initial geographical map did not display correctly.

Solution:

Plotly geographical scatter visualization was implemented to display selected operating locations.

### Challenge 5: Structured Data Management

Multiple datasets required organized and accessible storage.

Solution:

SQLite was implemented with separate tables and an interactive Database Explorer.

### Challenge 6: Incomplete Executive Information

Some leadership positions were missing from the automated dataset.

Solution:

Additional executive information was manually researched from official Microsoft sources and combined with the automated dataset.

## Data Sources

- Microsoft Official Website:
  https://www.microsoft.com/

- Microsoft Leadership:
  https://news.microsoft.com/source/leadership/

- Wikidata Microsoft Entity:
  https://www.wikidata.org/wiki/Q2283

- Microsoft Investor Relations:
  https://www.microsoft.com/en-us/investor

- Microsoft 2025 Annual Report:
  https://www.microsoft.com/investor/reports/ar25/

- Microsoft 2026 Annual Report:
  https://www.microsoft.com/investor/reports/ar26/

- Microsoft Acquisition History:
  https://www.microsoft.com/en-us/investor/acquisition-history

- Microsoft Office Locations:
  https://www.microsoft.com/en-us/about/office-locations

## Security and Privacy

- Only publicly available company information is collected.
- No confidential employee information is collected.
- Sensitive configuration files are excluded using .gitignore.
- No external generative AI API key is required.

## Project Limitations

- Wikidata information may be incomplete or outdated.
- Some leadership records require independent verification.
- Executive verification uses manually researched official information rather than continuous live verification.
- Financial, acquisition and location datasets are manually researched.
- Geographical coordinates represent approximate city centers.
- The location dataset represents selected operating locations rather than Microsoft's entire global presence.
- NLP relevance scores do not represent factual certainty.
- The AI assistant uses information retrieval and template-based summaries rather than a generative LLM.
- Database tables are stored separately without foreign-key relationships.

## Future Enhancements

- Automated annual report extraction
- Generative AI integration
- Real-time financial data updates
- Expanded executive verification
- Automated data refresh scheduling
- Multi-company intelligence analysis
- Advanced corporate relationship analysis
- Cloud database integration

## Conclusion

CompanyIntel AI demonstrates an end-to-end corporate intelligence workflow using automated data collection, structured storage, data quality analysis, natural language processing and interactive visualizations.

The project transforms publicly available corporate information into an organized intelligence platform that supports company research, executive analysis, financial exploration and geographic visualization.

## Developer

**Sahana Basannavar**

Data Analytics | Python | SQL | Machine Learning | Business Intelligence

Developed for the Stage-X Space Data Analyst Practical Technical Assessment.
