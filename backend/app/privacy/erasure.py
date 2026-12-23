
class ErasureService:
    def __init__(self, consent_log):
        self.consent_log = consent_log

    def erase_user_data(self, user_id: str):
        original_count = len(self.consent_log.logs)

        self.consent_log.logs = [
            record
            for record in self.consent_log.logs
            if record["user_id"] != user_id
        ]

        erased_count = original_count - len(self.consent_log.logs)

        return {
            "user_id": user_id,
            "erasure_successful": True,
            "consent_records_erased": erased_count
        }
