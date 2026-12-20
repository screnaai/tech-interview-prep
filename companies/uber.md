# Uber interview questions and experiences

**10 reports** · [Technical Phone Screen (7)](#round-1) · [Onsite · System Design / Architecture (2)](#round-2) · [Online Assessment (OA) (1)](#round-3)

The grid interview uses a local neighbor rule. The repository exercise uses a connected group. Draw a row of three identical cells and compare the results.

These are summaries of selected Screna AI posts, grouped by the listed round. Dates come from each post. Counts refer to write-ups, not unique candidates or question frequency. **Practice** prompts are original. Full author notes may require sign-in.

<a name="round-1"></a>

## Technical Phone Screen

### Simultaneous elimination

SWE · Jul 2026 · [Read the Uber report](https://www.screna.ai/experience/260aec49-c524-4bee-b926-97830073d316?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=uber_260aec49)

A grid step removed cells according to how many neighbors shared their color.

**Practice** — Compare marking all removals first with clearing cells while scanning.

### Exclusive CPU time

SWE · Jul 2026 · [Read the Uber report](https://www.screna.ai/experience/9588ab6d-964b-46fe-b2d2-2b594e8ca58a?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=uber_9588ab6d)

Nested calls in a single thread had to be separated to recover each function’s own execution time.

**Practice** — Does an end timestamp include its final tick?

### Surge recommendations

Data Scientist · Jul 2026 · [Read the Uber report](https://www.screna.ai/experience/aa92eab7-e6dc-4994-9e0e-9ae856c69f70?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=uber_aa92eab7)

Some drivers ignored the recommendation and nearby zones affected each other.

**Practice** — How would you separate assignment from compliance?

### Address search

Data Scientist · Jul 2026 · [Read the Uber report](https://www.screna.ai/experience/7911e051-fae7-416e-9769-28b3c8a1cf27?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=uber_7911e051)

The candidate designed retrieval and ranking for incomplete or misspelled map queries.

**Practice** — Which metric distinguishes a retrieval miss from a ranking error?

### Grid path

SWE · Jul 2026 · [Read the Uber report](https://www.screna.ai/experience/ea4e8182-2b4c-4594-9768-523c7e67ce76?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=uber_ea4e8182)

The task sought a shortest route through a blocked grid with four directions of travel.

**Practice** — What if the start is also the destination?

### Rider experience

Data Scientist · Jul 2026 · [Read the Uber report](https://www.screna.ai/experience/eebab0cc-4937-4840-8210-7c2450d6a2e0?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=uber_eebab0cc)

The interviewer asked for a feature beyond the app’s existing ride tools.

**Practice** — Choose one underserved rider segment and define an adoption measure.

### Driver fare SQL

Data Scientist · Jul 2026 · [Read the Uber report](https://www.screna.ai/experience/674f0a16-d1b5-4b4b-8a5f-e63dfbc826fc?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=uber_674f0a16)

The query filtered completed rides, excluded missing fares and applied a threshold to driver averages.

**Practice** — Why should the threshold precede rounding?

<a name="round-2"></a>

## Onsite · System Design / Architecture

### ETA modeling

Data Scientist · Jul 2026 · [Read the Uber report](https://www.screna.ai/experience/40e0e515-c2a5-4f36-b72a-b62bab8cf16a?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=uber_40e0e515)

The design covered estimates at booking time, model serving and prediction uncertainty.

**Practice** — Which features are unavailable when the ride is requested?

### Meeting concurrency

SWE · Jul 2026 · [Read the Uber report](https://www.screna.ai/experience/02f087d1-f6ff-474f-a274-d980a78fd39f?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=uber_02f087d1)

An analytics job computed simultaneous meetings by office across rolling intervals.

**Practice** — What happens when a meeting crosses a partition boundary?

<a name="round-3"></a>

## Online Assessment (OA)

### Round-trip simulation

SWE · Jul 2026 · [Read the Uber report](https://www.screna.ai/experience/afa09135-197d-4bf0-a214-96aa02660684?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=uber_afa09135)

Two timetables determined when a traveler could finish several fixed-duration round trips.

**Practice** — Can the traveler board at the exact arrival time?

---

[All Uber interview experiences on Screna AI](https://www.screna.ai/interview-questions/uber?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=uber) · [Company index](../README.md#company-guides)

## Related coding drill

Draw the board before and after a move. State which neighbors count and whether the next move reads the original or updated board.

**Try the original drill** → [Remove a connected group](../practice/grid.md)

## Second pass

Try a one-row board, a dot and two identical colors touching diagonally. Explain why clearing an entire color fails the diagonal case.

Use the [mock scorecard](../plans/mock.md) and record one specific change before your next attempt.

[Back to the practice index](../README.md)
