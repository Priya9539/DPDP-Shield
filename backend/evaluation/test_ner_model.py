
import torch
from transformers import AutoTokenizer, AutoModelForTokenClassification

MODEL_PATH = "backend/dpdp_shield_ner_final"

tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
model = AutoModelForTokenClassification.from_pretrained(MODEL_PATH)
model.eval()

text = (
    "My name is Priya Gupta. "
    "My email is priya.test@example.com. "
    "My phone number is 9876543210. "
    "My Aadhaar number is 123456789012. "
    "My PAN is ABCDE1234F. "
    "My UPI ID is priya@okaxis."
)

inputs = tokenizer(
    text,
    return_tensors="pt",
    return_offsets_mapping=True,
    truncation=True,
    max_length=256
)

offset_mapping = inputs.pop("offset_mapping")[0].tolist()

with torch.no_grad():
    outputs = model(**inputs)

predictions = torch.argmax(outputs.logits, dim=2)[0].tolist()
id2label = model.config.id2label

entities = []
current_entity = None

for token_id, (start, end) in zip(predictions, offset_mapping):
    if start == end:
        continue

    label = id2label[token_id]

    if label.startswith("B-"):
        if current_entity:
            entities.append(current_entity)

        current_entity = {
            "text": text[start:end],
            "label": label[2:],
            "start": start,
            "end": end
        }

    elif label.startswith("I-"):
        entity_type = label[2:]

        if current_entity and current_entity["label"] == entity_type:
            current_entity["text"] = text[current_entity["start"]:end]
            current_entity["end"] = end
        else:
            if current_entity:
                entities.append(current_entity)

            current_entity = {
                "text": text[start:end],
                "label": entity_type,
                "start": start,
                "end": end
            }

    else:
        if current_entity:
            entities.append(current_entity)
            current_entity = None

if current_entity:
    entities.append(current_entity)

print("\nOriginal Text:")
print(text)

print("\nDetected PII Entities:")
for entity in entities:
    print(entity)
