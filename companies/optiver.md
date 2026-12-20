# Optiver interview questions and experiences

**5 reports** · [Onsite - System Design / Architecture (2)](#round-1) · [Technical Phone Screen (3)](#round-2)

Each entry summarizes a candidate post from Screna AI. Dates and rounds follow the source. The practice prompts are original exercises. Full author notes may require sign-in.

<a name="round-1"></a>

## Onsite - System Design / Architecture

### Queue implementation choices

Software Engineer · Jul 2026 · [Read the Optiver report](https://www.screna.ai/experience/57d9b656-a0d7-44b7-8103-28d00b99a910?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=optiver_57d9b656)

Compare storage layouts for a common queue interface, including linked nodes, arrays and two stacks.

**Practice** — Trace a burst of 1,000 inserts followed by one removal. Compare worst-case latency and memory use.

### News subscriptions

Software Engineer · Jul 2026 · [Read the Optiver report](https://www.screna.ai/experience/ddf562ea-5829-4b0d-99ed-3c8add8f34be?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=optiver_ddf562ea)

Design a topic delivery service with mutable subscriptions, filtering and rate limits.

**Practice** — Two subscriptions match the same item. Specify how retries and duplicate matches consume a delivery quota.

<a name="round-2"></a>

## Technical Phone Screen

### Tree validation order

Software Engineer · Jul 2026 · [Read the Optiver report](https://www.screna.ai/experience/a91a5410-a202-4324-8eb1-43328d184224?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=optiver_a91a5410)

Parse parent-child pairs and return a tree expression or the highest-priority validation error.

**Practice** — Create an input with a duplicate edge and a cycle. Make error selection independent of input order.

### Mean reversion backtest

Software Engineer · Jul 2026 · [Read the Optiver report](https://www.screna.ai/experience/92a82467-c95f-429f-ac4a-75625563aa22?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=optiver_92a82467)

Design a minute-level trading simulation that accounts for costs, execution and risk limits.

**Practice** — Delay execution by one bar and double the assumed slippage. Which parts of your results move most?

### Circular buffer

Software Engineer · Jul 2026 · [Read the Optiver report](https://www.screna.ai/experience/046f7acd-5538-43be-bac3-6c6e1db6deb9?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=optiver_046f7acd)

Implement a bounded queue with constant-time operations and explicit full and empty checks.

**Practice** — Use capacity three. Fill it, remove two items and add two more. Verify front and rear after wraparound.

---

[All Optiver interview experiences on Screna AI](https://www.screna.ai/interview-questions/optiver?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=optiver) · [Company index](../README.md#company-guides)
