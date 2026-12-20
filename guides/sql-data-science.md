# SQL, data science and machine learning interviews

**Which rows belong in the denominator?**

Start with a candidate summary below. The practice column and timed drill are original exercises by Screna AI.

| Candidate report | What to practice |
| --- | --- |
| [OpenAI · SQL conversion rates and cohort selection](../companies/openai.md#10-sql-conversion-rates-and-cohort-selection) | Compare everyone assigned with people who actually started. |
| [Meta · Advertiser cohorts](../companies/meta.md#advertiser-cohorts) | Keep the full platform in the denominator for spend share. |
| [Uber · Driver fare SQL](../companies/uber.md#driver-fare-sql) | Apply eligibility filters before averaging. |
| [Stripe · Campaign attribution](../companies/stripe.md#campaign-attribution) | Choose an attribution window and a guardrail. |
| [Databricks · Classifier evaluation](../companies/databricks.md#classifier-evaluation) | Explain how prevalence changes precision. |
| [NVIDIA · Bias and variance](../companies/nvidia.md#bias-and-variance) | Use validation error to discuss model complexity. |

## 10-minute SQL drill

An assignment table contains users A, B and C once each. A has two qualifying purchases, B has one and C has none. Write a query for the fraction of assigned users who bought anything. Assume all payments are eligible.

<details>
<summary>Check your reasoning</summary>

The answer is 2/3. A raw left join produces four rows and can incorrectly return 3/4.

```sql
WITH buyers AS (
  SELECT DISTINCT user_id FROM payments
)
SELECT AVG(CASE WHEN b.user_id IS NULL THEN 0.0 ELSE 1.0 END) AS conversion
FROM assignments a
LEFT JOIN buyers b ON a.user_id = b.user_id;
```

Add another purchase for A. The result should stay the same.

</details>

Additional practice · [A reversal in an email experiment](../companies/linkedin.md#a-reversal-in-an-email-experiment)

[All companies](../README.md#company-guides) · [More interview tracks](../README.md#practice-by-topic) · [Partner mock](../plans/mock.md)
