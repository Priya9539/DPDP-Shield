
import json
import random
from pathlib import Path

SOURCE_FILE = Path(r"C:\Users\2104p\Downloads\1en.jsonl")
OUTPUT_DIR = Path("evaluation/ner_dataset")

TRAIN_FILE = OUTPUT_DIR / "train.jsonl"
VALIDATION_FILE = OUTPUT_DIR / "validation.jsonl"

random.seed(42)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

records = []

with SOURCE_FILE.open("r", encoding="utf-8") as file:
    for line in file:
        record = json.loads(line)

        text = record["source_text"]
        entities = []

        for entity in record["privacy_mask"]:
            start = entity["start"]
            end = entity["end"]
            label = entity["label"]

            # Verify the annotated span
            if text[start:end] != entity["value"]:
                continue

            entities.append({
                "start": start,
                "end": end,
                "label": label
            })

        records.append({
            "text": text,
            "entities": entities
        })

random.shuffle(records)

split_index = int(len(records) * 0.90)

train_records = records[:split_index]
validation_records = records[split_index:]

def save_jsonl(path, data):
    with path.open("w", encoding="utf-8") as file:
        for record in data:
            file.write(json.dumps(record, ensure_ascii=False) + "\n")

save_jsonl(TRAIN_FILE, train_records)
save_jsonl(VALIDATION_FILE, validation_records)

print("Dataset preparation completed!")
print("Total records:", len(records))
print("Training records:", len(train_records))
print("Validation records:", len(validation_records))
print("Training file:", TRAIN_FILE)
print("Validation file:", VALIDATION_FILE)
