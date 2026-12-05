"""Evaluate both demo classifiers against the JSON vignette set."""

import json
from pathlib import Path

import baseline
import rules


def confusion_matrix(cases, classifier):
    """Build counts with actual labels as rows and predicted labels as columns."""
    labels = ["urgent", "routine"]
    matrix = {actual: {predicted: 0 for predicted in labels} for actual in labels}
    for case in cases:
        predicted = classifier(case["text"], case.get("temperature_c"))
        matrix[case["expected_label"]][predicted] += 1
    return matrix


def evaluate(cases, classifier):
    """Calculate accuracy, urgent recall, urgent false negatives, and counts."""
    matrix = confusion_matrix(cases, classifier)
    total = len(cases)
    correct = sum(matrix[label][label] for label in matrix)
    urgent_actual = sum(matrix["urgent"].values())
    false_negatives = matrix["urgent"]["routine"]
    return {
        "accuracy": correct / total if total else 0.0,
        "sensitivity": (matrix["urgent"]["urgent"] / urgent_actual) if urgent_actual else 0.0,
        "false_negatives": false_negatives,
        "confusion_matrix": matrix,
    }


def main():
    """Load the vignette list and print comparable metrics for both methods."""
    test_path = Path(__file__).with_name("test_cases.json")
    with test_path.open(encoding="utf-8") as file:
        dataset = json.load(file)
    cases = dataset["cases"]
    classifiers = {
        "Rules": lambda text, temp: rules.assess(text, temp)["level"],
        "Baseline": lambda text, temp: baseline.assess(text, temp)["level"],
    }
    print("Fictional, AI-generated examples only; labels are not clinician-verified and scores do not show clinical performance.\n")
    for name, classifier in classifiers.items():
        result = evaluate(cases, classifier)
        print(f"{name}")
        print(f"  Accuracy: {result['accuracy']:.1%}")
        print(f"  Sensitivity (urgent recall): {result['sensitivity']:.1%}")
        print(f"  False negatives: {result['false_negatives']}")
        print("  Confusion matrix (actual rows, predicted columns):")
        print(f"                 urgent  routine")
        for actual in ("urgent", "routine"):
            row = result["confusion_matrix"][actual]
            print(f"    {actual:8}     {row['urgent']:>3}     {row['routine']:>3}")


if __name__ == "__main__":
    main()
