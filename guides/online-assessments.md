# Online assessments and coding interviews

**How do you keep part one working when part three changes the rules?**

Start with a candidate summary below. The practice column and timed drill are original exercises by Screna AI.

| Candidate report | What to practice |
| --- | --- |
| [Anthropic · Progressive CodeSignal OA](../companies/anthropic.md#progressive-codesignal-oa) | Save a passing example after each new command. |
| [Stripe · Decoder and second task](../companies/stripe.md#decoder-and-second-task) | Specify what the caller receives for invalid input. |
| [Amazon · Binary array swaps](../companies/amazon.md#binary-array-swaps) | Clarify the cost of a move before selecting an algorithm. |
| [Uber · Round-trip simulation](../companies/uber.md#round-trip-simulation) | Check the exact moment an arrival equals a departure. |
| [Google · Intern object design](../companies/google.md#intern-object-design) | Change an interface without breaking earlier clients. |

## 30-minute drill

Try the [receipt decoder](../practice/receipts.md). Spend 5 minutes on input rules, 15 on the implementation and 10 on a change. A caller now needs the first malformed record index. Can existing callers still catch the same exception?

<details>
<summary>Check your reasoning</summary>

Raise a subclass of ValueError carrying a zero-based index. Test a valid input, an empty batch and A:1|B:. The last one fails at index 1. Check that no partial totals escape.

</details>

Additional practice · [Progressive work-hours register](../companies/airbnb.md#progressive-work-hours-register)

[All companies](../README.md#company-guides) · [More interview tracks](../README.md#practice-by-topic) · [Partner mock](../plans/mock.md)
