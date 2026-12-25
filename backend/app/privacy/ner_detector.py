
import re
from transformers import pipeline


class NERDetector:
    def __init__(self, model_path="backend/dpdp_shield_ner_final"):
        self.ner_pipeline = pipeline(
            "token-classification",
            model=model_path,
            tokenizer=model_path,
            aggregation_strategy="simple"
        )

        self.person_false_positive_words = {
            "aadhaar",
            "aadhar",
            "dhaar",
            "dha",
            "aa",
            "uid",
            "id",
        }

        self.phone_false_positive_words = {
            "aa",
            "dha",
            "dhaar",
        }

    def detect(self, text):
        if not text or not isinstance(text, str):
            return []

        predictions = self.ner_pipeline(text)
        detected_entities = []

        # Find Aadhaar/Aadhar words in the original text
        aadhaar_matches = list(
            re.finditer(r"\b(?:aadhaar|aadhar)\b", text, re.IGNORECASE)
        )

        for entity in predictions:
            entity_type = entity.get("entity_group", "").upper()
            entity_text = entity.get("word", "").strip()
            start = entity.get("start")
            end = entity.get("end")
            score = entity.get("score", 0.0)

            if not entity_text or start is None or end is None:
                continue

            cleaned_text = re.sub(
                r"[^a-zA-Z]",
                "",
                entity_text
            ).lower()

            # Filter false PERSON detections overlapping Aadhaar
            if entity_type in {
                "PERSON",
                "PER",
                "GIVENNAME",
                "SURNAME",
            }:
                if cleaned_text in self.person_false_positive_words:
                    continue

                overlaps_aadhaar = any(
                    start < match.end() and end > match.start()
                    for match in aadhaar_matches
                )

                if overlaps_aadhaar:
                    continue

            # Filter false PHONE detections overlapping Aadhaar
            if entity_type in {
                "TELEPHONENUM",
                "PHONE",
                "PHONE_NUMBER",
            }:
                if cleaned_text in self.phone_false_positive_words:
                    overlaps_aadhaar = any(
                        start < match.end() and end > match.start()
                        for match in aadhaar_matches
                    )

                    if overlaps_aadhaar:
                        continue

            detected_entities.append({
                "entity_type": entity_type,
                "text": entity_text,
                "start": start,
                "end": end,
                "score": float(score),
            })

        return detected_entities
