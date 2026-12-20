# AI system design and FDE interviews

**What should a user see when an expensive request succeeds but the response never arrives?**

Start with a candidate summary below. The practice column and timed drill are original exercises by Screna AI.

| Candidate report | What to practice |
| --- | --- |
| [Google · FDE agent design](../companies/google.md#fde-agent-design) | Separate actions that require approval from actions the agent can take locally. |
| [OpenAI · Video generation when a worker fails](../companies/openai.md#7-video-generation-when-a-worker-fails) | Locate the last durable output before retrying a GPU job. |
| [OpenAI · Streaming chat and stale updates](../companies/openai.md#8-streaming-chat-and-stale-updates) | Keep late tokens from an old request out of the current response. |
| [Uber · ETA modeling](../companies/uber.md#eta-modeling) | Decide how to show uncertainty at prediction time. |
| [Databricks · Producer-consumer queue](../companies/databricks.md#producer-consumer-queue) | Explain how a full queue affects upstream workers. |

## 15-minute whiteboard drill

A phone sends a video request and loses its connection. The user taps Submit twice. Sketch the client state, job record and billing record. Then assume rendering succeeded but encoding failed.

<details>
<summary>Check your reasoning</summary>

Assign one key per user intent and reuse it for retries. Show an unknown state while checking job status. Resume from the stored render. Enforce one charge per job. Track duplicate charges separately from completion rate. For a full mock, try the [IT agent exercise](../practice/agent.md).

</details>

Additional practice · [Nightly pricing recommendations](../companies/airbnb.md#nightly-pricing-recommendations)

[All companies](../README.md#company-guides) · [More interview tracks](../README.md#practice-by-topic) · [Partner mock](../plans/mock.md)
