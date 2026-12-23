
from app.privacy.masker import PIIMasker

masker = PIIMasker()

message = """
Mera Aadhaar number 1234 5678 9012 hai.
Mera PAN ABCDE1234F hai.
Meri UPI ID priya123@okaxis hai.
Mera phone number 9876543210 hai.
Meri email priya@example.com hai.
"""

result = masker.mask(message)

print("Original Hinglish Message:")
print(message)

print("\nMasked Message:")
print(result["masked_text"])

print("\nDetected Entities:")
print(result["entities_detected"])

print("\nDetected Text for Each Entity:")
for entity in result["entities_detected"]:
    print(
        entity["type"],
        "->",
        message[entity["start"]:entity["end"]]
    )