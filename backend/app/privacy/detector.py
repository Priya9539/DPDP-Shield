
from presidio_analyzer import AnalyzerEngine

from app.privacy.custom_recognizers import (
    aadhaar_recognizer,
    pan_recognizer,
    upi_recognizer,
)


class PIIDetector:
    def __init__(self):
        self.analyzer = AnalyzerEngine()

        # Register Indian custom PII recognizers
        registry = self.analyzer.registry

        registry.add_recognizer(aadhaar_recognizer)
        registry.add_recognizer(pan_recognizer)
        registry.add_recognizer(upi_recognizer)

    
    def detect(self, text: str):
        results = self.analyzer.analyze(
            text=text,
            language="en"
        )

        filtered_results = []

        for entity in results:
            detected_text = text[entity.start:entity.end].strip()

            # Remove common Hinglish false positives
            if entity.entity_type == "PERSON":
                if detected_text.lower() in ["meri upi id", "hai"]:
                    continue

            # Avoid URL detection overlapping with email
            if entity.entity_type == "URL":
                overlaps_email = any(
                    other.entity_type == "EMAIL_ADDRESS"
                    and entity.start >= other.start
                    and entity.end <= other.end
                    for other in results
                )

                if overlaps_email:
                    continue

            # Avoid number recognizers overlapping with phone numbers
            if entity.entity_type in [
                "UK_NHS",
                "US_BANK_NUMBER",
                "US_DRIVER_LICENSE"
            ]:
                overlaps_phone = any(
                    other.entity_type == "PHONE_NUMBER"
                    and entity.start == other.start
                    and entity.end == other.end
                    for other in results
                )

                if overlaps_phone:
                    continue

            filtered_results.append(entity)

        return filtered_results

