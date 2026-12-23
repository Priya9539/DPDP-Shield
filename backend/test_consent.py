
from app.privacy.consent_log import ConsentLog

consent_manager = ConsentLog()

# Record consent
record = consent_manager.record_consent(
    user_id="user_001",
    purpose="AI prompt processing",
    consent_given=True
)

print("Consent Record:")
print(record)

# Retrieve user consent
user_records = consent_manager.get_user_consent("user_001")

print("\nUser Consent History:")
print(user_records)
