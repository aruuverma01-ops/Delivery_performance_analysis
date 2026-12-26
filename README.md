# Delivery Performance Dashboard

An end-to-end data analytics portfolio project analyzing delivery
performance for an e-commerce business using the Olist Brazilian
E-Commerce dataset. The project uses Python for data exploration and
cleaning, SQL for analytical queries, and Power BI for interactive
reporting.

## Project Overview

The objective of this project is to understand how efficiently customer
orders are delivered, identify delivery delays, compare performance
across locations and product categories, and explore the relationship
between delivery experience and customer review scores.

The analysis focuses on: - Overall delivery performance - On-time
vs. late deliveries - Monthly delivery trends - City-wise and state-wise
delivery performance - Product category-wise delivery performance -
Order status distribution - Average review score by delivery status

## Tools & Technologies

  Tool       Purpose
  ---------- ----------------------------------------------------
  Python     Data exploration, cleaning and validation
  Pandas     Data manipulation and analysis
  SQLite     Database storage and SQL analysis
  SQL        Aggregations and performance analysis
  Power BI   Interactive dashboard and visualizations
  GitHub     Project version control and portfolio presentation

## Dataset

**Dataset:** Olist Brazilian E-Commerce Public Dataset\
**Source:** Kaggle -- Brazilian E-Commerce Public Dataset by Olist\
https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

The original dataset contains multiple CSV files covering orders,
customers, products, sellers, payments, reviews, order items,
geolocation and product category translations.

This project uses the cleaned CSV files prepared during the Python
phase. Eight cleaned CSV files were imported into the SQL environment
for analysis. The exact table/file inventory should be kept consistent
with the final `Dataset/Cleaned/` folder.

## Repository Structure

``` text
Delivery-Performance-Dashboard/
│
├── Dataset/
│   ├── Raw/
│   └── Cleaned/
│
├── Python/
│   └── Data exploration, cleaning and validation scripts
│
├── SQL/
│   └── SQL analysis queries
│
├── PowerBI/
│   └── delivery_analysis.pbix
│
├── Reports/
│   └── Analysis outputs and dashboard screenshots
│
└── README.md
```

## Project Workflow

### 1. Data Exploration (Python)

-   Loaded and inspected the source CSV files.
-   Reviewed dataset dimensions, column names and missing values.
-   Explored the structure and quality of the available data.

### 2. Data Cleaning & Validation (Python)

-   Prepared cleaned datasets for analysis.
-   Checked data quality and validated the cleaned outputs.
-   Saved cleaned CSV files separately from the raw data.

### 3. SQL Analysis (SQLite)

-   Created a SQLite database.
-   Imported the cleaned CSV files into database tables.
-   Verified the imported tables and performed analytical queries.
-   Analyzed overall, monthly, city-wise and product category-wise
    delivery performance.

### 4. Dashboard Development (Power BI)

The Power BI report contains two report pages and includes the following
visuals:

  -----------------------------------------------------------------------
  Visualization                       Purpose
  ----------------------------------- -----------------------------------
  Total Delivered Orders              Shows the total number of delivered
                                      orders

  On-Time Orders                      Shows orders delivered on or before
                                      the estimated date

  Late Orders                         Shows orders delivered after the
                                      estimated date

  On-Time Delivery Rate               Shows the percentage of delivered
                                      orders completed on time

  Average Review Score                Shows the average customer review
                                      score

  Monthly Delivery Trend              Tracks on-time delivery performance
                                      over time

  City-wise Performance               Compares delivery performance by
                                      customer city

  State-wise Performance              Compares on-time delivery across
                                      states

  Category-wise Performance           Compares delivery performance
                                      across product categories

  Order Status Distribution           Displays the distribution of order
                                      statuses

  Delivery Status vs. Review Score    Compares average review scores by
                                      delivery status
  -----------------------------------------------------------------------

The report also includes Year, State and Product Category filters.

## Key Performance Indicators (KPIs)

The following figures were recorded during the SQL analysis:

  KPI                                     Result
  --------------------------------- ------------
  Delivered Orders                        96,470
  On-Time Orders                          88,644
  Late Orders                              7,826
  On-Time Delivery Rate                   91.89%
  Average Actual Delivery Time        12.56 days
  Average Estimated Delivery Time     23.74 days

**On-Time Delivery Rate formula:**

``` text
On-Time Delivery Rate =
(On-Time Orders / Total Delivered Orders) * 100
```

The KPI values above represent the results recorded during the analysis.
Dashboard filters may change the displayed values according to the
selected year, state or product category.

## Key Observations

-   The recorded overall on-time delivery rate was 91.89%.
-   The analysis identified 7,826 late deliveries among 96,470 delivered
    orders.
-   Monthly analysis helps monitor changes in delivery performance over
    time.
-   City, state and product category comparisons help identify
    differences in delivery performance across segments.
-   Review-score analysis provides an additional view of customer
    experience by delivery status.

These observations describe the analyzed dataset and should not be
interpreted as proof of the cause of delivery delays.

## How to Run the Project

1.  Clone or download this repository.
2.  Review the raw and cleaned datasets in the `Dataset/` folder.
3.  Open the Python scripts in the `Python/` folder and run them in an
    environment with the required packages installed.
4.  Open the SQLite database using a SQLite-compatible database editor
    and run the SQL scripts in the `SQL/` folder.
5.  Open `PowerBI/delivery_analysis.pbix` in Power BI Desktop.
6.  If prompted, update the data source paths to match your local
    project folder.
7.  Refresh the data and use the report filters to explore the
    dashboard.

### Python Requirements

The Python analysis uses Pandas. Install it with:

``` bash
pip install pandas
```

Other packages may be required depending on the final scripts in the
`Python/` folder.

## Project Status

-   [x] Dataset exploration
-   [x] Data cleaning and validation
-   [x] Overall delivery performance analysis
-   [x] Monthly delivery performance analysis
-   [x] City-wise delivery analysis
-   [x] Product category-wise delivery analysis
-   [x] SQLite database and SQL analysis
-   [x] Power BI dashboard development
-   [ ] Final repository review and GitHub publication

## Future Improvements

-   Add more detailed delivery-delay analysis.
-   Investigate additional factors that may be associated with late
    deliveries.
-   Improve dashboard interactivity and drill-through analysis.
-   Add automated data refresh and a repeatable ETL workflow.

## Author

**Data Analytics Portfolio Project**

This project was developed as a hands-on learning project to practice
data analysis, SQL querying, data visualization and business reporting.

------------------------------------------------------------------------

*Dataset credit: Olist Brazilian E-Commerce Public Dataset, published on
Kaggle.*
