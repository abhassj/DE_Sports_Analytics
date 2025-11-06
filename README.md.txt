# Sports Analytics: ICC T20 World Cup 2022

## Project Overview
This data engineering and analytics mini-project focuses on analyzing team and player performance data from the **ICC Men's T20 World Cup 2022** to derive meaningful, data-driven insights. The project encompasses a complete ETL (Extract, Transform, Load) pipeline, structured data modeling, and interactive visualization.

## Data Pipeline and Methodology

The solution employs a foundational data pipeline to process the raw, unstructured data and prepare it for analysis:

1.  **Extract (E):** Match-by-match data and player information were extracted from raw JSON files.
2.  **Transform (T):** Python and the Pandas library were used for comprehensive data cleaning and transformation:
    * Creating a unique `match_id` by mapping match names (e.g., 'Namibia Vs Sri Lanka') to their scorecard ID (e.g., 'T20I # 1823').
    * Standardizing player names by removing unnecessary special characters (like 'â€' and '†').
    * Creating an `out/not_out` column in the batting summary based on the `dismissal` column.
    * Converting the resulting data into structured CSV files (`MATCH_SUMMARY`, `BATTING_SUMMARY`, `BOWLING_SUMMARY`, `PLAYER_INFO`).
3.  **Load (L) & Analysis:** The processed CSV files were loaded into **Power BI** to create a dimensional model and generate interactive dashboards.

## 📊 Data Model (Fact and Dimension Tables)

The cleaned data is organized into a star schema for efficient analysis:

* **Fact Tables:**
    * `fact_batting_summary` (Metrics: runs, balls, 4s, 6s, SR).
    * `fact_bowling_summary` (Metrics: wickets, runs, economy, 0s, wides, noBalls).
* **Dimension Tables:**
    * `dim_match_summary` (Attributes: ground, winner, matchDate).
    * `dim_players` (Attributes: name, team, playingRole, battingStyle).

## Key Technologies
* **Data Processing:** Python, Pandas, Jupyter Notebook
* **Visualization:** Power BI
* **Documentation & Version Control:** GitHub

