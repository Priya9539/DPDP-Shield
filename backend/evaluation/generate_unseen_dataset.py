
import json
from pathlib import Path

# Output file
output_path = Path(__file__).parent / "unseen_evaluation_dataset.json"

dataset = []

# -------------------------
# 1. Aadhaar examples (20)
# -------------------------
aadhaar_values = [
    "2345 6789 1234", "3456 7890 2345", "4567 8901 3456",
    "5678 9012 4567", "6789 0123 5678", "7890 1234 6789",
    "8901 2345 7890", "9012 3456 8901", "1122 3344 5566",
    "2233 4455 6677", "3344 5566 7788", "4455 6677 8899",
    "5566 7788 9900", "6677 8899 0011", "7788 9900 1122",
    "8899 0011 2233", "9900 1122 3344", "1234 5678 9012",
    "1357 2468 9012", "2468 1357 9023"
]

aadhaar_templates = [
    "Aadhaar details submitted: {}.",
    "The identity number on file is Aadhaar {}.",
    "Please validate the Aadhaar value {}.",
    "Customer identity record contains {} as Aadhaar.",
    "Aadhaar verification is pending for {}.",
    "The Aadhaar number entered was {}.",
    "Identity document Aadhaar: {}.",
    "Aadhaar record updated with number {}.",
    "The applicant shared Aadhaar {}.",
    "Check the Aadhaar identifier {}.",
    "Aadhaar information received: {}.",
    "The Aadhaar field contains {}.",
    "For identity validation use Aadhaar {}.",
    "Aadhaar reference number is {}.",
    "The submitted Aadhaar is {}.",
    "Please review Aadhaar number {}.",
    "The user's Aadhaar entry is {}.",
    "Aadhaar details recorded as {}.",
    "Identity check requested for Aadhaar {}.",
    "Aadhaar number for this record: {}."
]

for value, template in zip(aadhaar_values, aadhaar_templates):
    dataset.append({
        "text": template.format(value),
        "expected_entities": ["AADHAAR"]
    })


# -------------------------
# 2. PAN examples (20)
# -------------------------
pan_values = [
    "BCDEF2345G", "CDEFG3456H", "DEFGH4567J",
    "EFGHI5678K", "FGHIJ6789L", "GHIJK7890M",
    "HIJKL8901N", "IJKLM9012P", "JKLMN1234Q",
    "KLMNO2345R", "LMNOP3456S", "MNOPQ4567T",
    "NOPQR5678U", "OPQRS6789V", "PQRST7890W",
    "QRSTU8901X", "RSTUV9012Y", "STUVW1234Z",
    "TUVWX2345A", "UVWXY3456B"
]

pan_templates = [
    "PAN details: {}.",
    "The tax identifier provided is {}.",
    "Applicant PAN number is {}.",
    "Please verify PAN {}.",
    "Tax record contains PAN {}.",
    "PAN card reference: {}.",
    "The PAN field was filled with {}.",
    "PAN submitted for validation: {}.",
    "The user's tax ID is {}.",
    "PAN information received as {}.",
    "Check this PAN entry: {}.",
    "The registered PAN is {}.",
    "Tax identification number {} was entered.",
    "PAN record updated to {}.",
    "Please review the PAN value {}.",
    "The customer shared PAN {}.",
    "PAN identifier on the form: {}.",
    "Tax verification requested for PAN {}.",
    "The submitted tax number is {}.",
    "PAN details recorded: {}."
]

for value, template in zip(pan_values, pan_templates):
    dataset.append({
        "text": template.format(value),
        "expected_entities": ["PAN"]
    })


# -------------------------
# 3. UPI examples (20)
# -------------------------
upi_values = [
    "alex45@okaxis", "neha77@ybl", "rohan22@oksbi",
    "maya18@okhdfcbank", "dev90@paytm", "riya56@upi",
    "sam31@okicici", "tara62@ibl", "arun84@axl",
    "isha29@okaxis", "kabir15@ybl", "meera73@oksbi",
    "jay48@paytm", "nina67@upi", "om52@okhdfcbank",
    "sara39@okicici", "adi26@ibl", "kiya81@axl",
    "viv44@okaxis", "zoya93@ybl"
]

upi_templates = [
    "Payment handle registered as {}.",
    "Transfer destination UPI ID: {}.",
    "The recipient's UPI address is {}.",
    "Please validate this payment ID {}.",
    "UPI account handle provided: {}.",
    "Send the funds to {}.",
    "The payment form contains {}.",
    "UPI identifier recorded as {}.",
    "Customer payment address: {}.",
    "The linked UPI ID is {}.",
    "Payment reference handle {} was submitted.",
    "UPI details received: {}.",
    "Use this UPI address for the transaction: {}.",
    "The user's payment handle is {}.",
    "UPI field value: {}.",
    "Please check the payment ID {}.",
    "Recipient handle entered was {}.",
    "The bank transfer UPI ID is {}.",
    "UPI registration details: {}.",
    "The submitted payment address is {}."
]

