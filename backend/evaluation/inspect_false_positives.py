
import json
import sys
from pathlib import Path

backend_path = Path(__file__).parent.parent
sys.path.insert(0, str(backend_path))

from app.privacy.detector import PIIDetector

dataset_path = Path(__file__).parent / "evaluation_dataset.json"

with open(dataset_path, "r", encoding="utf-8") as file:
    dataset = json.load(file)

detector = PIIDetector()

print("--- Inspecting PERSON False Positives ---\n")

shown = set()

for item in dataset:
    text = item["text"]
    expected = set(item["expected_entities"])

    results = detector.detect(text)

    for result in results:
        if result.entity_type == "PERSON" and "PERSON" not in expected:
            detected_text = text[result.start:result.end]

            key = (text, detected_text)

            if key not in shown:
                print(f"Message: {text}")
                print(f"Detected person: {detected_text}")
                print("-" * 50)

                shown.add(key)
