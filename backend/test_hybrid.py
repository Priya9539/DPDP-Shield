
from app.privacy.masker import PIIMasker

masker = PIIMasker()

text = (
    "My name is Priya Gupta. "
    "I live in Mumbai. "
    "My email is priya.test@example.com."
)

result = masker.mask(text)

print("\nOriginal Text:")
print(text)

print("\nMasked Text:")
print(result["masked_text"])

print("\nDetected Entities:")

for entity in result["entities_detected"]:
    detected_text = text[entity["start"]:entity["end"]]

    print({
        "type": entity["type"],
        "text": detected_text,
        "start": entity["start"],
        "end": entity["end"],
    })
