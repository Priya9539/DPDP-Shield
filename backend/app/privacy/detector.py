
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
            
            # Remove common false positives from PERSON detection
            if entity.entity_type == "PERSON":
                cleaned_text = detected_text.lower().strip(" .,:;!?")

                # Filter common words incorrectly detected as names
                if cleaned_text in [
                    "meri upi id",
                    "hai",
                    "email",
                ]:
                    continue

                # Filter PERSON detections overlapping with PAN
                overlaps_pan = any(
                    other.entity_type == "IN_PAN"
                    and entity.start < other.end
                    and entity.end > other.start
                    for other in results
                )

                if overlaps_pan:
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

            # Remove generic relative date false positives
            if entity.entity_type == "DATE_TIME":
                if detected_text.lower() in ["today", "tomorrow"]:
                    continue

            # Avoid DATE_TIME detections overlapping with sensitive entities
            if entity.entity_type == "DATE_TIME":
                overlaps_sensitive_entity = any(
                    other.entity_type in [
                        "PHONE_NUMBER",
                        "IN_AADHAAR",
                        "IN_PAN",
                        "IN_UPI_ID",
                    ]
                    and entity.start >= other.start
                    and entity.end <= other.end
                    for other in results
                )

                if overlaps_sensitive_entity:
                    continue

            # Remove LOCATION detections overlapping with PAN
            if entity.entity_type == "LOCATION":
                overlaps_pan = any(
                    other.entity_type == "IN_PAN"
                    and entity.start >= other.start
                    and entity.end <= other.end
                    for other in results
                )

                if overlaps_pan:
                    continue

            # Remove bank/license detections overlapping with Aadhaar
            if entity.entity_type in [
                "US_BANK_NUMBER",
                "US_DRIVER_LICENSE",
            ]:
                overlaps_aadhaar = any(
                    other.entity_type == "IN_AADHAAR"
                    and entity.start >= other.start
                    and entity.end <= other.end
                    for other in results
                )

                if overlaps_aadhaar:
                    continue

            filtered_results.append(entity)

        return filtered_results