for value, template in zip(upi_values, upi_templates):
    dataset.append({
        "text": template.format(value),
        "expected_entities": ["UPI"]
    })


# -------------------------
# 4. Phone examples (20)
# -------------------------
phone_values = [
    "9123456701", "9234567812", "9345678923",
    "9456789034", "9567890145", "9678901256",
    "9789012367", "9890123478", "9012345678",
    "9123409876", "9234508765", "9345607654",
    "9456706543", "9567805432", "9678904321",
    "9789001234", "9890012345", "9001122334",
    "9112233445", "9223344556"
]

phone_templates = [
    "Contact number entered: {}.",
    "Reach the account holder at {}.",
    "Telephone details provided are {}.",
    "The callback number is {}.",
    "Mobile contact recorded as {}.",
    "Please call this number: {}.",
    "Phone field contains {}.",
    "The user's contact is {}.",
    "Customer telephone number: {}.",
    "Call the registered mobile {}.",
    "Contact details received: {}.",
    "The support callback number is {}.",
    "Phone number submitted for verification: {}.",
    "The contact record lists {}.",
    "Mobile number on the form: {}.",
    "The applicant can be reached at {}.",
    "Telephone number for this profile: {}.",
    "Please verify the phone number {}.",
    "The provided mobile contact is {}.",
    "Phone details recorded as {}."
]

for value, template in zip(phone_values, phone_templates):
    dataset.append({
        "text": template.format(value),
        "expected_entities": ["PHONE"]
    })


# -------------------------
# 5. Email examples (20)
# -------------------------
email_values = [
    "alex.morgan@example.com", "neha.shah@example.com",
    "rohan.patel@example.com", "maya.iyer@example.com",
    "dev.kumar@example.com", "riya.singh@example.com",
    "sam.jones@example.com", "tara.rao@example.com",
    "arun.mehta@example.com", "isha.verma@example.com",
    "kabir.das@example.com", "meera.nair@example.com",
    "jay.wilson@example.com", "nina.kapoor@example.com",
    "om.bose@example.com", "sara.khan@example.com",
    "adi.mishra@example.com", "kiya.fern@example.com",
    "viv.roy@example.com", "zoya.ali@example.com"
]

email_templates = [
    "Email address submitted: {}.",
    "The account email is {}.",
    "Please contact the user via {}.",
    "Email field contains {}.",
    "The registered mailbox is {}.",
    "User email recorded as {}.",
    "Notification address provided: {}.",
    "The applicant shared email {}.",
    "Email contact details: {}.",
    "Please validate the address {}.",
    "The profile email is {}.",
    "Mailbox information received: {}.",
    "The customer can be emailed at {}.",
    "Email identifier entered was {}.",
    "The contact email on file is {}.",
    "The submitted email address is {}.",
    "Account notification email: {}.",
    "The user's mailbox is {}.",
    "Email record updated to {}.",
    "Please review this email: {}."
]

for value, template in zip(email_values, email_templates):
    dataset.append({
        "text": template.format(value),
        "expected_entities": ["EMAIL"]
    })


# -------------------------
# 6. No PII examples (20)
# -------------------------
no_pii_messages = [
    "The office meeting begins at nine tomorrow.",
    "Please review the quarterly project report.",
    "The application interface needs a minor update.",
    "Our team completed the first sprint successfully.",
    "The server restarted after the scheduled maintenance.",
    "The training session will cover software testing.",
    "Please upload the presentation before the meeting.",
    "The dashboard displays monthly performance trends.",
    "The team discussed the deployment schedule.",
    "A new feature is planned for the next release.",
    "The documentation needs a few improvements.",
    "The classroom session starts after lunch.",
    "The system processed the latest batch of records.",
    "The project deadline was moved to next week.",
    "Please check the updated user interface.",
    "The application is running in the development environment.",
    "The report contains charts and summary statistics.",
    "The team will review the test results tomorrow.",
    "The software update includes performance improvements.",
    "The workshop focuses on responsible AI development."
]

for message in no_pii_messages:
    dataset.append({
        "text": message,
        "expected_entities": []
    })


# -------------------------
# Save dataset
# -------------------------
with open(output_path, "w", encoding="utf-8") as file:
    json.dump(dataset, file, indent=4, ensure_ascii=False)

print("Unseen evaluation dataset created successfully!")
print(f"Total messages: {len(dataset)}")
print(f"Saved to: {output_path}")
print("Category distribution:")
print("AADHAAR: 20")
print("PAN: 20")
print("UPI: 20")
print("PHONE: 20")
print("EMAIL: 20")
print("NO_PII: 20")
