# AI Evaluation and Prompt Engineering

Demo project comparing a basic prompt with a structured one for guest support replies. All messages are made up.

**Status:** framework ready, scoring not yet done.

## Method
1. Run each message in `test_messages.csv` through both prompts, using the same model and a fresh chat each time.
2. Save the replies in `results/replies.md`.
3. Score them with `RUBRIC.md` in `results/scores.csv`, noting the model used.
4. Run `python summarise.py`.

## Findings
To be written after scoring: what improved, what got worse, and what I would change in a v3.

## Skills shown
Prompt engineering, rubric design, AI output evaluation, Python.
