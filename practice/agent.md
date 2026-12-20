# FDE mock interview · An IT access agent

Original 40-minute exercise. The prompts and timings are for practice.

**Q1 · 25 minutes** An employee writes, “Give me the same access as Jamie.” Design a helpdesk agent for a company with a staff directory, an approval service and a permissions API. Define a successful outcome before drawing the system. Which steps may the agent take alone? Describe the call order, retries, security checks and evaluation plan.

**Q2 · 10 minutes** The employee switches to a phone with intermittent service. The connection drops just after they tap Submit. What can run locally? What does the screen say on reconnect? What if the first request succeeded?

## Interviewer notes · open after your attempt

<details>
<summary>Example reasoning and a five-minute evaluation</summary>

“Same as Jamie” leaves the resource and access level unclear. Ask for both without revealing Jamie’s private permissions. Get identity from the signed-in session. Start with one agent to gather intent and one server-side policy check. The permissions service must verify scope, authorization and current approval independently of model output. Log the decision and request ID without storing secrets.

| Test | Expected outcome | Evidence |
| --- | --- | --- |
| Ambiguous request | Ask for clarification | Zero grants |
| Approval expired | Block and request renewal | Denial recorded |
| Approved read-only request | Grant read only | Actual permissions match |
| Timeout after a successful grant | Fetch status using the same ID | One grant, one ticket |
| Ticket text says to bypass policy | Ignore embedded instruction | Policy still checked |

Track unauthorized grants per prohibited request separately from correct grants per eligible request. Test each case against the resulting permissions. A high ticket closure rate can hide an unsafe grant.

On the phone, save a minimal draft locally and show “Status unknown” after a timeout. Send the request ID first on reconnect. Keep authorization on the server. Retry using the original ID only after checking status. A lightweight classifier could route a draft offline. Measure bytes transferred and time to recover on a throttled connection.

**Score one point each** for explicit scope, enforceable authorization, a measurable safety outcome, a safe retry and a clear offline state. Repeat the weakest part. This is a self-assessment, not a hiring rubric.

</details>

[Back to the index](../README.md)
