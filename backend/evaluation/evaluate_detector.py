
import json
import sys
from pathlib import Path
from collections import defaultdict

# Add backend folder to Python path
backend_path = Path(__file__).parent.parent
sys.path.insert(0, str(backend_path))

from app.privacy.detector import PIIDetector


# Normalize Presidio entity labels
def normalize_entity(entity_type):
    mapping = {
        "EMAIL_ADDRESS": "EMAIL",
        "PHONE_NUMBER": "PHONE",
        "IN_AADHAAR": "AADHAAR",
        "AADHAAR": "AADHAAR",
        "IN_PAN": "PAN",
        "PAN": "PAN",
        "IN_UPI_ID": "UPI",
        "UPI_ID": "UPI",
        "UPI": "UPI",
    }

    return mapping.get(entity_type, entity_type)


# Load dataset
dataset_path = Path(__file__).parent / "evaluation_dataset.json"

with open(dataset_path, "r", encoding="utf-8") as file:
    dataset = json.load(file)


# Initialize detector
detector = PIIDetector()

# Metrics storage
metrics = defaultdict(lambda: {"TP": 0, "FP": 0, "FN": 0})

print("Starting evaluation...\n")

for item in dataset:
    text = item["text"]

    expected_entities = set(item["expected_entities"])

    # Run detector
    detected_results = detector.detect(text)

    detected_entities = {
        normalize_entity(result.entity_type)
        for result in detected_results
    }

    # Compare expected and detected categories
    all_entities = expected_entities | detected_entities

    for entity in all_entities:
        if entity in expected_entities and entity in detected_entities:
            metrics[entity]["TP"] += 1

        elif entity in detected_entities and entity not in expected_entities:
            metrics[entity]["FP"] += 1

        elif entity in expected_entities and entity not in detected_entities:
            metrics[entity]["FN"] += 1


# Display results
print("--- Evaluation Results ---")

total_tp = 0
total_fp = 0
total_fn = 0

for entity, values in sorted(metrics.items()):
    tp = values["TP"]
    fp = values["FP"]
    fn = values["FN"]

    precision = tp / (tp + fp) if (tp + fp) else 0
    recall = tp / (tp + fn) if (tp + fn) else 0

    f1 = (
        2 * precision * recall / (precision + recall)
        if (precision + recall)
        else 0
    )

    total_tp += tp
    total_fp += fp
    total_fn += fn

    print(f"\nEntity: {entity}")
    print(f"TP: {tp}")
    print(f"FP: {fp}")
    print(f"FN: {fn}")
    print(f"Precision: {precision:.2%}")
    print(f"Recall: {recall:.2%}")
    print(f"F1 Score: {f1:.2%}")


# Overall micro metrics
overall_precision = (
    total_tp / (total_tp + total_fp)
    if (total_tp + total_fp)
    else 0
)

overall_recall = (
    total_tp / (total_tp + total_fn)
    if (total_tp + total_fn)
    else 0
)

overall_f1 = (
    2 * overall_precision * overall_recall
    / (overall_precision + overall_recall)
    if (overall_precision + overall_recall)
    else 0
)

print("\n--- Overall Micro Metrics ---")
print(f"Total TP: {total_tp}")
print(f"Total FP: {total_fp}")
print(f"Total FN: {total_fn}")
print(f"Overall Precision: {overall_precision:.2%}")
print(f"Overall Recall: {overall_recall:.2%}")
print(f"Overall F1 Score: {overall_f1:.2%}")

print("\nEvaluation completed!")
