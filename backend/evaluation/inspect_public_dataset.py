
import json
from collections import Counter

dataset_path = r"C:\Users\2104p\Downloads\1en.jsonl"

label_counts = Counter()
split_counts = Counter()

total_records = 0
invalid_spans = 0

with open(dataset_path, "r", encoding="utf-8") as file:
    for line in file:
        record = json.loads(line)

        total_records += 1
        split_counts[record.get("split", "unknown")] += 1

        source_text = record["source_text"]

        for entity in record["privacy_mask"]:
            label = entity["label"]
            start = entity["start"]
            end = entity["end"]
            value = entity["value"]

            label_counts[label] += 1

            # Verify that annotation offsets match the PII value
            if source_text[start:end] != value:
                invalid_spans += 1

print("\n--- Public Dataset Inspection ---")
print("Total records:", total_records)

print("\n--- Split Distribution ---")
for split, count in split_counts.items():
    print(f"{split}: {count}")

print("\n--- PII Label Distribution ---")
for label, count in label_counts.most_common():
    print(f"{label}: {count}")

print("\nInvalid annotation spans:", invalid_spans)

