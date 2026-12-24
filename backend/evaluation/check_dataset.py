
import json
from pathlib import Path
from collections import Counter

dataset_path = Path(__file__).parent / "evaluation_dataset.json"

with open(dataset_path, "r", encoding="utf-8") as file:
    data = json.load(file)

category_counts = Counter()

for message in data:
    if not message["expected_entities"]:
        category_counts["NO_PII"] += 1
    else:
        for entity in message["expected_entities"]:
            category_counts[entity] += 1

print("\n--- Dataset Verification ---")
print(f"Total messages: {len(data)}")

for category, count in category_counts.items():
    print(f"{category}: {count}")

if len(data) == 300:
    print("\nDataset size is correct!")
else:
    print("\nDataset size is incorrect!")
