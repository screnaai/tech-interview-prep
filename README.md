# Tech Interview Prep by Screna AI

Have an interview this week? Pick a round, set a timer, and try the prompt before opening the solution. All exercises, tests and scoring guides work without a Screna account.

**[Start a seven-day plan](plans/week.md) · [Practice an AI agent design](practice/agent.md) · [Run a mock interview](plans/mock.md)**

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
