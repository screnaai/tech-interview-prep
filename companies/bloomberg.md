# Bloomberg interview questions and experiences

**5 reports** · [Technical Phone Screen (5)](#round-1)

Each entry summarizes a candidate post from Screna AI. Dates and rounds follow the source. The practice prompts are original exercises. Full author notes may require sign-in.

<a name="round-1"></a>

## Technical Phone Screen

### One substitution dictionary

Software Engineer · Jul 2026 · [Read the Bloomberg report](https://www.screna.ai/experience/80b0b0a5-8cc4-476c-b960-1fb8fe1c607c?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=bloomberg_80b0b0a5)

Index words so a lookup succeeds when exactly one character can be replaced to form a stored word.

**Practice** — Test a dictionary containing only cat, then add cot. What changes for the query cat?

### Weekday traffic pivot

Software Engineer · Jul 2026 · [Read the Bloomberg report](https://www.screna.ai/experience/e04fcc79-4276-4975-9840-3fcb633e13f6?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=bloomberg_e04fcc79)

Produce a PostgreSQL report with HTTP methods as rows and weekdays as columns for a specified month.

**Practice** — Insert two requests near midnight UTC. Which weekday should each count toward in the reporting time zone?

### Products below a limit

Software Engineer · Jul 2026 · [Read the Bloomberg report](https://www.screna.ai/experience/84db897f-2071-45ce-9533-121b55c68135?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=bloomberg_84db897f)

Count contiguous ranges of positive integers whose product stays strictly below a threshold in linear time.

**Practice** — Trace [1, 2, 1, 3] at threshold 3. Explain why each valid right endpoint contributes several ranges.

### Route with refueling

Software Engineer · Jul 2026 · [Read the Bloomberg report](https://www.screna.ai/experience/982cc87d-6c82-43df-b13d-357c6506df87?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=bloomberg_982cc87d)

Find a shortest grid route when visiting a station restores the movement budget.

**Practice** — Draw a junction reachable by two paths where only the longer arrival has enough fuel to finish.

### Object-oriented LRU

Software Engineer · Jul 2026 · [Read the Bloomberg report](https://www.screna.ai/experience/3ba26373-c1a0-4b47-88f8-73bb49876071?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=bloomberg_3ba26373)

Design a cache with least-recently-used eviction and implement its public operations.

**Practice** — Separate list manipulation from key lookup. Which invariant catches a stale node after eviction?

---

[All Bloomberg interview experiences on Screna AI](https://www.screna.ai/interview-questions/bloomberg?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=bloomberg) · [Company index](../README.md#company-guides)
