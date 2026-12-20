[![Screna AI — Tech Interview Prep](assets/screna-banner.png)](https://www.screna.ai/?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=banner)

<p align="center">
  <strong><a href="#company-guides">Company Guides</a> &nbsp; · &nbsp; <a href="plans/week.md">7-Day Plan</a> &nbsp; · &nbsp; <a href="#pick-a-round">Coding Drills</a> &nbsp; · &nbsp; <a href="practice/agent.md">AI System Design</a> &nbsp; · &nbsp; <a href="plans/mock.md">Mock Interview</a></strong>
</p>

# Tech Interview Prep by Screna AI

Explore 300 candidate-reported tech interview experiences from 31 companies. Read the summaries and try the original exercises here for free. Some linked source notes require a Screna account.

**Quick links** &nbsp; [Browse by topic](#practice-by-topic) · [Python starter](starter.py) · [Run tests](#run-the-coding-exercises) · [Study resources](resources.md) · [Contribute](CONTRIBUTING.md)

## Practice by topic

| Interview track | Start here |
| --- | --- |
| [Online assessments and coding interviews](guides/online-assessments.md) | 30-minute drill |
| [AI system design and FDE interviews](guides/ai-system-design.md) | 15-minute whiteboard drill |
| [SQL, data science and machine learning interviews](guides/sql-data-science.md) | 10-minute SQL drill |
| [Behavioral interviews and project deep dives](guides/behavioral.md) | 12-minute partner drill |

## Company guides

June–November 2026. Choose a company for short summaries, individual source links and practice prompts. The counts describe this collection only.

| Company | Reports | Topics to explore |
| --- | ---: | --- |
| [OpenAI](companies/openai.md) | 10 | Key-value stores, video generation and streaming chat |
| [Anthropic](companies/anthropic.md) | 10 | Stack traces, concurrency and progressive coding |
| [Google](companies/google.md) | 20 | Graph search, intern loops and FDE design |
| [Amazon](companies/amazon.md) | 20 | Online assessments, debugging and leadership |
| [Meta](companies/meta.md) | 20 | Tree traversal, SQL and experiment design |
| [NVIDIA](companies/nvidia.md) | 10 | Graphics, model evaluation and engineering decisions |
| [Databricks](companies/databricks.md) | 10 | Streaming codecs, snapshot sets and distributed storage |
| [Stripe](companies/stripe.md) | 10 | Payment states, API integration and debugging |
| [Uber](companies/uber.md) | 10 | Grid simulation, ETA prediction and experiments |
| [Apple](companies/apple.md) | 9 | SwiftUI image loading, traffic windows and churn prediction |
| [Microsoft](companies/microsoft.md) | 8 | Prefix sums, email delivery SQL and AI code review |
| [Netflix](companies/netflix.md) | 10 | React playlists, ad frequency and directory backup |
| [LinkedIn](companies/linkedin.md) | 10 | Tree traversal, experiments and observability |
| [Airbnb](companies/airbnb.md) | 10 | Refund allocation, nightly pricing and collaboration |
| [Tesla](companies/tesla.md) | 5 | Graph traversal, expression parsing and quality tests |
| [TikTok](companies/tiktok.md) | 5 | Experiment sizing, cache updates and CTR analysis |
| [Bloomberg](companies/bloomberg.md) | 5 | Dictionary search, SQL pivots and refueling routes |
| [Citadel](companies/citadel.md) | 4 | Streaming regression, queues and prefix sums |
| [Optiver](companies/optiver.md) | 5 | Circular buffers, backtesting and news delivery |
| [Salesforce](companies/salesforce.md) | 9 | Recommendations, LFU caching and dynamic programming |
| [JPMorgan Chase](companies/jpmorgan-chase.md) | 10 | Spring Boot, distributed services and enrollment |
| [Goldman Sachs](companies/goldman-sachs.md) | 10 | Deque implementation, linear algebra and decision trees |
| [Hudson River Trading](companies/hudson-river-trading.md) | 9 | C++ order handling, React and indexed collections |
| [Jane Street](companies/jane-street.md) | 10 | Probability, forecasting and interpreters |
| [Capital One](companies/capital-one.md) | 7 | Debugging, campaign analysis and teamwork |
| [DoorDash](companies/doordash.md) | 9 | Dispatch data, experiments and system design |
| [PayPal](companies/paypal.md) | 10 | Fraud analytics, Java and SQL |
| [Roblox](companies/roblox.md) | 8 | Ad auctions, rate limits and grid scans |
| [Snowflake](companies/snowflake.md) | 10 | Graphs, concurrency and quota management |
| [Adobe](companies/adobe.md) | 8 | Training efficiency, file processing and tree DP |
| [Intuit](companies/intuit.md) | 9 | Conversion funnels, experiments and text parsing |

### Practice across companies

- **Cache policies** · Compare [Salesforce LFU](companies/salesforce.md#constant-time-lfu-cache) with [TikTok LRU](companies/tiktok.md#cache-updates) on the same access trace.
- **Experiment design** · Choose a unit of randomization for [DoorDash](companies/doordash.md#geographic-launch-experiment), then pick a test for [Intuit](companies/intuit.md#binary-outcome-experiment).
- **Queues** · Start with [Goldman Sachs](companies/goldman-sachs.md#string-deque), then add logical indexing for [Hudson River Trading](companies/hudson-river-trading.md#indexed-deque).

**Compare two LRU interviews.** Trace a key update in [TikTok’s cache task](companies/tiktok.md#cache-updates), then use the same sequence to test [Bloomberg’s object-oriented design](companies/bloomberg.md#object-oriented-lru).

**Short on time?** Try [OpenAI streaming chat](companies/openai.md#frontend), [Google FDE design](companies/google.md#fde-agent-design) or [Stripe payment states](companies/stripe.md#payment-states).

## Pick a round

| Company context | Practice task | Time | What to check |
| --- | --- | ---: | --- |
| [Stripe · Online assessment](companies/stripe.md) | [Decode a batch of receipts](practice/receipts.md) | 30 min | Can your parser handle changes to the spec? |
| [Uber · Coding screen](companies/uber.md) | [Remove a connected group](practice/grid.md) | 25 min | Does your update depend on scan order? |
| [Google · Graphs and design](companies/google.md) | [Find a meeting point](practice/meeting.md) | 35 min | Can both people reach it? |
| [Amazon · Coding and communication](companies/amazon.md) | [Explain a rolling alert](practice/alert.md) | 25 min | Can you justify the window boundary? |
| [FDE · System design](practice/agent.md) | Design an IT access agent | 40 min | Would an unsafe success pass your evaluation? |

**Only have 10 minutes?** Two requests arrive at seconds 0 and 60. Your rule says “two requests within the last 60 seconds.” Should the second request trigger an alert? Write both interpretations as tests, then [compare your answer](practice/alert.md).

## Run the coding exercises

Use Python 3.10+ from the repository root. No packages or API keys required.

1. Implement one function in [starter.py](starter.py).
2. Run the matching test, for example `python3 -m unittest test_practice.Practice.test_grid`. Unfinished exercises are expected to fail.
3. Repeat with test_receipts, test_meeting or test_alert. Run all four with `python3 -m unittest -v`.
4. Compare your reasoning with [reference.py](reference.py) after the timer. Run `python3 test_practice.py --reference` to verify those answers.

Prefer another language? The examples and [test cases](test_practice.py) double as a specification.

## How to read the guides

Each company page links to a candidate account by role, round and month. Individual experiences vary by team. All exercises here are original practice material. No employer supplied or endorsed them. Your invitation is the best source for your actual format and permitted tools.

[Public study resources](resources.md) · [Suggest a correction or contribute a drill](CONTRIBUTING.md)

Maintained by [Screna AI](https://www.screna.ai/?utm_source=github&utm_medium=referral&utm_campaign=tech_interview_prep&utm_content=readme). We publish interview reports and offer interview practice.

## License

The original code and documentation are available under the [MIT License](LICENSE). Linked third-party material remains subject to its own terms. No trademark rights are granted.
