# AdTech Real-Time Analytics Platform

**An End-to-End Advertising Data Analytics Project | Python · PostgreSQL · SQL · Streamlit**

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white](https://img.shields.io/badge/Python-3.13-blue?logo=python\&logoColor=white)" alt="Python"/>
&#x20; \<img src="[https://img.shields.io/badge/PostgreSQL-Database-4169E1?logo=postgresql&logoColor=white](https://img.shields.io/badge/PostgreSQL-Database-4169E1?logo=postgresql\&logoColor=white)" alt="PostgreSQL"/>
&#x20; \<img src="[https://img.shields.io/badge/SQL-Analytics-orange?logo=postgresql&logoColor=white](https://img.shields.io/badge/SQL-Analytics-orange?logo=postgresql\&logoColor=white)" alt="SQL"/>
&#x20; \<img src="[https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit&logoColor=white](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit\&logoColor=white)" alt="Streamlit"/>
&#x20; \<img src="[https://img.shields.io/badge/Project-Version%201-success](https://img.shields.io/badge/Project-Version%201-success)" alt="Version 1"/>
\</p>

## 1. Project Overview

The **AdTech Real-Time Analytics Platform** is an end-to-end data analytics project designed to analyze digital advertising event data and evaluate advertising campaign performance.

The platform processes advertising events such as impressions, clicks, and conversions using Python, stores structured data in PostgreSQL, performs analytical operations using SQL, and presents actionable insights through an interactive Streamlit dashboard.

It helps analyze campaign effectiveness, compare advertiser and publisher performance, identify daily and hourly trends, and understand how users interact with digital advertisements.

The current implementation focuses on a local analytics pipeline. A cloud-based analytics architecture using AWS services is planned as the next development phase.

## 2. Business Objectives

The project aims to answer important advertising performance questions:

- How many advertising events were generated?
- What is the distribution of impressions, clicks, and conversions?
- Which campaigns generate the highest number of conversions?
- Which advertisers achieve better click-through rates?
- Which publishers generate more advertising engagement?
- How does campaign performance change over time?
- During which hours is advertising activity higher?
- Which campaigns demonstrate better conversion efficiency?

**Primary objective:** Transform raw advertising event data into meaningful performance metrics and interactive business insights.

## 3. Project Architecture

### Version 1 – Local Analytics Pipeline

\<p align="center">
&#x20; \<strong>CSV Dataset → Python Processing → PostgreSQL → SQL Analytics → Streamlit Dashboard\</strong>
\</p>

```text
              Advertising Event Data
                       |
                       v
                  CSV Dataset
                       |
                       v
                 Python / Pandas
                       |
             +---------+---------+
             |                   |
             v                   v
        Data Cleaning       Data Validation
             |                   |
             +---------+---------+
                       |
                       v
                  PostgreSQL
                       |
                       v
                 SQL Analytics
                       |
                       v
              Streamlit Dashboard
                       |
                       v
             Interactive Insights
```

### Technology Responsibilities

| Technology   | Role                                        |
| ------------ | ------------------------------------------- |
| Python       | Data generation, processing, and validation |
| Pandas       | Data manipulation and analysis              |
| PostgreSQL   | Structured data storage                     |
| SQL          | KPI calculations and analytical queries     |
| Streamlit    | Interactive dashboard development           |
| Plotly       | Interactive charts and visualizations       |
| Matplotlib   | Exploratory data visualization              |
| Git & GitHub | Version control and source code management  |

## 4. Dataset Description

The project uses a simulated advertising event dataset containing **15,000 records** covering a seven-day period.

Each record represents an advertising event.

### Dataset Schema

| Column          | Data Type   | Description                         |
| --------------- | ----------- | ----------------------------------- |
| event_id        | Integer     | Unique advertising event identifier |
| advertiser_id   | VARCHAR     | Advertiser identifier               |
| campaign_id     | VARCHAR     | Advertising campaign identifier     |
| publisher_id    | VARCHAR     | Publisher identifier                |
| event_type      | VARCHAR     | Impression, click, or conversion    |
| event_timestamp | TIMESTAMPTZ | Event date and time                 |

### Event Categories

- **Impression:** An advertisement was displayed.
- **Click:** A user clicked an advertisement.
- **Conversion:** A desired action was recorded after an advertisement interaction.

### Data Quality Validation

The dataset underwent the following validation checks:

- Record count verification.
- Duplicate event ID detection.
- Missing value identification.
- Event type validation.
- Timestamp format validation.

**Validation outcome:** 15,000 records, with no duplicate event IDs, missing values, or invalid event types and timestamps in the validated dataset.

## 5. Key Performance Indicators

The platform calculates the following advertising performance metrics:

| Metric                   | Calculation                  | Purpose                          |
| ------------------------ | ---------------------------- | -------------------------------- |
| Total Events             | COUNT(\*)                    | Measures total recorded activity |
| Impressions              | Count of impression events   | Measures ad exposure             |
| Clicks                   | Count of click events        | Measures engagement              |
| Conversions              | Count of conversion events   | Measures completed actions       |
| CTR                      | (Clicks / Impressions) × 100 | Measures click engagement        |
| Click-to-Conversion Rate | (Conversions / Clicks) × 100 | Measures conversion efficiency   |

### Overall Dataset Results

| KPI                      | Result |
| ------------------------ | -----: |
| Total Events             | 15,000 |
| Impressions              | 12,738 |
| Clicks                   |  1,802 |
| Conversions              |    460 |
| Click-Through Rate       | 14.15% |
| Click-to-Conversion Rate | 25.53% |

*Note: These results are based on the current simulated dataset.*

**Metric scope:** The current dataset does not include advertising spend, revenue, or budget information. Therefore, monetary metrics such as ROAS, CPC, CPA, and revenue are not calculated.

## 6. SQL Analytics

The project includes 12 analytical SQL questions covering different aspects of advertising performance.

| No. | Analysis                            | Business Purpose                                    |
| --- | ----------------------------------- | --------------------------------------------------- |
| 01  | Overall Event Count                 | Measure total advertising activity                  |
| 02  | Event Type Distribution             | Understand event composition                        |
| 03  | Campaign Distribution by Advertiser | Analyze campaign allocation                         |
| 04  | Top Campaigns by Conversions        | Identify conversion leaders                         |
| 05  | Overall Advertising KPIs            | Evaluate overall performance                        |
| 06  | Campaign Performance Comparison     | Compare impressions, clicks, and conversions        |
| 07  | Publisher Performance Analysis      | Identify leading publishers                         |
| 08  | Daily Performance Analysis          | Understand daily trends                             |
| 09  | Hourly Performance Analysis         | Identify activity patterns by hour                  |
| 10  | Publisher Performance Efficiency    | Compare publisher engagement and conversion metrics |
| 11  | Advertiser Performance Analysis     | Compare advertiser CTR and conversion rates         |
| 12  | Best Campaign per Advertiser        | Identify the leading campaign for each advertiser   |

### SQL Concepts Applied

- Aggregate functions: `COUNT()`, `SUM()`
- Conditional aggregation and `FILTER`
- `GROUP BY` and `ORDER BY`
- `CASE` expressions
- Common Table Expressions (CTEs)
- Window functions
- Ranking functions
- Date and time extraction
- NULL handling and safe division

## 7. Interactive Streamlit Dashboard

The Streamlit dashboard provides a consolidated view of advertising performance.

### Dashboard Capabilities

**A. KPI Overview**

- Total events
- Impressions
- Clicks
- Conversions
- CTR
- Click-to-Conversion Rate

**B. Interactive Filtering**

- Date range
- Advertiser
- Campaign
- Publisher

**C. Performance Visualizations**

- Daily impressions and CTR trends
- Conversion funnel
- Top campaigns by conversions
- Campaign efficiency comparison
- Daily and hourly advertising activity

**D. Detailed Analytics**

- Leading campaigns
- Leading publishers
- Best campaign per advertiser
- Campaign performance details
- Advertiser performance
- Publisher performance
- Daily and hourly reports

The dashboard supports interactive filtering to explore advertising performance across different dimensions.

## 8. Project Directory Structure

```text
adtech-real-time-analytics/
│
├── dashboard/
│   ├── local/
│   │   ├── app.py
│   │   ├── charts.py
│   │   ├── data_loader.py
│   │   ├── metrics.py
│   │   └── style.css
│   │
│   └── cloud/
│
├── data/
│   ├── raw/
│   │   └── ad_events.csv
│   │
│   └── processed/
│       └── clean_ad_events.csv
│
├── docs/
│
├── notebooks/
│
├── sql/
│   ├── local/
│   │   └── analytics_queries.sql
│   └── cloud/
│
├── src/
│   ├── local/
│   │   ├── ad_event_generator.py
│   │   ├── data_quality_check.py
│   │   ├── database_connection.py
│   │   ├── eda_analysis.py
│   │   ├── import_data_to_postgres.py
│   │   └── visualization.py
│   │
│   └── cloud/
│
├── tests/
│
├── .gitignore
├── README.md
└── requirements.txt
```

## 9. Installation and Execution

### Prerequisites

- Python 3.x
- PostgreSQL
- pgAdmin
- Git
- VS Code (recommended)

### Step 1: Clone the Repository

```bash
git clone https://github.com/papia0403/adtech-real-time-analytics.git
```

### Step 2: Navigate to the Project

```bash
cd adtech-real-time-analytics
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure PostgreSQL

Create a database named:

```sql
CREATE DATABASE adtech_analytics;
```

Configure your database connection through a local `.env` file:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=adtech_analytics
DB_USER=your_username
DB_PASSWORD=your_password
```

Use your own PostgreSQL credentials. Never commit `.env` or database passwords to GitHub.

### Step 6: Prepare the Database

Ensure PostgreSQL is running, create or prepare the `ad_events` table using the project's SQL schema, and load the processed dataset using the provided data import workflow.

### Step 7: Run the Dashboard

```bash
streamlit run dashboard/local/app.py
```

Open the local dashboard:

```text
http://localhost:8501
```

## 10. Development Roadmap

### Version 1 – Local Analytics

**Status: Completed**

- Simulated advertising event dataset.
- Python-based data processing.
- Data quality validation.
- PostgreSQL integration.
- Analytical SQL queries.
- Streamlit dashboard.
- Interactive KPI and performance analysis.

### Version 2 – Cloud Analytics

**Status: Planned**

The next phase will extend the existing analytics workflow to a cloud-based architecture using AWS.

Planned services:

| AWS Service           | Planned Responsibility          |
| --------------------- | ------------------------------- |
| Amazon S3             | Cloud data storage              |
| AWS Glue Crawler      | Schema discovery                |
| AWS Glue Data Catalog | Metadata management             |
| Amazon Athena         | Serverless SQL analytics        |
| Streamlit             | Interactive dashboard interface |

**Planned architecture:**

```text
       Advertising Event Data
                 |
                 v
             Amazon S3
                 |
                 v
          AWS Glue Crawler
                 |
                 v
        AWS Glue Data Catalog
                 |
                 v
           Amazon Athena
                 |
                 v
        Streamlit Dashboard
```

## 11. Project Outcomes

Through this project, the following practical capabilities were developed:

- Building an end-to-end data analytics workflow.
- Processing and validating structured datasets using Python.
- Connecting Python applications to PostgreSQL.
- Designing and executing analytical SQL queries.
- Calculating advertising performance KPIs.
- Applying SQL aggregation and window functions.
- Developing interactive dashboards using Streamlit.
- Converting raw event data into meaningful business insights.
- Organizing a project using Git and GitHub.

## 12. Project & Author Information

Project: AdTech Real-Time Analytics Platform
Current Implementation: Version 1 – Local Analytics Pipeline
Author: Papia Khatun

Connect with Me

<p>
<a href="https://www.linkedin.com/in/papia-khatun/">
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/linkedin/linkedin-original.svg" width="35" height="35" alt="LinkedIn"/>
</a>
&nbsp;&nbsp;
<a href="https://www.instagram.com/_papiakhatun/">
<img src="https://upload.wikimedia.org/wikipedia/commons/a/a5/Instagram_icon.png" width="35" height="35" alt="Instagram"/>
</a>
&nbsp;&nbsp;
<a href="https://github.com/papia0403/adtech-real-time-analytics">
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/github/github-original.svg" width="35" height="35" alt="GitHub"/>
</a>
</p>

Portfolio: papiakhatun.vercel.app

---

\<p align="center">   \<strong>Built with Python, PostgreSQL, SQL, and Streamlit.\</strong>   \<br/>   Turning advertising event data into actionable insights. \</p>
