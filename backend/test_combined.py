
from app.privacy.masker import PIIMasker

masker = PIIMasker()

text = (
    "My name is Priya Gupta and I live in Mumbai. "
    "My Aadhaar number is 1234 5678 9012. "
    "My PAN is ABCDE1234F. "
    "My UPI ID is priya123@okaxis. "
    "My phone number is 9876543210. "
    "My email is priya@example.com."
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
    })
