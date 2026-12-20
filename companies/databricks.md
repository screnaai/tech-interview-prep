# Databricks interview questions and experiences

**10 reports** · [Technical Phone Screen (4)](#round-1) · [Onsite · System Design / Architecture (5)](#round-2) · [Recruiter / HR Screen (1)](#round-3)

Compare the queue and snapshot entries. For each, write down what a reader is allowed to see while another thread writes.

These are summaries of selected Screna AI posts, grouped by the listed round. Dates come from each post. Counts refer to write-ups, not unique candidates or question frequency. **Practice** prompts are original. Full author notes may require sign-in.

<a name="round-1"></a>

## Technical Phone Screen

### First anagram match

Backend Engineer · Jul 2026 · [Read the Databricks report](https://www.screna.ai/experience/6f3f0290-ccdf-405e-9db1-3f6894a82450?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=databricks_6f3f0290)

A substring search gained a large-input constraint.

**Practice** — Keep a count of mismatched characters as the window slides.

### Streaming integer compression

SWE · Jul 2026 · [Read the Databricks report](https://www.screna.ai/experience/f4800a65-9b07-4439-8ad5-c925606798fa?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=databricks_f4800a65)

An encoder chose between storing repeated runs and packing variable values into bits.

**Practice** — How do you flush a short final run?

### Classifier evaluation

Data Scientist · Jul 2026 · [Read the Databricks report](https://www.screna.ai/experience/ca2c175f-d2e8-4e0c-a997-39f0b5a2e30d?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=databricks_ca2c175f)

The candidate compared ROC and precision-recall curves under class imbalance.

**Practice** — Hold recall fixed and reduce prevalence. What happens to precision?

### Transit routing

SWE · Jul 2026 · [Read the Databricks report](https://www.screna.ai/experience/2b14f2a8-a8fc-4004-a0db-d1a943589036?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=databricks_2b14f2a8)

A transit graph had costs or times on its edges. The candidate had to justify a route algorithm.

**Practice** — Give an example where fewest stops takes longer.

<a name="round-2"></a>

## Onsite · System Design / Architecture

### Snapshot set

SWE · Jul 2026 · [Read the Databricks report](https://www.screna.ai/experience/195f3cfa-850c-45a4-ba83-c07d7cb3c42b?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=databricks_195f3cfa)

The set supported mutation and access to prior snapshots.

**Practice** — Trace removal and reinsertion across three snapshots.

### Concurrent counters

SWE · Jul 2026 · [Read the Databricks report](https://www.screna.ai/experience/2c1b1ea9-1504-4ff7-b246-bc6f3ace1945?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=databricks_2c1b1ea9)

The interviewer combined a key-value service and a hit counter under concurrent access.

**Practice** — Identify which updates must appear atomic.

### Distributed files

SWE · Jul 2026 · [Read the Databricks report](https://www.screna.ai/experience/8abd1d4a-6c69-4fcf-a6c2-263791fc3255?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=databricks_8abd1d4a)

The discussion began with basic file operations and their distributed implementation.

**Practice** — Which metadata must change together on rename?

### Measuring throughput

SWE · Jul 2026 · [Read the Databricks report](https://www.screna.ai/experience/b48ddf10-8098-402d-88a4-f965a17b41cc?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=databricks_b48ddf10)

The interviewer added queries-per-second measurement to an in-memory store.

**Practice** — Compare fixed time buckets with a sliding interval during a burst.

### Producer-consumer queue

SWE · Jul 2026 · [Read the Databricks report](https://www.screna.ai/experience/0b8c5643-b593-4254-a524-819d21bcead0?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=databricks_0b8c5643)

Multiple writers shared a bounded queue with readers.

**Practice** — Explain why a waiting worker should recheck the queue after waking.

<a name="round-3"></a>

## Recruiter / HR Screen

### Recruiter screen

SWE · Jul 2026 · [Read the Databricks report](https://www.screna.ai/experience/345d25a5-c5e5-4e40-bdb9-619c3064f09f?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=databricks_345d25a5)

The conversation covered relevant roles and technical background.

**Practice** — Prepare a 60-second account of the most relevant system you owned.

---

[All Databricks interview experiences on Screna AI](https://www.screna.ai/interview-questions/databricks?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=databricks) · [Company index](../README.md#company-guides)
