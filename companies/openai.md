# OpenAI interview questions and experiences

**10 reports from July 2026** · 8 technical phone screens · 2 onsite system design interviews

[Software engineering](#software-engineering) · [System design](#system-design) · [Frontend](#frontend) · [Machine learning](#machine-learning) · [Data science](#data-science)

Two candidates worked on persistent key-value stores. One got an encoder and had to figure out disk layout. The other had to design the encoding itself. If you are practicing this problem, ask which pieces the interviewer already provides before writing code.

These summaries cover ten public Screna AI write-ups selected from one month. Counts refer to posts. They cannot establish how often OpenAI asks a question. Each **Practice** prompt is an original exercise. Some additional author notes require a Screna account.

## Software engineering

### 1. Fixed-size storage files

Software Engineer · Senior · Technical phone screen · [Read the candidate report](https://www.screna.ai/experience/aa5c614e-c3bc-4b82-863b-da282f3143c1?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=openai_2f3143c1)

The interviewer supplied encoding helpers. The candidate had to decide how records would fit on disk and how the store would find them after a restart. They recalled spending too long on the in-memory index before settling the file layout.

**Practice** — Draw two 16-byte files. If a 9-byte record arrives with only 6 bytes left, where does it go? Show how a reader recognizes the gap.

### 2. Binary records and crash recovery

Software Engineer · Senior · Technical phone screen · [Read the candidate report](https://www.screna.ai/experience/57b0431e-f29f-4b7b-b9ca-5867844a1074?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=openai_844a1074)

Here the candidate had to invent the encoding. Any byte could occur in a key or value. The discussion moved from saving a snapshot across files to replaying changes and deciding when to compact the log.

**Practice** — Write a key containing a newline, overwrite it, then delete it. Restore the snapshot twice with the same log. Verify the key stays deleted.

### 3. Fair scheduling for data labeling

Software Engineer · Senior · Technical phone screen · [Read the candidate report](https://www.screna.ai/experience/89f6beb6-742a-4fdf-97c1-e559ae70a118?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=openai_ae70a118)

The initial schedule had to give each annotator enough work without repeating a task for that person. The follow-up checked fairness after every assignment, across task–model pairs and across models for each annotator.

**Practice** — Find a sequence that looks balanced at the end but fails after two assignments. Which counters reveal the first violation?

### 4. Expiring credits and late events

Software Engineer · Senior · Technical phone screen · [Read the candidate report](https://www.screna.ai/experience/33154dcf-270b-47ca-ae6a-f56851738de4?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=openai_51738de4)

A charge draws from the credits closest to expiry. Transactions can arrive late, so adding one earlier charge can change which credits fund a later purchase. The balance must still be correct at a requested time.

**Practice** — Two grants of 5 expire at times 6 and 12. Spend 4 at time 5. Now insert a spend of 3 at time 2. Assuming both grants started at 0, explain why the balance at time 7 changes from 5 to 3.

### 5. IPv4 iteration at the boundaries

Software Engineer · Intermediate · Technical phone screen · [Read the candidate report](https://www.screna.ai/experience/5bdf5fb0-041d-46fb-9aa4-ca5986956d93?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=openai_86956d93)

A forward iterator grew into a reverse iterator and a bounded iterator for a network prefix. The final discussion addressed the memory cost of large ranges.

**Practice** — Trace the step after 10.0.0.255. Then test a one-address range and termination at the highest address.

## System design

### 6. Memory allocation under contention

Software Engineer · Senior · Onsite system design · [Read the candidate report](https://www.screna.ai/experience/7bfe8dd7-1e7e-46fe-b764-fa71599b614f?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=openai_599b614f)

The onsite began with managing a fixed heap. The interviewer then explored fragmentation, placement policies, merging adjacent blocks and the cost of locking the allocator.

**Practice** — Free three adjacent blocks in the order left, right, middle. Draw the metadata needed to merge both neighbors on the last operation.

### 7. Video generation when a worker fails

Software Engineer · Staff · Onsite system design · [Read the candidate report](https://www.screna.ai/experience/8c8f8438-f4c3-4047-b8eb-7f85b4518945?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=openai_b4518945)

The candidate described a GPU-backed generation service. One follow-up separated a completed inference job from a failed encoding step. Another asked about a prompt that repeatedly crashed workers and what to bill the customer.

**Practice** — Design a job record that lets a new worker resume encoding. Which durable artifact proves that inference succeeded?

## Frontend

### 8. Streaming chat and stale updates

Frontend Engineer · Senior · Technical phone screen · [Read the candidate report](https://www.screna.ai/experience/fa90fda2-50f2-483f-b38e-b4668054d004?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=openai_8054d004)

A small chat component grew into a discussion of interrupted responses, rendering frequency, scroll position and screen readers. The candidate singled out the state model as an early stumbling block.

**Practice** — Start request A, stop it, then start B. Deliver one late chunk from A. Write down the expected text and loading state for both messages.

## Machine learning

### 9. Version search with a limited API budget

Machine Learning Engineer · Senior · Technical phone screen · [Read the candidate report](https://www.screna.ai/experience/afa6ba58-8145-4a01-bb1c-4b8b7cbbe682?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=openai_7cbbe682)

The candidate first had to compare padded version numbers. Later, support could disappear and return across releases, and the interviewer limited API calls. The new task depended on guarantees about when support would recur.

**Practice** — Try the support sequence false, true, false, false, true. Show which half a standard binary search might discard. What extra guarantee would justify skipping a group?

## Data science

### 10. SQL conversion rates and cohort selection

Data Scientist · Senior · Technical phone screen · [Read the candidate report](https://www.screna.ai/experience/24bdd643-ecf2-4a84-94f3-e25fbdc2d291?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=openai_bdc2d291)

The candidate measured paid conversion over 60 days from first exposure, excluding existing payers. A follow-up narrowed the population to people who started a trial. A final query checked event order and duplicate records.

**Practice** — Of 100 eligible users assigned to trial, 40 start and 12 pay, all of them starters. Explain why 12% and 30% can both be right and why they answer different questions.

---

[Browse OpenAI interview experiences on Screna AI](https://www.screna.ai/interview-questions/openai?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=openai_guide) · [Run a partner mock](../plans/mock.md) · [Back to all companies](../README.md)
