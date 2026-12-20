# Anthropic interview questions and experiences

**10 reports** · [Online Assessment (OA) (1)](#round-1) · [Onsite · System Design / Architecture (4)](#round-2) · [Technical Phone Screen (4)](#round-3) · [Onsite · Coding / Algorithms (1)](#round-4)

Compare the two crawler interviews. One asks how to run a service across sites. The other asks you to implement discovery from a seed. Decide whether to draw a system or start with a queue.

These are summaries of selected Screna AI posts, grouped by the listed round. Dates come from each post. Counts refer to write-ups, not unique candidates or question frequency. **Practice** prompts are original. Full author notes may require sign-in.

<a name="round-1"></a>

## Online Assessment (OA)

### Progressive CodeSignal OA

SWE · Sep 2026 · [Read the Anthropic report](https://www.screna.ai/experience/3b71b269-d748-4065-8266-d8a71b2d6cf6?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=anthropic_3b71b269)

The candidate reported 580/600 on a 90-minute assessment and a rejection. Each stage extended the same in-memory system.

**Practice** — Which earlier tests would you rerun after adding a new command?

<a name="round-2"></a>

## Onsite · System Design / Architecture

### Crawler architecture

SWE · Jul 2026 · [Read the Anthropic report](https://www.screna.ai/experience/ae8a0e0b-365c-4dc0-84da-1cf17ef264ef?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=anthropic_ae8a0e0b)

The design round covered discovering and downloading pages across many sites.

**Practice** — Sketch how a slow host affects the rest of the queue.

### Bounded buffer

SWE · Jul 2026 · [Read the Anthropic report](https://www.screna.ai/experience/7038494e-e01b-4cef-872d-6408f91d31d7?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=anthropic_7038494e)

Producers and consumers shared a fixed number of slots across threads.

**Practice** — Show what happens when two producers wake for one free slot.

### Project deep dive

SWE · Jul 2026 · [Read the Anthropic report](https://www.screna.ai/experience/e7a752a7-51f2-4de7-90d4-354b7daa7a86?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=anthropic_e7a752a7)

One project occupied most of the conversation, from the initial problem to decisions the candidate made.

**Practice** — Name one rejected design and the metric behind that choice.

### High-volume network service

SWE · Jul 2026 · [Read the Anthropic report](https://www.screna.ai/experience/f704ccfc-1db9-4b91-ad96-af84a5ae5aaf?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=anthropic_f704ccfc)

The interviewer moved from traffic estimates to storage, scaling and failure handling.

**Practice** — Estimate concurrent connections if the average session doubles.

<a name="round-3"></a>

## Technical Phone Screen

### Unique characters

SWE · Jul 2026 · [Read the Anthropic report](https://www.screna.ai/experience/bc74ef29-987d-4252-9fcb-a7c372ef6612?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=anthropic_bc74ef29)

Choose strings whose combined characters never repeat and maximize total length.

**Practice** — What happens when a single string already contains duplicates?

### Binary classifier

SWE · Jul 2026 · [Read the Anthropic report](https://www.screna.ai/experience/c35509f1-10ed-4cd9-8536-f274ca40c8d4?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=anthropic_c35509f1)

The interviewer asked for a small neural network implemented from first principles.

**Practice** — Check one backward pass against a numerical gradient.

### Banking simulator

SWE · Jul 2026 · [Read the Anthropic report](https://www.screna.ai/experience/5f8286ae-1152-4605-81d0-fa12c16c67f4?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=anthropic_5f8286ae)

Account operations expanded to expiring transfers, rankings and account mergers.

**Practice** — Who owns a pending transfer after two accounts merge?

### Crawler implementation

SWE · Jul 2026 · [Read the Anthropic report](https://www.screna.ai/experience/9080b1d7-e75d-4fcc-bd4f-b6d37dddb71b?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=anthropic_9080b1d7)

Starting with one URL, the candidate had to implement discovery in code.

**Practice** — Draw a cycle and decide when a URL becomes visited.

<a name="round-4"></a>

## Onsite · Coding / Algorithms

### Stack samples

SWE · Jul 2026 · [Read the Anthropic report](https://www.screna.ai/experience/20aec98f-20f1-42bd-8be4-efcef0d632db?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=anthropic_20aec98f)

The candidate reconstructed function entry and exit events from sampled stacks.

**Practice** — Trace A → A,A → A. Which frame exits?

---

[All Anthropic interview experiences on Screna AI](https://www.screna.ai/interview-questions/anthropic?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=anthropic) · [Company index](../README.md#company-guides)
