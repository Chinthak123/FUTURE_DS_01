
E-Commerce Business Analytics Dashboard

A Python-based Interactive Data Visualization Project
📌 Project Overview

This project was developed as part of my Data Science Internship. The primary objective was to transform raw e-commerce transactional data into a functional, interactive business dashboard. By utilizing the Python ecosystem, I built a tool that allows stakeholders to track key performance indicators (KPIs), identify sales trends, and analyze regional market performance in real-time.
🛠️ Tech Stack

    Frontend/Framework: Streamlit (for building the web interface)

    Data Manipulation: Pandas (Data cleaning, filtering, and aggregation)

    Visualizations: Plotly Express (Interactive charts and geospatial maps)

    Data Source: data.csv (Online Retail dataset containing 500k+ transactions)

🚀 Key Features

    Live KPI Metrics: Real-time calculation of Total Revenue, Order Count, Average Order Value, and Unique Customer base.

    Interactive Sidebar: Dynamic filtering by Country, allowing for localized market analysis.

    Time-Series Analysis: A monthly revenue trend line to identify business growth and seasonality.

    Product Performance: A horizontal bar chart showcasing the top 10 products by revenue.

    Global Sales Map: A choropleth map to visualize geographic revenue distribution.

    Automated Insights: Logic-driven text summaries that identify peak sales months and top-performing regions.

📸 Screenshots

To see the dashboard in action without running the code, I have included high-resolution screenshots of the website in the screenshots/ folder of this repository.
1. Executive Overview & Trends

Figure 1: Displays the KPI cards and the monthly revenue trend.
2. Geographic & Product Analysis

Figure 2: Displays the global heat map and best-selling products.
🧹 Data Processing Highlights

In salesd.py, I implemented several critical data engineering steps:

    Type Conversion: Converted InvoiceDate to datetime objects for accurate time-series plotting.

    Data Integrity: Filtered out negative Quantity and UnitPrice values to ensure the analysis reflects actual sales rather than returns or errors.

    Feature Engineering: Created a Revenue column (Quantity×UnitPrice) and a MonthYear period for cleaner grouping.

    Caching: Used @st.cache_data to ensure the app remains fast and responsive when handling large datasets.

⚙️ How to Run

    Clone the Repository:
    Bash

    git clone https://github.com/your-username/your-repo-name.git

    Install Dependencies:
    Bash

    pip install streamlit pandas plotly

    Launch the Dashboard:
    Bash

    streamlit run salesd.py
