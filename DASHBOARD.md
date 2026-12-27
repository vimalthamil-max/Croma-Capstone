# Croma Weekly Sales Dashboard Specification

## Sheet 1: Channel Performance Overview

**Purpose:** Compare overall performance across Web, App and Marketplace.

- **Chart type:** Horizontal bar chart.
- **X-axis:** Net revenue (INR crore).
- **Y-axis:** Sales source.
- **KPI definitions:**
  - Total net revenue = Gross revenue − Discount.
  - Distinct orders = Unique order IDs.
  - Discount rate = Discount / Gross revenue × 100.

| Source | Net revenue (INR crore) | Orders | Discount rate |
|---|---:|---:|---:|
| App | 97.15 | 49,506 | 11.9% |
| Web | 93.41 | 35,130 | 4.9% |
| Marketplace | 52.41 | 14,104 | 7.9% |

**Observation:** App leads in total net revenue. Marketplace has the highest net revenue per order.

## Sheet 2: Revenue Productivity

**Purpose:** Compare revenue productivity using active weeks and order value.

- **Chart type:** Clustered bar chart.
- **X-axis:** Sales source.
- **Y-axis:** Net revenue (INR crore).
- **Series:** Net revenue per active week and net revenue per order, displayed as separate KPI charts because their units differ.

| Source | Active weeks | Net per active week (INR) | Net per order (INR) |
|---|---:|---:|---:|
| Web | 5 | 186,827,141 | 26,591 |
| App | 6 | 161,910,829 | 19,623 |
| Marketplace | 3 | 174,684,233 | 37,156 |

**Observation:** Web leads on net revenue per active week. Marketplace leads on net revenue per order. Marketplace has only three active weeks.

## Sheet 3: Weekly Revenue Trend

**Purpose:** Show weekly net revenue by source.

- **Chart type:** Multi-series line chart.
- **X-axis:** Week number (1–6).
- **Y-axis:** Net revenue (INR crore).
- **Series:** Web, App and Marketplace.

**Data coverage:**

- Web: Weeks 1, 2, 3, 5 and 6. Week 4 has no kept rows.
- App: Weeks 1–6.
- Marketplace: Weeks 1–3 only.

**Important limitation:** Marketplace Weeks 4–6 were rejected due to header mismatches. Do not interpret the missing weeks as zero revenue or use this chart to claim that Marketplace revenue declined after Week 3.

## Sheet 4: Data Quality and Reconciliation

**Purpose:** Monitor feed quality and ensure all received rows are accounted for.

- **Chart type:** Bar chart for rejected rows by reason, with KPI cards for received, kept and rejected rows.
- **X-axis:** Rejection reason.
- **Y-axis:** Rejected rows (count).

| KPI | Value |
|---|---:|
| Received rows | 174,175 |
| Kept rows | 138,066 |
| Rejected rows | 36,109 |
| Reconciliation | Passed |

**Rejected rows by reason:**

| Reason | Rows |
|---|---:|
| HEADER_MISMATCH | 22,134 |
| DUPLICATE | 12,264 |
| BAD_DATE | 707 |
| MISSING_KEY | 311 |
| TEST_ORDER | 320 |
| BAD_MONEY | 223 |
| BAD_QTY | 150 |

**Observation:** Header mismatches are the largest rejection category. Marketplace Weeks 4–6 require source-owner clarification before trend analysis.