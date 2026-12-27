# Weekly Sales Review Memo

**To:** Meera Iyer, Head of Omnichannel Finance  
**Subject:** Croma weekly sales feeds – Channel performance and data quality

## Decision

Do not allocate the next month's budget to App based on total revenue alone. App leads in total net revenue, but Web leads in revenue per active week, while Marketplace leads in revenue per order. Channel decisions should depend on the business objective and validated data.

## Evidence

The pipeline received 174,175 rows, kept 138,066 and rejected 36,109. App generated INR 971,464,975 in net revenue, followed by Web at INR 934,135,705 and Marketplace at INR 524,052,699.

Web recorded the highest net revenue per active week at INR 186,827,141. Marketplace recorded the highest net revenue per order at INR 37,156.

## What I rejected

The Marketing claim that App is the biggest channel by every performance measure is rejected. The Merchandising claim that App orders are worth the most is also rejected. The Finance claim that Marketplace revenue fell after Week 3 cannot be verified because Marketplace Weeks 4–6 were rejected due to header mismatches.

## Next Monday

Ask the Marketplace data owner to confirm the meaning of `promo_inr` and provide corrected files or an approved mapping. Rerun the pipeline after confirmation. Keep the alias what-if results separate from confirmed revenue.

## Biggest risk

Making budget decisions using incomplete Marketplace data or treating an unapproved header mapping as confirmed revenue. Joining to all product records also increases sales rows from 138,066 to 143,287; use active products only.

---

## Assignment questions

### 1. Which number would you not trust, and what check would you run?

I would not trust the six-week Marketplace revenue trend. Weeks 4–6 failed header validation. I would ask the source owner to confirm the changed field and compare corrected headers, row counts and revenue before rerunning reconciliation.

### 2. If App resend rows were kept, by how much would App net revenue be overstated?

The identified App resend rows total 9,809, with net revenue of INR 136,102,723. If retained, App net revenue would be overstated by approximately INR 13.61 crore.

### 3. What can this data not tell us?

It cannot establish why one channel performs better, whether discounts caused higher revenue, whether Marketplace revenue declined after Week 3, or whether moving marketing budget to App would generate incremental revenue. These require additional validated data and suitable analysis.