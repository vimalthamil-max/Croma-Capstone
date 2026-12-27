# AI Note Audit

The generated note contains eight numbered claims. Each claim was checked against `results.json`, pipeline outputs and SQL results.

## Claim-by-claim audit

### Claim 1 — FAIL
**Claim:** 175,400 rows received, 141,200 kept and 33,300 rejected.

**Source:** `results.json` → `rows`

**Actual value:** 174,175 received, 138,066 kept and 36,109 rejected.

**Issue:** All three figures in the AI note are incorrect.

### Claim 2 — PASS
**Claim:** App earned INR 9.7 crore in net revenue.

**Source:** `results.json` → `by_source.app.net_revenue_inr`

**Actual value:** INR 971,464,975 (approximately INR 9.71 crore).

**Issue:** The claim is correct after rounding.

### Claim 3 — FAIL
**Claim:** App's 20 percent discounts drove its higher revenue.

**Source:** `results.json` → `by_source.app.discount_rate_pct`

**Actual value:** App discount rate is 11.9%.

**Issue:** The stated 20% is incorrect. The data also cannot establish that discounts caused higher revenue.

### Claim 4 — PASS
**Claim:** Website earned more net revenue per active week than App.

**Source:** `results.json` → `by_source.web.net_per_active_week_inr` and `by_source.app.net_per_active_week_inr`

**Actual value:** Web INR 186,827,141; App INR 161,910,829.

**Issue:** The comparison is correct.

### Claim 5 — FAIL
**Claim:** App is the biggest channel, so its orders are the most valuable.

**Source:** `results.json` → `by_source`

**Actual value:** App has the highest total net revenue at INR 971,464,975. Marketplace has the highest net revenue per order at INR 37,156, compared with Web INR 26,591 and App INR 19,623.

**Issue:** Highest total revenue does not mean highest revenue per order.

### Claim 6 — FAIL
**Claim:** Marketplace net revenue fell by half from Week 4.

**Source:** `out/reconciliation.csv` and `results.json` → `by_source.mkt.active_weeks`

**Actual value:** Marketplace Weeks 4, 5 and 6 were rejected due to header mismatches. Marketplace has only three active weeks in the main analysis.

**Issue:** The available data cannot establish a revenue decline from Week 4.

### Claim 7 — FAIL
**Claim:** App discount rate is 7 percent higher than Website.

**Source:** `results.json` → `by_source.app.discount_rate_pct` and `by_source.web.discount_rate_pct`

**Actual value:** App 11.9%; Web 4.9%. The difference is 7 percentage points. The relative increase is approximately 142.9%.

**Issue:** The AI note confuses percentage points with relative percentage difference. Under the audit rule, the claim is incorrect.

### Claim 8 — PASS
**Claim:** Every row received is accounted for: kept plus rejected equals received for each source.

**Source:** `out/reconciliation.csv`

**Actual value:** The pipeline reconciliation check passed. Overall, 138,066 kept + 36,109 rejected = 174,175 received.

**Issue:** No reconciliation issue identified.

## Final audit summary

| Result | Count |
|---|---:|
| Claims checked | 8 |
| PASS | 3 |
| FAIL | 5 |

## Overall assessment

The AI note correctly identifies the App's approximate total revenue and the Website's stronger net revenue per active week. However, it contains incorrect row counts, an incorrect discount rate, unsupported causal reasoning, a misleading order-value conclusion and an unsupported Marketplace trend claim.

The recommendation to move festive budget to the App is not supported by this analysis alone. The note should be corrected before management use.