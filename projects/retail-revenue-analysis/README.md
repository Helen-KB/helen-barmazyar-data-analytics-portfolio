# E-commerce Revenue & Returns Analysis

**Business analytics portfolio | Helen Barmazyar**

[Professional portfolio](https://helen-barmazyar-portfolio.nativesequoia17.chatgpt.site) · [UCI dataset](https://archive.ics.uci.edu/dataset/352/online+retail) · [Executed notebook](retail_revenue_analysis.ipynb)

## Business question

How did a UK online retailer's merchandise sales perform across 12 complete months? Which countries and products contributed most, how significant were cancellation amounts, and what can be learned about customers with known IDs?

This AI-assisted learning project uses a reproducible, approachable workflow with Pandas, Matplotlib, and SQLite. It connects data-quality decisions to business metrics instead of estimating unsupported profit figures.

## Executive summary

| KPI | Result |
| --- | ---: |
| Raw transaction lines | 541,909 |
| Eligible sales and cancellation lines | 506,073 |
| Gross merchandise sales | £9,632,333.24 |
| Recorded merchandise cancellation value | £301,809.80 |
| Net merchandise value | £9,330,523.44 |
| Sales orders (distinct eligible sale invoices) | 18,957 |
| Average gross order value | £508.11 |
| Cancellation value / gross merchandise sales | 3.13% |
| Identified purchasing customers | 4,293 |
| Identified repeat purchasing customers | 2,742 (63.87%) |

**Period:** 1 Dec 2010–30 Nov 2011. Currency: GBP. Figures are descriptive merchandise-value calculations after the documented filters, not audited revenue, net profit or matched return rates.

![Monthly merchandise sales and net merchandise value](outputs/monthly_sales.png)

### Findings and business implications

- November 2011 was the highest complete month, with £1.45 million of gross merchandise sales. Plan to investigate seasonal inventory and staffing needs using more years of data before forecasting.
- The UK accounted for 84.64% of gross merchandise sales. The Netherlands was the largest non-UK customer market (£272,161); geographical concentration is worth examining alongside market-specific delivery costs and demand.
- January 2011 had a 13.65% cancellation-value ratio. One recorded cancellation invoice accounted for £77,183.60 (about 84.3% of that month's cancellation value). This is an investigation target, not proof of any specific cause; the invoice remains in the analysis.
- Repeat buyers were 63.87% of identified purchasing customers during the window. Customers with missing identifiers cannot be classified; 85.39% of gross merchandise sales value had a customer ID.

![Largest non-UK customer markets](outputs/country_sales.png)

![Monthly cancellation-value ratio](outputs/cancellation_ratio.png)

## Workflow

1. **Load:** convert the original UCI workbook to CSV; inspect row counts, dates, types and missing values.
2. **Clean:** flag exact duplicates, preserve sales even when customer IDs are absent, limit to complete months, apply explicit merchandise-code and positive-price rules, and separate sale/cancellation lines.
3. **Analyze:** compute sales, cancellation value, orders, average order value, market/product contribution and repeat purchase behavior.
4. **Validate:** reproduce monthly and repeat-customer metrics with SQLite. The notebook verifies monthly totals within £0.01 and exact agreement for customer counts.
5. **Communicate:** export BI-ready CSVs and charts, and document decisions and limitations.

### Data quality and scope

The observed file contains 135,080 missing customer IDs, 1,454 missing descriptions and 5,268 exact repeated rows. Removing exact repetitions is an assumption, not proven duplication: the gross difference versus keeping them was £23,211.39 (0.24%). See [filter audit](outputs/data_quality_audit.csv).

Only stock codes matching five digits with zero to two trailing letters are included as a merchandise proxy. This excludes many postage/fee/admin codes but may exclude some legitimate special-format products. Non-positive prices and non-cancellation quantity adjustments are excluded. December 2011 is incomplete and is excluded from all headline KPIs.

## Reproduce locally

Open this project folder in VS Code. In a terminal:

```bash
python -m pip install -r requirements.txt
python download_data.py
```

Open [retail_revenue_analysis.ipynb](retail_revenue_analysis.ipynb), select your Python environment as the kernel, then choose **Run All**. The first script creates the full raw CSV directly from the official source; the notebook writes charts, summary CSVs and a SQLite database to `outputs/`.

The provided [sample CSV](data/sample_transactions.csv) contains 250 reproducibly sampled real transaction lines (customer IDs omitted in this preview). It is **not** the input for the full analysis; running the full notebook requires the 541,909-row CSV.

| File | Purpose |
| --- | --- |
| [retail_revenue_analysis.ipynb](retail_revenue_analysis.ipynb) | Executed, commented analysis and visualizations |
| [download_data.py](download_data.py) | Download and conversion from the official file to CSV |
| [analysis.sql](analysis.sql) | Standalone SQL analysis queries, including a CTE |
| [kpis.csv](outputs/kpis.csv) | KPI table |
| [monthly_performance.csv](outputs/monthly_performance.csv) | Monthly gross, cancellation, net values and ratio |
| [country_performance.csv](outputs/country_performance.csv) | Country-level sales/orders/share |
| [top_products.csv](outputs/top_products.csv) | Top 25 products by gross sales |
| [customer_summary.csv](outputs/customer_summary.csv) | Identified customer purchase frequency segments |
| [cancellation_review.csv](outputs/cancellation_review.csv) | Cancellation concentration diagnostic |
| [data_quality_audit.csv](outputs/data_quality_audit.csv) | Sequential row-count audit |

## Source and limitations

Chen, D. (2015). *Online Retail* [Dataset]. UCI Machine Learning Repository. [DOI 10.24432/C5BW33](https://doi.org/10.24432/C5BW33). [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The original workbook was converted to CSV; sample and aggregate outputs are derived from it.

The original data describe historical transactions at one retailer, not today's market. Costs, taxes, and complete refund/original-sale links are absent, so profitability and accounting revenue cannot be calculated from this dataset. Country is customer location, not necessarily delivery destination. Differences in the identified-customer subset may bias the repeat purchase share. There is no causal or forecasting model.

This project is maintained as an AI-assisted learning example. Its scope and methods are designed to be reproduced, reviewed and explained rather than represented as unaided professional employment.
