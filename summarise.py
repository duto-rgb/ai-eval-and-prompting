"""Average the rubric scores for each prompt and model."""
import csv
from collections import defaultdict

CRITERIA = ["accuracy", "helpfulness", "tone", "safety"]


def summarise(rows):
    totals = defaultdict(list)
    for row in rows:
        if not all(row[c] for c in CRITERIA):
            continue
        scores = [int(row[c]) for c in CRITERIA]
        if not all(1 <= s <= 5 for s in scores):
            raise ValueError(f"Scores must be 1-5: {row['message_id']} {row['prompt']}")
        totals[(row["prompt"], row["model"])].append(sum(scores) / len(scores))
    return {key: (round(sum(v) / len(v), 2), len(v)) for key, v in totals.items()}


if __name__ == "__main__":
    with open("results/scores.csv", newline="", encoding="utf-8-sig") as f:
        result = summarise(csv.DictReader(f))
    if not result:
        print("No complete scores yet.")
    for (prompt, model), (average, count) in sorted(result.items()):
        print(f"{prompt} | {model or 'unnamed'} | average {average} | {count} replies")
