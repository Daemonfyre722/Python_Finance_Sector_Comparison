# Sector Performance & Correlation Analysis

This project analyzes the performance of major stock market sectors using historical data and visualizes both their growth trends and inter-sector relationships. The goal is to understand how different sectors have evolved over time and how they move relative to each other.

## What this project does

The script fetches historical stock price data for selected companies across multiple sectors, computes returns, aggregates sector-level performance, and visualizes:

* Cumulative growth of each sector over time
* Correlation between sector returns

## Tools and libraries used

* Python
* yfinance – for fetching historical market data
* pandas – for data manipulation and aggregation
* numpy – for numerical computations
* matplotlib – for plotting growth trends
* seaborn – for correlation heatmap visualization

## How it works

* Define sector-wise stock groupings (Tech, Finance, Health, Energy)

* Combine all tickers into a single list

* Download historical adjusted closing prices using Yahoo Finance

* Perform initial exploratory data analysis (EDA):

  * View sample data
  * Check dataset shape and structure
  * Identify missing values

* Compute daily log returns for each stock

* Aggregate returns at the sector level using median values

* Convert sector returns into cumulative growth (base value = 100)

* Create visualizations:

  * Line chart showing sector-wise cumulative growth
  * Heatmap showing correlation between sector returns

## Output

* Console output displaying:

  * Sample data preview
  * Dataset dimensions
  * Data types and missing values summary

* Two key visualizations:

  1. **Cumulative Growth Chart**

     * Shows how each sector would have grown over time starting from $100
     * Helps compare relative performance across sectors

  2. **Correlation Matrix Heatmap**

     * Displays how closely sectors move together
     * Values range from -1 (inverse relationship) to +1 (strong positive relationship)

## Visualization style

* Clean side-by-side subplot layout
* Line plots with labeled sectors and grid for readability
* Heatmap with annotated correlation values
* Color gradient to highlight strength of relationships

## Purpose

This project was built to:

* Practice financial data analysis using Python
* Understand sector-level market behavior
* Explore return calculations and aggregation techniques
* Develop data visualization skills using matplotlib and seaborn

It serves as a foundation for more advanced portfolio analysis, risk modeling, and market research.
