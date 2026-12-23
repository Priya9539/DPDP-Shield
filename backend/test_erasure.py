
from app.privacy.consent_log import ConsentLog
from app.privacy.erasure import ErasureService

# Create consent log
consent_manager = ConsentLog()

# Add records for two users
consent_manager.record_consent(
    user_id="user_001",
    purpose="AI prompt processing",
    consent_given=True
)

consent_manager.record_consent(
    user_id="user_001",
    purpose="Data analytics",
    consent_given=True
)

consent_manager.record_consent(
    user_id="user_002",
    purpose="AI prompt processing",
    consent_given=True
)

print("Consent records before erasure:")
print(consent_manager.logs)

# Erasure service
erasure_service = ErasureService(consent_manager)

# Erase user_001 data in one call
result = erasure_service.erase_user_data("user_001")

print("\nErasure Result:")
print(result)

print("\nConsent records after erasure:")
print(consent_manager.logs)
