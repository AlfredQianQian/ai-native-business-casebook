#!/usr/bin/env python3
"""Compute Gwet's AC1 and raw agreement for second-coder reliability checks.

Usage: python scripts/compute_ac1.py
Input: audit/second_coder_results_task1.csv, audit/second_coder_results_task2.csv
       (or .xlsx if openpyxl installed)
"""
import csv
import json
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
AUDIT = BASE / "audit"


def gwet_ac1(ratings_a, ratings_b, categories):
    """Compute Gwet's AC1 for two raters.

    ratings_a, ratings_b: lists of category labels (same length)
    categories: list of all possible categories
    """
    n = len(ratings_a)
    assert n == len(ratings_b)
    # raw agreement
    agree = sum(1 for a, b in zip(ratings_a, ratings_b) if a == b)
    pa = agree / n
    # marginal distributions
    counts = Counter(ratings_a + ratings_b)
    total = 2 * n
    # pi_e: sum of squared marginal proportions
    pi_e = sum((counts[c] / total) ** 2 for c in categories)
    # AC1 = (pa - pi_e) / (1 - pi_e)
    if pi_e == 1.0:
        return 1.0, pa  # all items in one category
    ac1 = (pa - pi_e) / (1 - pi_e)
    return ac1, pa


def main():
    # Task 1: link check (Agree/Disagree)
    task1 = AUDIT / "second_coder_results_task1.csv"
    if task1.exists():
        with open(task1, encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f))
        a = [r["lead_judgment"].strip() for r in rows]
        b = [r["coder_judgment"].strip() for r in rows]
        ac1, pa = gwet_ac1(a, b, ["Agree", "Disagree"])
        print(f"Task 1 (link check): n={len(a)}, raw agreement={pa:.3f}, Gwet's AC1={ac1:.3f}")
    else:
        print("Task 1 results not found:", task1)

    # Task 2: evidence type re-adjudication
    task2 = AUDIT / "second_coder_results_task2.csv"
    if task2.exists():
        with open(task2, encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f))
        a = [r["lead_type"].strip() for r in rows]
        b = [r["coder_type"].strip() for r in rows]
        cats = ["Verified", "Company claim", "Verified as reported", "Third-party estimate", "Hypothesis", "Unconfirmed"]
        ac1, pa = gwet_ac1(a, b, cats)
        print(f"Task 2 (evidence type): n={len(a)}, raw agreement={pa:.3f}, Gwet's AC1={ac1:.3f}")
    else:
        print("Task 2 results not found:", task2)


if __name__ == "__main__":
    main()
