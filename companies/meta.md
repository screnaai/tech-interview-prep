# Meta interview questions and experiences

**20 reports** · [Onsite · System Design / Architecture (4)](#round-1) · [Technical Phone Screen (14)](#round-2) · [Onsite · Behavioral / Leadership (2)](#round-3)

For data science, compare network spillovers with the CTR question. The first asks who affects whom, while the second asks what baseline would make a number meaningful.

These are summaries of selected Screna AI posts, grouped by the listed round. Dates come from each post. Counts refer to write-ups, not unique candidates or question frequency. **Practice** prompts are original. Full author notes may require sign-in.

<a name="round-1"></a>

## Onsite · System Design / Architecture

### Infrastructure deep dive

SWE · Jul 2026 · [Read the Meta report](https://www.screna.ai/experience/945768bf-9475-4f7a-98b5-88354141880b?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=meta_945768bf)

The interviewer asked how stakeholders, constraints and success criteria shaped a major infrastructure project.

**Practice** — Which metric changed because of your architecture?

### Top-K API

SWE · Jul 2026 · [Read the Meta report](https://www.screna.ai/experience/e97d0082-59c1-4307-9a91-ca70514b32cc?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=meta_e97d0082)

A frequency endpoint led to questions about validation, request limits and failure responses.

**Practice** — What should happen if k exceeds the number of distinct items?

### Weighted selection

SWE · Jul 2026 · [Read the Meta report](https://www.screna.ai/experience/46c38e18-087b-4875-9b58-cc6e53318340?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=meta_46c38e18)

The target selection probability depended on each index’s weight.

**Practice** — Show which random draws select the zero-weight item in [1,0,2].

### Continuous crawling

SWE · Jul 2026 · [Read the Meta report](https://www.screna.ai/experience/b60286ca-8485-4a9c-9296-934a89b8dcd5?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=meta_b60286ca)

The service had to discover pages at scale without repeatedly processing identical URLs.

**Practice** — How do you distinguish a duplicate link from a scheduled refresh?

<a name="round-2"></a>

## Technical Phone Screen

### Social spillovers

Data Scientist · Jul 2026 · [Read the Meta report](https://www.screna.ai/experience/28490b03-1181-4236-b8e2-26eacc5d3d88?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=meta_28490b03)

A data scientist had to separate a feature’s direct effects from effects on connected users.

**Practice** — What happens when friends land in different experiment groups?

### Parent pointers

SWE · Jul 2026 · [Read the Meta report](https://www.screna.ai/experience/f3eadc4d-3677-416c-9c01-b1f355741957?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=meta_f3eadc4d)

The candidate used parent links to find a shared ancestor and analyzed resource use.

**Practice** — Compare aligning depths with storing the first ancestor chain.

### Closed intervals

SWE · Jul 2026 · [Read the Meta report](https://www.screna.ai/experience/83676819-26ec-4ceb-963e-940af7639bd8?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=meta_83676819)

Intervals that touched at an endpoint had to merge in sorted output.

**Practice** — Compare [1,2] and [2,3] under half-open semantics.

### Peak call participation

Data Scientist · Jul 2026 · [Read the Meta report](https://www.screna.ai/experience/2ca506d3-cccc-4ff3-9f82-69cc2675bc1d?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=meta_2ca506d3)

The query needed overlapping attendance intervals and exclusions for ineligible accounts.

**Practice** — How do you handle a departure and arrival at the same time?

### Interpreting CTR

Data Scientist · Jul 2026 · [Read the Meta report](https://www.screna.ai/experience/e5e2deb0-99f4-4117-85bf-6e62b9607e1b?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=meta_e5e2deb0)

Leadership wanted to know whether a 4.2% click rate was good. The candidate had to define a statistical comparison.

**Practice** — What denominator and historical baseline are missing?

### Tree coordinates

SWE · Jul 2026 · [Read the Meta report](https://www.screna.ai/experience/b210264c-4f31-469b-b12b-5b193ccbee1a?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=meta_b210264c)

The screen placed nodes into columns and rows for ordered traversal.

**Practice** — How would you order two nodes at the same position?

### Selection and grouping

SWE · Jul 2026 · [Read the Meta report](https://www.screna.ai/experience/d3200ceb-9534-44f8-b685-058bf8798f20?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=meta_d3200ceb)

The candidate worked on rank selection and grouping strings by uniform alphabet shifts.

**Practice** — Which signature groups az with ba?

### Advertising SQL

Data Scientist · Jul 2026 · [Read the Meta report](https://www.screna.ai/experience/6100488c-3c9b-4d6d-b9e6-1088c2a44102?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=meta_6100488c)

One query grouped revenue by source and date. Another ranked countries by their active advertiser counts.

**Practice** — What should a missing date look like in the output?

### Capacity redistribution

Data engineering · Jul 2026 · [Read the Meta report](https://www.screna.ai/experience/2c6fd2ff-85e5-473b-82d4-a07d470865c1?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=meta_2c6fd2ff)

The candidate mapped closed sites to destinations while preserving baseline capacity.

**Practice** — What if two closures redirect to the same destination?

### Subtree averages

SWE · Jul 2026 · [Read the Meta report](https://www.screna.ai/experience/cdca12f0-ff04-4d99-a900-8fc268855dbd?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=meta_cdca12f0)

Every node had to match the integer average of its own subtree.

**Practice** — Which two totals should a recursive call return?

### Palindromes

SWE · Jul 2026 · [Read the Meta report](https://www.screna.ai/experience/aaaddd98-e4b7-489a-9a4f-6c294e6052c9?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=meta_aaaddd98)

The candidate counted substrings by expanding around both kinds of centers.

**Practice** — List the six occurrences in aaa, including repeated values.

### Seller activity

Data Scientist · Jul 2026 · [Read the Meta report](https://www.screna.ai/experience/63ffb40c-fd9b-4f90-8f78-1c5062b13ee5?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=meta_63ffb40c)

The query aggregated product interactions before applying seller-level criteria.

**Practice** — Can duplicate product dimension rows change the answer?

### Advertiser cohorts

Data Scientist · Jul 2026 · [Read the Meta report](https://www.screna.ai/experience/d7da5397-0454-4ec8-a658-2a309b760618?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=meta_d7da5397)

A prior-year spending threshold defined a cohort whose share of next-year spend was requested.

**Practice** — Which filter must stay out of the denominator?

### Tree diameter

SWE · Jul 2026 · [Read the Meta report](https://www.screna.ai/experience/20737c7f-f56f-406e-8e79-6a3a6362ba12?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=meta_20737c7f)

A traversal problem was paired with a longest path measured in nodes.

**Practice** — What should a one-node tree return?

<a name="round-3"></a>

## Onsite · Behavioral / Leadership

### ML project ownership

Machine Learning Engineer · Jul 2026 · [Read the Meta report](https://www.screna.ai/experience/1b16ec3b-0f05-4bba-b610-e72f8cc36cbb?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=meta_1b16ec3b)

The interviewer explored a favorite project, difficult collaboration and deadline pressure.

**Practice** — What did you cut to meet the deadline?

### Backing a colleague’s plan

SWE · Jul 2026 · [Read the Meta report](https://www.screna.ai/experience/f3397a1d-c438-455d-abf5-f1b27d5641df?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=meta_f3397a1d)

The candidate explained why they adopted a teammate’s proposal after initially disagreeing.

**Practice** — What did you do after the decision to help it succeed?

---

[All Meta interview experiences on Screna AI](https://www.screna.ai/interview-questions/meta?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=meta) · [Company index](../README.md#company-guides)
