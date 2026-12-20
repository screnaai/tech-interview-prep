# Stripe interview questions and experiences

**10 reports** · [Online Assessment (OA) (2)](#round-1) · [Technical Phone Screen (7)](#round-2) · [Onsite · Multi Round (1)](#round-3)

Read the decoder and payment-state reports together. Decide which behavior must stay unchanged when a second requirement arrives.

These are summaries of selected Screna AI posts, grouped by the listed round. Dates come from each post. Counts refer to write-ups, not unique candidates or question frequency. **Practice** prompts are original. Full author notes may require sign-in.

<a name="round-1"></a>

## Online Assessment (OA)

### Decoder and second task

SWE · Oct 2026 · [Read the Stripe report](https://www.screna.ai/experience/15cb7b5b-fbb5-4dca-becb-ed795c73171e?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=stripe_15cb7b5b)

The candidate discovered late that a specification-driven decoder mattered to a subsequent problem.

**Practice** — Choose an interface the second caller could reuse.

### Incremental assessment

SWE intern · Sep 2026 · [Read the Stripe report](https://www.screna.ai/experience/748aa633-7439-49d1-ae37-e61ba6960755?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=stripe_748aa633)

Each part extended the implementation from the previous stage.

**Practice** — Which behavior would you lock down before adding features?

<a name="round-2"></a>

## Technical Phone Screen

### Payment states

SWE intern · Sep 2026 · [Read the Stripe report](https://www.screna.ai/experience/281ba8cb-f0e8-4803-be67-019626a574e2?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=stripe_281ba8cb)

The screen modeled payment creation, authorization and capture as transitions.

**Practice** — What happens when a client retries capture?

### Interactive filters

Frontend · Jul 2026 · [Read the Stripe report](https://www.screna.ai/experience/7b3a4524-a11b-401f-bb43-4d14cec7aba3?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=stripe_7b3a4524)

The candidate rendered named amounts with simultaneous name and amount filters.

**Practice** — Should a change in the filter alter the highlighted result?

### Bitmap fonts

SWE · Jul 2026 · [Read the Stripe report](https://www.screna.ai/experience/b903ed05-5f56-4001-a640-10a81e8c9521?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=stripe_b903ed05)

The task converted binary font data into a visible character grid.

**Practice** — Trace a glyph whose width differs from its height.

### Transaction monitoring

SWE · Jul 2026 · [Read the Stripe report](https://www.screna.ai/experience/9b33a720-064d-4112-8532-05a5826b00bd?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=stripe_9b33a720)

Time-ordered logs required tracking activity separately by merchant and status.

**Practice** — How do events at the window boundary affect counts?

### Campaign attribution

Data Scientist · Jul 2026 · [Read the Stripe report](https://www.screna.ai/experience/1080ce95-c5d5-4f48-ade7-80e008d217ae?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=stripe_1080ce95)

A data scientist had to express a campaign metric and two safeguards as formulas.

**Practice** — How would a one-day activity spike affect your denominator?

### Payment fees

SWE · Jul 2026 · [Read the Stripe report](https://www.screna.ai/experience/8f7b6ee6-c618-4818-8254-4e6f8d6b594b?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=stripe_8f7b6ee6)

Rates depended on payment type and status and were expressed in basis points.

**Practice** — Calculate a fractional-cent fee and specify rounding.

### Nested validation

SWE · Jul 2026 · [Read the Stripe report](https://www.screna.ai/experience/a01891c1-b2ff-46b0-8f48-1ba61a5a9ac5?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=stripe_a01891c1)

The candidate diagnosed missing errors from deeper validation calls.

**Practice** — How should an error identify the second item in a nested list?

<a name="round-3"></a>

## Onsite · Multi Round

### Refactoring and integration

SWE intern · Sep 2026 · [Read the Stripe report](https://www.screna.ai/experience/d553ad5c-10e6-4bf7-a38e-e760e2bc646c?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=stripe_d553ad5c)

The candidate had to clean up code, supply tests and discuss API interactions.

**Practice** — Which test would protect the external contract during refactoring?

---

[All Stripe interview experiences on Screna AI](https://www.screna.ai/interview-questions/stripe?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=stripe) · [Company index](../README.md#company-guides)

## Related coding drill

Before coding, write a function contract that another caller could use. Decide what happens to valid records when the final record is malformed.

**Try the original drill** → [Decode a receipt batch](../practice/receipts.md)

## Second pass

Add a second caller that selects the largest total, breaking ties alphabetically. It should call the decoder once. Check empty input and tied totals.

Use the [mock scorecard](../plans/mock.md) and record one specific change before your next attempt.

[Back to the practice index](../README.md)
