from app.privacy.ner_detector import NERDetector

detector = NERDetector()

text = (
    "My name is Priya Gupta. "
    "My email is priya.test@example.com. "
    "I live in Mumbai."
)

results = detector.detect(text)

print("\nOriginal Text:")
print(text)

print("\nBERT NER Detected Entities:")

for entity in results:
    detected_text = text[entity["start"]:entity["end"]]

    print({
        "type": entity["entity_type"],
        "text": detected_text,
        "start": entity["start"],
        "end": entity["end"],
    })