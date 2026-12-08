#!/usr/bin/env python3
"""Evaluate one reviewed AI pilot against a declared acceptance policy."""

import argparse
import csv
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
import json
from pathlib import Path
import re


FIELDS = (
    "task_id", "scenario", "completed", "accepted", "critical_error",
    "model_cost", "review_minutes", "review_note",
)
CENT = Decimal("0.01")
RATE = Decimal("0.0001")


@dataclass(frozen=True)
class Review:
    completed: bool
    accepted: bool
    critical_error: bool
    model_cost: Decimal
    review_minutes: Decimal


def nonnegative(value, name):
    try:
        number = Decimal(str(value).strip())
    except InvalidOperation as error:
        raise ValueError(f"{name} must be a nonnegative number") from error
    if not number.is_finite() or number < 0:
        raise ValueError(f"{name} must be a nonnegative number")
    return number


def flag(value, name):
    parsed = value.strip().lower()
    if parsed not in {"yes", "no"}:
        raise ValueError(f"{name} must be yes or no")
    return parsed == "yes"


def read_reviews(path):
    reviews = []
    task_ids = set()
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if sorted(reader.fieldnames or []) != sorted(FIELDS):
            raise ValueError("use the columns in review-template.csv")
        for line, row in enumerate(reader, start=2):
            if None in row or None in row.values():
                raise ValueError(f"line {line}: CSV row has the wrong number of fields")
            task_id = row["task_id"].strip()
            if not task_id or task_id in task_ids or not row["scenario"].strip():
                raise ValueError(f"line {line}: provide a unique task ID and a scenario")
            try:
                review = Review(
                    flag(row["completed"], "completed"),
                    flag(row["accepted"], "accepted"),
                    flag(row["critical_error"], "critical_error"),
                    nonnegative(row["model_cost"], "model_cost"),
                    nonnegative(row["review_minutes"], "review_minutes"),
                )
                if review.accepted and (not review.completed or review.critical_error):
                    raise ValueError("an accepted task must be completed and free of critical errors")
            except ValueError as error:
                raise ValueError(f"line {line}: {error}") from error
            task_ids.add(task_id)
            reviews.append(review)
    if not reviews:
        raise ValueError("add at least one reviewed task")
    return reviews


def read_policy(path):
    policy = json.loads(path.read_text(encoding="utf-8"), parse_float=Decimal)
    if not isinstance(policy, dict):
        raise ValueError("the policy must be a JSON object")
    for key in ("minimum_tasks", "max_critical_errors"):
        if type(policy[key]) is not int or policy[key] < (1 if key == "minimum_tasks" else 0):
            raise ValueError(f"{key} must be an integer in the supported range")
    for key in ("min_completion_rate", "min_acceptance_rate"):
        policy[key] = nonnegative(policy[key], key)
        if policy[key] > 1:
            raise ValueError(f"{key} must be between zero and one")
    for key in ("review_hourly_cost", "allocated_infrastructure_cost", "max_cost_per_accepted_task"):
        policy[key] = nonnegative(policy[key], key)
    if not isinstance(policy["currency"], str) or not re.fullmatch(r"[A-Z]{3}", policy["currency"]):
        raise ValueError("currency must be a three-letter uppercase code")
    return policy


def rounded(number, precision=CENT):
    return str(number.quantize(precision, rounding=ROUND_HALF_UP))


def evaluate(reviews, policy):
    tasks = len(reviews)
    completed = sum(row.completed for row in reviews)
    accepted = sum(row.accepted for row in reviews)
    errors = sum(row.critical_error for row in reviews)
    model_cost = sum(row.model_cost for row in reviews)
    review_minutes = sum(row.review_minutes for row in reviews)
    infrastructure = policy["allocated_infrastructure_cost"]
    review_cost_times_sixty = review_minutes * policy["review_hourly_cost"]
    total_cost_times_sixty = (model_cost + infrastructure) * 60 + review_cost_times_sixty
    total_cost = total_cost_times_sixty / 60

    checks = {
        "minimum_sample": tasks >= policy["minimum_tasks"],
        "technical_completion": completed >= tasks * policy["min_completion_rate"],
        "business_acceptance": accepted >= tasks * policy["min_acceptance_rate"],
        "critical_errors": errors <= policy["max_critical_errors"],
        "cost_per_accepted_task": (
            accepted > 0 and total_cost_times_sixty <= policy["max_cost_per_accepted_task"] * accepted * 60
        ),
    }
    if not checks["critical_errors"]:
        decision = "stop_and_remediate"
    elif all(checks.values()):
        decision = "scale"
    else:
        decision = "extend_pilot"

    return {
        "decision": decision,
        "tasks": tasks,
        "completed": completed,
        "accepted": accepted,
        "critical_errors": errors,
        "completion_rate": rounded(Decimal(completed) / tasks, RATE),
        "acceptance_rate": rounded(Decimal(accepted) / tasks, RATE),
        "currency": policy["currency"],
        "model_cost": rounded(model_cost),
        "review_minutes": rounded(review_minutes),
        "review_cost": rounded(review_cost_times_sixty / 60),
        "allocated_infrastructure_cost": rounded(infrastructure),
        "total_cost": rounded(total_cost),
        "cost_per_accepted_task": rounded(total_cost_times_sixty / (60 * accepted)) if accepted else None,
        "checks": checks,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reviews", type=Path)
    parser.add_argument("policy", type=Path)
    args = parser.parse_args()
    try:
        result = evaluate(read_reviews(args.reviews), read_policy(args.policy))
    except (OSError, KeyError, ValueError, InvalidOperation) as error:
        parser.exit(2, f"{parser.prog}: {error}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
