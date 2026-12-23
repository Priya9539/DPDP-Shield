
from presidio_analyzer import Pattern, PatternRecognizer  # type: ignore[import-not-found]


# Aadhaar: 12 digits, optionally separated into groups
aadhaar_recognizer = PatternRecognizer(
    supported_entity="IN_AADHAAR",
    patterns=[
        Pattern(
            name="aadhaar_grouped",
            regex=r"\b\d{4}[ -]\d{4}[ -]\d{4}\b",
            score=0.85,
        ),
        Pattern(
            name="aadhaar_contiguous",
            regex=r"\b\d{12}\b",
            score=0.75,
        ),
    ],
)


# PAN: 5 letters + 4 digits + 1 letter
pan_recognizer = PatternRecognizer(
    supported_entity="IN_PAN",
    patterns=[
        Pattern(
            name="pan_format",
            regex=r"\b[A-Z]{5}[0-9]{4}[A-Z]\b",
            score=0.90,
        ),
    ],
)


# UPI ID: common Indian UPI handles
upi_recognizer = PatternRecognizer(
    supported_entity="IN_UPI_ID",
    patterns=[
        Pattern(
            name="upi_id",
            regex=(
                r"\b[a-zA-Z0-9._-]{2,}"
                r"@(okaxis|oksbi|okhdfcbank|okicici|ybl|"
                r"paytm|axl|ibl|upi|apl|sbi|hdfcbank)\b"
            ),
            score=0.85,
        ),
    ],
)
