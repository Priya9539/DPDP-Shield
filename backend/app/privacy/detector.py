
from presidio_analyzer import AnalyzerEngine, RecognizerResult

from app.privacy.custom_recognizers import (
    aadhaar_recognizer,
    pan_recognizer,
    upi_recognizer,
)

from app.privacy.ner_detector import NERDetector


class PIIDetector:
    def __init__(self):
        self.analyzer = AnalyzerEngine()
        self.ner_detector = NERDetector()

        # Register Indian custom PII recognizers
        registry = self.analyzer.registry

        registry.add_recognizer(aadhaar_recognizer)
        registry.add_recognizer(pan_recognizer)
        registry.add_recognizer(upi_recognizer)

    def detect(self, text: str):
        # Layer 1: Presidio detection
        results = self.analyzer.analyze(
            text=text,
            language="en"
        )

        filtered_results = []

        # Collect Aadhaar detections
        aadhaar_entities = [
            entity for entity in results
            if entity.entity_type == "IN_AADHAAR"
        ]

        # Collect phone detections
        phone_entities = [
            entity for entity in results
            if entity.entity_type == "PHONE_NUMBER"
        ]

        # Collect sensitive entities
        sensitive_entities = [
            entity for entity in results
            if entity.entity_type in [
                "PHONE_NUMBER",
                "IN_AADHAAR",
                "IN_PAN",
                "IN_UPI_ID",
                "EMAIL_ADDRESS",
            ]
        ]

        for entity in results:
            detected_text = text[entity.start:entity.end].strip()
            cleaned_text = detected_text.lower().strip(" .,:;!?")

            # ----------------------------------------------
            # Final cleanup: Aadhaar word false positives
            # ----------------------------------------------
            if (
                cleaned_text in ["aadhaar", "aadhar"]
                and entity.entity_type in [
                    "PHONE_NUMBER",
                    "LOCATION",
                    "TELEPHONENUM",
                    "CITY",
                ]
            ):
                continue

            # ----------------------------------------------
            # Filter PHONE_NUMBER false positives
            # ----------------------------------------------
            if entity.entity_type == "PHONE_NUMBER":
                overlaps_aadhaar = any(
                    entity.start < aadhaar.end
                    and entity.end > aadhaar.start
                    for aadhaar in aadhaar_entities
                )

                if overlaps_aadhaar:
                    continue

                context_start = max(0, entity.start - 45)
                context_end = min(len(text), entity.end + 20)

                context = text[context_start:context_end].lower()

                aadhaar_context_words = [
                    "aadhaar",
                    "aadhar",
                    "uid",
                    "identity validation",
                    "identity verification",
                ]

                if any(
                    word in context
                    for word in aadhaar_context_words
                ):
                    continue

            # ----------------------------------------------
            # Filter PERSON false positives
            # ----------------------------------------------
            if entity.entity_type == "PERSON":
                if cleaned_text in [
                    "meri upi id",
                    "hai",
                    "email",
                ]:
                    continue

                overlaps_pan = any(
                    other.entity_type == "IN_PAN"
                    and entity.start < other.end
                    and entity.end > other.start
                    for other in results
                )

                if overlaps_pan:
                    continue

            # ----------------------------------------------
            # Filter URL overlapping with email
            # ----------------------------------------------
            if entity.entity_type == "URL":
                overlaps_email = any(
                    other.entity_type == "EMAIL_ADDRESS"
                    and entity.start >= other.start
                    and entity.end <= other.end
                    for other in results
                )

                if overlaps_email:
                    continue

            # ----------------------------------------------
            # Filter number recognizers overlapping with phone
            # ----------------------------------------------
            if entity.entity_type in [
                "UK_NHS",
                "US_BANK_NUMBER",
                "US_DRIVER_LICENSE",
            ]:
                overlaps_phone = any(
                    other.entity_type == "PHONE_NUMBER"
                    and entity.start == other.start
                    and entity.end == other.end
                    for other in results
                )

                if overlaps_phone:
                    continue

            # ----------------------------------------------
            # DATE_TIME filtering
            # ----------------------------------------------
            if entity.entity_type == "DATE_TIME":
                generic_date_terms = [
                    "today",
                    "tomorrow",
                    "quarterly",
                    "monthly",
                    "next week",
                ]

                if cleaned_text in generic_date_terms:
                    continue

                # Remove DATE_TIME detections overlapping
                # with sensitive entities
                overlaps_sensitive = any(
                    entity.start >= other.start
                    and entity.end <= other.end
                    for other in sensitive_entities
                )

                if overlaps_sensitive:
                    continue

                # Filter generic "nine tomorrow" expression
                if cleaned_text == "nine tomorrow":
                    continue

            # ----------------------------------------------
            # LOCATION filtering
            # ----------------------------------------------
            if entity.entity_type == "LOCATION":
                # Aadhaar and UID are not locations
                if cleaned_text in [
                    "aadhaar",
                    "aadhar",
                    "uid",
                ]:
                    continue

                # Remove LOCATION detections overlapping
                # with PAN, Aadhaar, or phone entities
                overlaps_sensitive = any(
                    entity.start < other.end
                    and entity.end > other.start
                    for other in results
                    if other.entity_type in [
                        "IN_PAN",
                        "IN_AADHAAR",
                        "PHONE_NUMBER",
                    ]
                )

                if overlaps_sensitive:
                    continue

                # Filter LOCATION detections matching
                # exactly with a phone number
                overlaps_phone = any(
                    entity.start == phone.start
                    and entity.end == phone.end
                    for phone in phone_entities
                )

                if overlaps_phone:
                    continue

            # ----------------------------------------------
            # Filter bank/license detections overlapping Aadhaar
            # ----------------------------------------------
            if entity.entity_type in [
                "US_BANK_NUMBER",
                "US_DRIVER_LICENSE",
            ]:
                overlaps_aadhaar = any(
                    entity.start >= aadhaar.start
                    and entity.end <= aadhaar.end
                    for aadhaar in aadhaar_entities
                )

                if overlaps_aadhaar:
                    continue

            # Add remaining Presidio detections
            filtered_results.append(entity)

        # ----------------------------------------------
        # Layer 2: BERT NER detection
        # ----------------------------------------------
        ner_entities = self.ner_detector.detect(text)

        for ner_entity in ner_entities:
            start = ner_entity["start"]
            end = ner_entity["end"]
            entity_type = ner_entity["entity_type"]

            # Filter Aadhaar word false positives from BERT NER
            detected_text = text[start:end].strip().lower().strip(" .,:;!?")

            if (
                detected_text in ["aadhaar", "aadhar"]
                and entity_type in [
                    "TELEPHONENUM",
                    "CITY",
                    "LOCATION",
                    "PHONE_NUMBER",
                ]
            ):
                continue

            # Presidio takes priority for overlapping detections
            overlaps_presidio = any(
                start < existing.end
                and end > existing.start
                for existing in filtered_results
            )

            if overlaps_presidio:
                continue

            bert_result = RecognizerResult(
                entity_type=entity_type,
                start=start,
                end=end,
                score=0.85,
            )

            filtered_results.append(bert_result)

        # Return combined detections in text order
        filtered_results.sort(
            key=lambda entity: entity.start
        )

        return filtered_results
