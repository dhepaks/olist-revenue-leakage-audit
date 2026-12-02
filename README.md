# olist-revenue-leakage-audit
End-to-end e-commerce fulfillment and retention audit of 99,441 Olist orders using Python (Pandas) and Tableau Public. Quantifies R$ 103.2K in preventable revenue leakage (R$ 97.2K cancelled orders + R$ 5.9K churn loss) and isolates 37.3% of late deliveries to 1.7% of merchants.
# Olist E-Commerce Revenue Leakage & Fulfillment Audit

**Live Interactive Dashboard:** [View on Tableau Public](https://public.tableau.com/app/profile/dhepak.s/viz/OlistE-CommerceRevenueLeakageFulfillmentAudit/OlistFulfillmentRetentionAuditR103_2KRevenueLeakage)  
**Author:** Dhepak S | Data Analytics Portfolio  

---

## Executive Summary
An end-to-end operational and retention audit of **99,441 e-commerce orders** across the Brazilian Olist marketplace (2016–2018). By connecting order fulfillment timestamps, seller-level SLA performance, and customer repeat-purchase cohorts, this project quantifies **R$ 103,188 in preventable revenue leakage** and isolates its root cause to a concentrated group of **50 merchants (1.7% of active sellers)**.

### Headline Metrics
| Metric | Finding | Business Impact |
| :--- | :--- | :--- |
| **Total Revenue Leakage** | **R$ 103,188** | Combined direct cancellation losses and churn-driven repeat revenue loss. |
| **Direct Order Losses** | **R$ 97,243** | Lost across **1,234 cancelled and unfulfilled orders**, peaking at **R$ 23.3K in Q3 2018**. |
| **Late Delivery SLA Miss Rate** | **8.11%** | **7,826 delivered orders** arrived after the customer's estimated delivery date. |
| **Repeat Conversion Drop** | **-17.4%** | First-time buyer repeat conversion dropped from **3.04%** (on-time) to **2.51%** (late)—costing **40 repeat buyers (~R$ 5,945)**. |
| **Seller Bottleneck Concentration** | **37.3% of Delays** | Driven by just **50 out of 2,970 active sellers (1.7%)**. |

---

## Analytical Workflow & Repository Structure
All data cleaning, cohort tracking, and statistical aggregation were executed in **Python (Pandas)** before exporting a denormalized, order-level master table for **Tableau Public**.

* `analytics.py` — Initial exploratory metrics and baseline order/revenue profiling.
* `01_data_inspection.py` — Schema validation, null auditing, and primary/foreign key verification across 9 relational tables.
* `02_delivery_sla_audit.py` — Timestamp normalization and SLA variance calculation (`actual_delivery - estimated_delivery`).
* `03_churn_and_revenue_loss.py` — Customer cohort sequencing (`customer_unique_id`) to isolate first-order delivery experience and quantify lost repeat revenue.
* `04_seller_concentration.py` — Seller-level Pareto analysis identifying the top 50 delay-driving merchants.
* `05_category_and_geo_breakdown.py` — Product category and state-level fulfillment bottleneck segmentation.
* `06_export_tableau_data.py` — Pre-aggregated master flat-file generation (`olist_tableau_master.csv`) to prevent many-to-many join duplication in Tableau.
* `Olist_E-Commerce_Executive_Summary.pdf` — One-page executive briefing slide prepared for Operations, Logistics, and Retention leadership.

---

## Strategic Recommendations
1. **Enforce Merchant SLA Caps & Penalties (Operations):** Place the top 50 delay-driving merchants on automated daily order-routing caps until their 30-day on-time dispatch rate exceeds 95%.
2. **Dynamic Delivery Buffer Adjustments (Logistics):** Pad estimated delivery promises by +2 business days on high-delay categories (`bed_bath_table`, `health_beauty`, `sports_leisure`) during peak Q3 volume surges.
3. **Automated Late-Order Recovery Trigger (CRM / Retention):** Trigger an automated apology + R$ 15 next-order voucher the moment a first-time buyer's shipment crosses its estimated delivery date without a carrier scan.
