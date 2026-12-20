# Citadel interview questions and experiences

**4 reports** · [Technical Phone Screen (3)](#round-1) · [Onsite - System Design / Architecture (1)](#round-2)

Each entry summarizes a candidate post from Screna AI. Dates and rounds follow the source. The practice prompts are original exercises. Full author notes may require sign-in.

<a name="round-1"></a>

## Technical Phone Screen

### Streaming least squares

Data Scientist · Jul 2026 · [Read the Citadel report](https://www.screna.ai/experience/1901ae0f-1d99-426f-952a-b781915341dd?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=citadel_1901ae0f)

Compute regression coefficients and standard errors from batches when the full dataset exceeds memory.

**Practice** — List the running totals needed for residual variance. What happens if even the feature cross-product matrix exceeds RAM?

### Regression assumptions

Data Scientist · Jul 2026 · [Read the Citadel report](https://www.screna.ai/experience/af3101c9-e637-4baf-a960-3644a56e0065?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=citadel_af3101c9)

Explain the assumptions behind ordinary least squares and what each contributes.

**Practice** — Give an example with unequal error variance. Which conclusions about slopes and uncertainty still hold?

### Four alternating segments

Software Engineer · Jul 2026 · [Read the Citadel report](https://www.screna.ai/experience/713fb783-42cf-4845-bcdc-53f62941711e?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=citadel_713fb783)

Choose three boundaries to maximize a sum of four consecutive segments with alternating signs.

**Practice** — Fix the middle boundary. Which prefix extrema let you choose the other two cuts independently?

<a name="round-2"></a>

## Onsite - System Design / Architecture

### Queue delivery guarantees

Software Engineer · Jul 2026 · [Read the Citadel report](https://www.screna.ai/experience/18014f1c-f12d-4e08-8af9-9e6765438a67?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=citadel_18014f1c)

Discuss how queues absorb spikes and how delivery semantics affect consumers.

**Practice** — A worker writes a result and crashes before acknowledging the message. Sketch a retry that preserves one visible result.

---

[All Citadel interview experiences on Screna AI](https://www.screna.ai/interview-questions/citadel?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=citadel) · [Company index](../README.md#company-guides)
