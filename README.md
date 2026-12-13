# AI Evaluation and Prompt Engineering

![status](https://img.shields.io/badge/status-scoring_in_progress-d29922)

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
| [`prompts/`](prompts) | The two prompts being compared |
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
Not scored yet.
