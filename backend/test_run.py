
from app.privacy.masker import PIIMasker

masker = PIIMasker()

text = (
    "My name is Priya Gupta. "
    "My email is priya@gmail.com. "
    "My phone number is 9876543210."
)

result = masker.mask(text)

print("Original Message:")
print(text)

print("\nMasked Message:")
print(result["masked_text"])

print("\nDetected Entities:")
print(result["entities_detected"])
