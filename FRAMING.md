# Croma Weekly Sales Feeds — Analysis Framing

## Business question

How did Croma's Web, App, and Marketplace channels perform across the six-week reporting period, and what conclusions can be supported by the available sales data?

## Scope

- Reporting period: Weeks 1–6.
- Sources: Web, App, and Marketplace.
- Input: 18 weekly sales CSV files and two reference files.
- Analysis includes only rows accepted by the cleaning pipeline.
- Files with header mismatches are rejected in the main analysis. Alternative header mapping is evaluated separately as a what-if scenario.

## Key metric definitions

| Metric | Definition |
|---|---|
| Gross revenue | Quantity × unit price |
| Net revenue | Gross revenue − discount |
| Discount rate | Discount ÷ gross revenue × 100 |
| Distinct orders | Count of unique order IDs |
| Net revenue per order | Net revenue ÷ distinct orders |
| Active weeks | Number of weeks with at least one kept row for the source |
| Net revenue per active week | Net revenue ÷ active weeks |

All revenue values are in INR. Revenue and per-order values are rounded to whole INR. Discount rates are shown to one decimal place.

## Data-quality rules

- Read source columns as text and preserve the original row order.
- Process weeks in ascending order and sources in Web, App, Marketplace order.
- Apply rejection rules in this priority:
  HEADER_MISMATCH, MISSING_KEY, TEST_ORDER, BAD_DATE, BAD_MONEY, BAD_QTY, DUPLICATE.
- Normalize order IDs and SKUs before duplicate checks.
- Treat blank city values as Unknown.
- Use only active products for the category analysis.

## Analysis questions

1. Which source has the highest total net revenue?
2. Which source has the highest net revenue per active week?
3. Which source has the highest net revenue per order?
4. How much would App net revenue be overstated if identified resend rows were retained?
5. What changes if Marketplace's `promo_inr` field is treated as `disc_inr`?
6. Does joining only active products preserve the number of sales rows?
7. Can the available data establish whether Marketplace revenue fell after Week 3?

## Limitations

Marketplace Weeks 4–6 contain header mismatches and are excluded from the main analysis. Therefore, the available data cannot establish a six-week Marketplace revenue trend or confirm whether revenue fell after Week 3.

The analysis is descriptive. It does not establish why channel performance differs or whether changing marketing spend would cause incremental revenue.