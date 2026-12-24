
import json
import random
from pathlib import Path

random.seed(42)

messages = []

# Synthetic email values using reserved example domains
email_values = [
    f"user{i}@example.com" for i in range(1, 6)
]

email_templates = [
    "My email address is {value}.",
    "You can contact me at {value}.",
    "Please send the report to {value}.",
    "My registered email is {value}.",
    "Email ID: {value}.",
    "Reach me through {value}.",
    "I use {value} for communication.",
    "The account email is {value}.",
    "Kindly reply to {value}.",
    "My work email is {value}.",
]

# Synthetic phone numbers
phone_values = [
    f"90000000{i:02d}" for i in range(1, 6)
]

phone_templates = [
    "My contact number is {value}.",
    "Please call me at {value}.",
    "Mobile number: {value}.",
    "You can reach me on {value}.",
    "My registered phone is {value}.",
    "Call this number: {value}.",
    "Phone details are {value}.",
    "My telephone number is {value}.",
    "Contact me using {value}.",
    "My alternate number is {value}.",
]

# Synthetic Aadhaar-like values
aadhaar_values = [
    f"{i:04d} {i + 1111:04d} {i + 2222:04d}"
    for i in range(1000, 1005)
]

aadhaar_templates = [
    "My Aadhaar number is {value}.",
    "Aadhaar details: {value}.",
    "Please verify Aadhaar {value}.",
    "My identity number is {value}.",
    "The Aadhaar ID is {value}.",
    "I entered Aadhaar as {value}.",
    "ID proof number: {value}.",
    "My Aadhaar card number is {value}.",
    "The provided Aadhaar is {value}.",
    "Aadhaar reference: {value}.",
]

# Synthetic PAN-like values
pan_values = [
    f"ABCDE{i:04d}F" for i in range(1000, 1005)
]

pan_templates = [
    "My PAN number is {value}.",
    "PAN details: {value}.",
    "Please verify PAN {value}.",
    "My tax identification is {value}.",
    "The PAN card number is {value}.",
    "I entered PAN as {value}.",
    "Tax ID: {value}.",
    "My registered PAN is {value}.",
    "The provided PAN is {value}.",
    "PAN reference: {value}.",
]

# Synthetic UPI IDs
upi_values = [
    f"demo{i}@oksbi" for i in range(1, 6)
]

upi_templates = [
    "My UPI ID is {value}.",
    "Please pay me at {value}.",
    "UPI details: {value}.",
    "Send the payment to {value}.",
    "My payment ID is {value}.",
    "The registered UPI is {value}.",
    "Transfer funds using {value}.",
    "UPI address: {value}.",
    "I use {value} for payments.",
    "My UPI account is {value}.",
]

# Normal messages without PII
normal_templates = [
    "Today is a beautiful day.",
    "I am learning Python programming.",
    "The project deadline is tomorrow.",
    "Artificial intelligence is interesting.",
    "Please review the project documentation.",
    "The meeting starts in the afternoon.",
    "I completed my coding practice.",
    "The weather is pleasant today.",
    "We need to improve the application.",
    "The team is working on a new feature.",
]

normal_variations = [
    "I think",
    "Please note",
    "Our team believes",
    "The developer said",
    "In my opinion",
]

# Generate 50 messages per PII category
def generate_category(category, values, templates):
    for template in templates:
        for value in values:
            messages.append({
                "text": template.format(value=value),
                "expected_entities": [category]
            })


generate_category("EMAIL", email_values, email_templates)
generate_category("PHONE", phone_values, phone_templates)
generate_category("AADHAAR", aadhaar_values, aadhaar_templates)
generate_category("PAN", pan_values, pan_templates)
generate_category("UPI", upi_values, upi_templates)

# Generate 50 normal messages
for template in normal_templates:
    for variation in normal_variations:
        messages.append({
            "text": f"{variation}, {template.lower()}",
            "expected_entities": []
        })

# Shuffle the dataset
random.shuffle(messages)

# Save dataset
output_path = Path(__file__).parent / "evaluation_dataset.json"

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(messages, file, indent=4, ensure_ascii=False)

print("Dataset generated successfully!")
print(f"Total messages: {len(messages)}")
print(f"Unique messages: {len(set(item['text'] for item in messages))}")
print(f"Saved to: {output_path}")
