# Assumptions and Decisions

## 1. Marketplace header mismatch

Marketplace Weeks 4, 5 and 6 contain the `promo_inr` column instead of the expected `disc_inr` column.

**Decision:** Reject these files in the main pipeline rather than silently changing the schema. The alias what-if analysis is reported separately.

## 2. Marketing claim

**Claim:** App is the biggest channel.

**Verdict:** Rejected.

Web has the highest net revenue per active week at INR 186,827,141, compared with App at INR 161,910,829.

## 3. Merchandising claim

**Claim:** App orders are worth the most.

**Verdict:** Rejected.

Marketplace has the highest net revenue per order at INR 37,156, compared with Web at INR 26,591 and App at INR 19,623.

## 4. Finance claim

**Claim:** Marketplace revenue fell after Week 3.

**Verdict:** Cannot tell.

Marketplace Weeks 4–6 were rejected due to header mismatches. The available data does not cover all six weeks.

## 5. Product join decision

Use only active products when calculating category revenue. The active-product join preserves all 138,066 kept sales rows. Joining to all product records increases the row count to 143,287.

## 6. Next steps

Ask the Marketplace data owner to confirm whether `promo_inr` represents the discount field. Document the approved mapping and rerun the pipeline after confirmation. Keep the alias what-if results separate from the main results.