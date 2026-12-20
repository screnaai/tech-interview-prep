# Google interview questions and experiences

**20 reports** · [Onsite · Multi Round (6)](#round-1) · [Technical Phone Screen (11)](#round-2) · [Onsite · System Design / Architecture (1)](#round-3) · [Hiring Manager Screen (1)](#round-4) · [Onsite · Coding / Algorithms (1)](#round-5)

Start with the FDE entry if you have an agent design round. For a coding interview, compare the movement rules in the graph screen with the two searches in the matrix problem.

These are summaries of selected Screna AI posts, grouped by the listed round. Dates come from each post. Counts refer to write-ups, not unique candidates or question frequency. **Practice** prompts are original. Full author notes may require sign-in.

<a name="round-1"></a>

## Onsite · Multi Round

### Blank-page object design

SWE · Nov 2026 · [Read the Google report](https://www.screna.ai/experience/17d210ee-043b-469c-b9dc-db1de644265c?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=google_17d210ee)

The candidate defined the object model from scratch and encountered a separate matrix search with two BFS traversals.

**Practice** — What is the smallest public interface that would support a second use case?

### Multi-part graph search

SWE · Nov 2026 · [Read the Google report](https://www.screna.ai/experience/69b57ddc-261e-4e74-8adb-1fdadc3de574?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=google_69b57ddc)

An optional extension came after the initial traversal. The candidate struggled to finish the optimal approach in person.

**Practice** — State the runtime of your first pass before attempting the extension.

### Optimization under time pressure

SWE · Oct 2026 · [Read the Google report](https://www.screna.ai/experience/3265d31c-bcc0-4877-935e-543bd6ffe445?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=google_3265d31c)

A working implementation was followed by a request to improve it during a mixed technical loop.

**Practice** — Identify one repeated computation and bound the cost of caching it.

### Reducing two cases to one

SWE intern · Oct 2026 · [Read the Google report](https://www.screna.ai/experience/fffa047f-73a3-4338-adfe-0200ef58cf6f?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=google_fffa047f)

The harder of two conditions could be transformed into the simpler case.

**Practice** — Which input would disprove your proposed reduction?

### Duplicates and a logic bug

SWE intern · Sep 2026 · [Read the Google report](https://www.screna.ai/experience/728d8c73-b8a6-4485-8e8b-333f18c7df38?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=google_728d8c73)

The first round involved duplicate detection. The candidate needed a hint on a later logic problem.

**Practice** — How would you test an item that occurs three times?

### Video platform problem

SWE intern · Sep 2026 · [Read the Google report](https://www.screna.ai/experience/991938cd-ae22-4029-8184-71aec64516f2?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=google_991938cd)

The candidate noticed midway through a coding round that the interviewer had a different interpretation.

**Practice** — Ask for one example where the two interpretations disagree.

<a name="round-2"></a>

## Technical Phone Screen

### Movement rules

SWE · Nov 2026 · [Read the Google report](https://www.screna.ai/experience/d801964f-8c6e-4298-a7bf-2e90d18f9f2f?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=google_d801964f)

Node power restricted which edges a path could use. A standard undirected traversal needed extra checks.

**Practice** — Can you reach a neighbor and still be unable to return?

### Hash map and heap

SWE intern · Nov 2026 · [Read the Google report](https://www.screna.ai/experience/41873e96-5896-4e45-a349-42b4ec1097e7?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=google_41873e96)

A working combination of two data structures led to a request for better runtime.

**Practice** — Which operation dominates when almost every key is distinct?

### Two-dimensional DP

SWE intern · Oct 2026 · [Read the Google report](https://www.screna.ai/experience/b66d849c-e25c-4311-906b-03da22f7d670?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=google_b66d849c)

The interviewer expected an optimal recurrence and an explanation of why it worked.

**Practice** — Which entries do you still need after completing one row?

### Combinatorial reasoning

SWE intern · Oct 2026 · [Read the Google report](https://www.screna.ai/experience/540dbfec-36a7-4043-a099-a94505b1aced?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=google_540dbfec)

The screen featured a counting problem the candidate found unfamiliar. The precise prompt was omitted.

**Practice** — Enumerate all cases for size three before guessing a formula.

### Missing substring

SWE · Oct 2026 · [Read the Google report](https://www.screna.ai/experience/18bbcf3b-5d2d-4c92-86ae-73ea04c1c9db?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=google_18bbcf3b)

The candidate searched for the shortest absent substring length in a 4 GB file.

**Practice** — How would the alphabet size change the memory budget?

### Intern graph round

SWE intern · Oct 2026 · [Read the Google report](https://www.screna.ai/experience/d7db0882-6ae5-4b39-a5df-e1eceaccd04e?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=google_d7db0882)

The second interview was a difficult graph problem. The candidate shared the experience without the exact graph rules.

**Practice** — If stuck, describe the state and a valid transition before writing more code.

### Returning candidate

SWE · Oct 2026 · [Read the Google report](https://www.screna.ai/experience/15bccfcc-3fb3-46c6-8b42-a9c2806a0e65?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=google_15bccfcc)

The candidate reported stronger behavioral answers than coding in a round that required improving on brute force.

**Practice** — Can you explain your bottleneck to a partner in one minute?

### Intern object design

SWE intern · Oct 2026 · [Read the Google report](https://www.screna.ai/experience/ad54166f-dc06-4a46-b781-7c3dd7cce12d?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=google_ad54166f)

Three follow-ups stretched a data structure design. A small unresolved bug remained at the end.

**Practice** — Keep one tiny regression case that runs after every change.

### Explaining a solution

SWE · Sep 2026 · [Read the Google report](https://www.screna.ai/experience/53572424-7eb8-4322-acba-a18a84f8fd43?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=google_53572424)

The candidate described a difficult interaction while discussing an algorithm with little interviewer engagement.

**Practice** — What one question would confirm that your assumptions match?

### Code review

SWE intern · Sep 2026 · [Read the Google report](https://www.screna.ai/experience/5d622e84-f88a-4bfa-8f7a-6206bfcb0053?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=google_5d622e84)

The candidate faced additional scrutiny during review of a relatively straightforward intern solution.

**Practice** — Which line relies on an unstated assumption?

### Prove before coding

SWE · Sep 2026 · [Read the Google report](https://www.screna.ai/experience/01d18414-703a-45d3-9e0a-b806f6a188b0?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=google_01d18414)

A mathematical constraint had to be established before implementing an efficient algorithm.

**Practice** — Write down the claim and try to break it with a boundary case.

<a name="round-3"></a>

## Onsite · System Design / Architecture

### FDE agent design

FDE · Oct 2026 · [Read the Google report](https://www.screna.ai/experience/74bc85d8-3fe8-47bb-bf10-f5a608a9a74b?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=google_74bc85d8)

The candidate chose customer support from three design options. The discussion covered security and evaluation, then moved to a mobile client.

**Practice** — What should a phone display when the server may have completed a request?

<a name="round-4"></a>

## Hiring Manager Screen

### Team matching

SWE · Sep 2026 · [Read the Google report](https://www.screna.ai/experience/95b65839-ac3a-41af-bef8-23a1d8d7dd37?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=google_95b65839)

A manager discussed the candidate’s experience. The post described a two-week wait after the conversation.

**Practice** — Which project best demonstrates the team’s likely needs?

<a name="round-5"></a>

## Onsite · Coding / Algorithms

### Time management

SWE · Sep 2026 · [Read the Google report](https://www.screna.ai/experience/778bcb4c-7b21-4ad9-aad3-d16f01f30cbf?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=google_778bcb4c)

After an assessment and coding challenge, the candidate ran short of coding time in a technical round following a long introduction.

**Practice** — Prepare a 45-second introduction that leaves room for technical questions.

---

[All Google interview experiences on Screna AI](https://www.screna.ai/interview-questions/google?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=google) · [Company index](../README.md#company-guides)

## Related coding drill

State what you are minimizing. Two people who start together can wait, so the later arrival sets the meeting time.

**Try the original drill** → [Find a meeting point](../practice/meeting.md)

## Second pass

Try A...B. Every dot has the same sum of distances. Explain why the center still wins. Then sketch a reusable interface that separates distance calculation from destination selection.

Use the [mock scorecard](../plans/mock.md) and record one specific change before your next attempt.

[Back to the practice index](../README.md)
