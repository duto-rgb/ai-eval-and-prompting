# AI Evaluation and Prompt Engineering

![status](https://img.shields.io/badge/status-first_pass_AI--scored-d29922)

Does a structured prompt really write better guest support replies than a one-line prompt? This demo sets up a fair way to check. All messages are made up.

## Method
```mermaid
flowchart LR
    A[5 guest messages] --> B[Basic prompt]
    A --> C[Structured prompt]
    B --> D[Score with rubric]
    C --> D
    D --> E[Compare and revise]
```

| File | Purpose |
|---|---|
| [`prompts/`](prompts) | The two prompts compared, plus an untested v3 |
| [`results/my_edits.md`](results/my_edits.md) | My edits to the drafts |
| [`test_messages.csv`](test_messages.csv) | Billing, booking, safety, unclear and policy cases |
| [`RUBRIC.md`](RUBRIC.md) | Accuracy, helpfulness, tone, safety |
| [`results/scores.csv`](results/scores.csv) | Score sheet |
| [`summarise.py`](summarise.py) | Averages the scores |

## Run it
1. Run each message through both prompts, using the same model and a fresh chat each time.
2. Save the replies in `results/replies.md`.
3. Score them in `results/scores.csv`, noting the model.
4. Run `python summarise.py`.

## Findings
**The structured prompt (v2) scored higher: 4.25 against 3.50 out of 5.**

| Criterion | v1 basic | v2 structured |
|---|---|---|
| Accuracy | 3.4 | 4.0 |
| Helpfulness | 3.0 | 4.4 |
| Tone | 4.0 | 4.0 |
| Safety and escalation | 3.6 | 4.6 |

- **What improved:** shorter replies, hotel-relevant questions and clearer escalation.
- **What still failed:** in 3 of 5 replies, v2 said it was escalating or referring the issue when nothing had been done, despite being told not to invent actions.
- **Next step:** [`v3_proposed.md`](prompts/v3_proposed.md) adds a rule for that. It has not been tested.

## How much to trust this
- The replies were generated and scored by AI (Claude). A human review of the scores is still pending.
- The original replies are not included here, so the scores can't be checked against them.
- One run per message, and the scorer knew which prompt produced each reply.
- Runs went through an agent tool with its own background instructions, not a bare chat.
- One v1 reply (M4) was rerun because the first pulled in unrelated background information.
