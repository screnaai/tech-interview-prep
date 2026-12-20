# Netflix interview questions and experiences

**10 reports** · [Technical Phone Screen (5)](#round-1) · [Hiring Manager Screen (1)](#round-2) · [Onsite - System Design / Architecture (3)](#round-3) · [Onsite - Behavioral / Leadership (1)](#round-4)

These summaries follow the round and date listed on each Screna AI post. Counts refer to write-ups. A candidate may describe several rounds. Each **Practice** prompt is an original exercise. Full author notes may require sign-in.

<a name="round-1"></a>

## Technical Phone Screen

### Rolling ad frequency

Data Scientist · Jul 2026 · [Read the Netflix report](https://www.screna.ai/experience/6b52a410-838a-4985-9d73-97ffd4b1b6b3?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=netflix_6b52a410)

The SQL screen asked how many viewers were at or near a campaign limit over a moving seven-day period.

**Practice** — Freeze the evaluation time. Does an impression exactly seven days earlier count?

### Subtree totals

Software Engineer · Jul 2026 · [Read the Netflix report](https://www.screna.ai/experience/41d4b680-534d-4dfc-96c0-206819a2c3ee?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=netflix_41d4b680)

A tree was supplied as undirected edges. The candidate had to compute all rooted subtree totals in linear time.

**Practice** — When does a child have enough information to report a total to its parent?

### Historical key lookups

Software Engineer · Jul 2026 · [Read the Netflix report](https://www.screna.ai/experience/4aa9df45-9807-4f47-a5a8-9793ec6ced63?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=netflix_4aa9df45)

A query needed the most recent value available at a given time. Writing again at the same timestamp changed the expected result.

**Practice** — Write A at 4, B at 9 and C at 9. Trace reads at 3, 8 and 9.

### React video playlist

Frontend Engineer · Jul 2026 · [Read the Netflix report](https://www.screna.ai/experience/3af53f60-9614-416d-8017-2847df9ee25a?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=netflix_3af53f60)

The component had to coordinate thumbnails and playback so only one video played at once.

**Practice** — What happens if playback for A starts after the viewer has already clicked B?

### Parallel task timing

Software Engineer · Jul 2026 · [Read the Netflix report](https://www.screna.ai/experience/876e8c6a-8bb0-4b78-bbe5-d54c8d594d7d?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=netflix_876e8c6a)

The candidate had to account for both dependencies and varying task durations when predicting completion times.

**Practice** — Two independent prerequisites take 3 and 8 minutes. Their successor takes 2. Explain why the total is 10 with unlimited workers.

<a name="round-2"></a>

## Hiring Manager Screen

### Technical ownership

Data Scientist · Jul 2026 · [Read the Netflix report](https://www.screna.ai/experience/1b63b916-d262-46f5-bf02-5f71d3c4e845?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=netflix_1b63b916)

The manager asked a data scientist to defend a project’s direction, trade-offs and success criteria.

**Practice** — Which decision would you reverse if the team had half its original budget?

<a name="round-3"></a>

## Onsite - System Design / Architecture

### Ad order modeling

Software Engineer · Jul 2026 · [Read the Netflix report](https://www.screna.ai/experience/75600009-0c4f-406f-85eb-3ab35859d0e6?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=netflix_75600009)

The candidate modeled a directly sold order across advertisers, agencies and individual line items.

**Practice** — Where should a budget revision live if reporting must preserve yesterday’s numbers?

### Directory backup

Software Engineer · Jul 2026 · [Read the Netflix report](https://www.screna.ai/experience/4e7343a9-3ab0-4367-9220-b9603be174a8?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=netflix_4e7343a9)

The design involved copying a directory hierarchy to another storage system while retaining its structure.

**Practice** — How do you resume a partially transferred file if the source changed during the outage?

### Publisher rules

Software Engineer · Jul 2026 · [Read the Netflix report](https://www.screna.ai/experience/8596e538-1c9c-4ef6-9666-76cf7ae1decd?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=netflix_8596e538)

An advertising service needed to apply inherited configuration across publisher inventory.

**Practice** — If a child overrides a parent setting, what should deleting the override do?

<a name="round-4"></a>

## Onsite - Behavioral / Leadership

### Company culture discussion

Software Engineer · Jul 2026 · [Read the Netflix report](https://www.screna.ai/experience/fba3aef8-2548-4ffb-a370-c4652a83424d?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=netflix_fba3aef8)

The interviewer used Netflix’s culture memo as a starting point for a conversation about working style.

**Practice** — Pick one principle that was difficult to follow and describe the trade-off.

---

[All Netflix interview experiences on Screna AI](https://www.screna.ai/interview-questions/netflix?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=netflix) · [Company index](../README.md#company-guides)
