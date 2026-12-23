from presidio_anonymizer import AnonymizerEngine
from presidio_anonymizer.entities import OperatorConfig

from app.privacy.detector import PIIDetector


class PIIMasker:
    def __init__(self):
        self.detector = PIIDetector()
        self.anonymizer = AnonymizerEngine()

    def mask(self, text: str):
        detected_entities = self.detector.detect(text)

        anonymized_result = self.anonymizer.anonymize(
            text=text,
            analyzer_results=detected_entities,
            operators={
                "DEFAULT": OperatorConfig(
                    "replace",
                    {"new_value": "[REDACTED]"}
                )
            }
        )

        return {
            "masked_text": anonymized_result.text,
            "entities_detected": [
                {
                    "type": entity.entity_type,
                    "start": entity.start,
                    "end": entity.end
                }
                for entity in detected_entities
            ]
        }