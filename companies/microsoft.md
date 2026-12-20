# Microsoft interview questions and experiences

**8 reports** · [Onsite - Multi Round (3)](#round-1) · [Online Assessment (OA) (2)](#round-2) · [Technical Phone Screen (2)](#round-3) · [Onsite - System Design / Architecture (1)](#round-4)

These summaries follow the round and date listed on each Screna AI post. Counts refer to write-ups. A candidate may describe several rounds. Each **Practice** prompt is an original exercise. Full author notes may require sign-in.

<a name="round-1"></a>

## Onsite - Multi Round

### Cloning linked structures

Software Engineer · Sep 2026 · [Read the Microsoft report](https://www.screna.ai/experience/c43aa6cd-a9dc-4d22-8f37-91795d4cdf1c?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=microsoft_c43aa6cd)

An entry-level loop paired a list-copy problem involving cross-links with a discussion of identity and access rights.

**Practice** — How do you verify that copied pointers never lead back to original nodes?

### Reliability under scale

Software Engineer · Jul 2026 · [Read the Microsoft report](https://www.screna.ai/experience/4b6ad082-9116-494f-b179-c8aba9a852d4?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=microsoft_4b6ad082)

A senior loop covered resilient architecture and how an algorithm would behave as demand grew.

**Practice** — If one dependency slows down tenfold, which queue fills first?

### Owning an ML project

Data Scientist · Jul 2026 · [Read the Microsoft report](https://www.screna.ai/experience/37897a2f-e014-4b1d-92b1-c0e1d7472d61?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=microsoft_37897a2f)

The candidate connected model development to a business KPI and explained how stakeholders agreed on success.

**Practice** — What would you investigate if offline accuracy rose while customer outcomes fell?

<a name="round-2"></a>

## Online Assessment (OA)

### Choosing a data structure

Software Engineer Intern · Sep 2026 · [Read the Microsoft report](https://www.screna.ai/experience/480c6200-213d-45db-9f14-8c94da3571c1?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=microsoft_480c6200)

An intern finished one OA task but lost time selecting a data structure for the second. The post omits the exact problem statement.

**Practice** — List the three most frequent operations before picking a container.

### Prefix sums and greedy choices

New Grad Software Engineer · Aug 2026 · [Read the Microsoft report](https://www.screna.ai/experience/742500b4-8acd-48d5-8ee8-5c2fdd1da8e6?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=microsoft_742500b4)

A new graduate described one cumulative-sum task and a second array problem constrained by minimum and maximum values.

**Practice** — Construct a four-element counterexample to a greedy rule before trusting it.

<a name="round-3"></a>

## Technical Phone Screen

### Email delivery SQL

Data Scientist · Jul 2026 · [Read the Microsoft report](https://www.screna.ai/experience/d5afacb0-bc77-498f-83e8-76916a211e1a?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=microsoft_d5afacb0)

The query measured timely delivery by provider and domain. Multiple delivery events could match one email, and spam events needed separate handling.

**Practice** — One email has two deliveries and another has none. How many messages should enter the denominator?

### Reviewing an AI-generated URL shortener

Software Engineer · Jul 2026 · [Read the Microsoft report](https://www.screna.ai/experience/e132f9fb-4c28-4c1c-b69d-b57d438232cf?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=microsoft_e132f9fb)

The interviewer supplied an in-memory implementation. The candidate traced errors in both link creation and lookup, then discussed reproducible tests.

**Practice** — Force the generator to return the same short code twice. Which original mapping must survive?

<a name="round-4"></a>

## Onsite - System Design / Architecture

### Unstable predictions

Product Manager · Jul 2026 · [Read the Microsoft report](https://www.screna.ai/experience/436aef17-d2aa-4ef6-9c00-9dc958c8526b?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=microsoft_436aef17)

A product manager faced a time-series pipeline with deteriorating performance and had to locate the source of the change.

**Practice** — Which checks would distinguish late-arriving data from genuine model drift?

---

[All Microsoft interview experiences on Screna AI](https://www.screna.ai/interview-questions/microsoft?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=microsoft) · [Company index](../README.md#company-guides)
