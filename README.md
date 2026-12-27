🛡️ DPDP-Shield
Privacy-Aware AI Middleware for Secure LLM Applications

DPDP-Shield is a privacy-focused middleware designed to detect, mask, and manage Personally Identifiable Information (PII) in user data. It leverages Microsoft Presidio, NLP-based entity recognition, and a custom Named Entity Recognition (NER) model to identify sensitive information and reduce privacy risks in AI-powered applications.

The system provides secure REST APIs for PII detection and masking, consent management, and user data erasure. It also incorporates API key authentication, rate limiting, and security audit logging to strengthen data protection.

The project aims to bridge the gap between Generative AI applications and data privacy by providing a reusable privacy protection layer aligned with data minimization principles.

Key Features

- PII Detection:Detects sensitive entities using Microsoft Presidio, spaCy, and a custom NER model.
- Indian PII Recognition: Supports detection of Indian identifiers such as Aadhaar, PAN, and UPI IDs using custom recognizers.
- Automated Data Masking Replaces sensitive information with configurable redaction placeholders.
- Entity-Level Inspection:Identifies detected PII categories and their character positions.
- REST API Integration:Provides FastAPI endpoints for PII detection, masking, consent management, and data erasure.
- Consent Management:Records and retrieves user consent using PostgreSQL.
- Data Erasure:Implements user-specific consent record erasure functionality.
- API Key Authentication:Protects sensitive API endpoints from unauthorized access.
- Rate Limiting:Restricts excessive API requests to mitigate abuse.
- Security Audit Logging:Records security events using rotating log files.
- Automated Testing:Includes Pytest tests for API functionality, authentication, and rate limiting.

System Architecture

flowchart TD
    A[User Request] --> B[FastAPI Backend]
    D --> E[PII Detection Engine]
    E --> F[Presidio and Custom NER]
    F --> G[PII Masking]
    G --> H[Sanitized Output]
    B --> I[Consent Management]
    I --> J[PostgreSQL Database]
    B --> K[Data Erasure]
    B --> L[Security Audit Logging]

Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| PII Detection | Microsoft Presidio |
| NLP | spaCy |
| Custom NER | Hugging Face Transformers |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| API Security | API Key Authentication |
| Rate Limiting | SlowAPI |
| Logging | Python Logging, RotatingFileHandler |
| Testing | Pytest, FastAPI TestClient |
| Version Control | Git, GitHub |

Example

Input

My name is Priya Gupta.
My email is priya@gmail.com.
My phone number is 9876543210.

Masked Output

My name is [REDACTED].
My email is [REDACTED].
My phone number is [REDACTED].

Detection Results

The system identifies sensitive entities, their categories, and character positions within the input text.

API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/health` | Health check |
| POST | `/detect` | Detect PII in text |
| POST | `/mask` | Mask detected PII |
| POST | `/consent` | Record user consent |
| GET | `/consent/{user_id}` | Retrieve user consent records |
| DELETE | `/erase/{user_id}` | Erase user consent records |

Protected endpoints require API key authentication through the `X-API-Key` header.

Installation and Setup

1. Clone the Repository

git clone https://github.com/Priya9539/DPDP-Shield.git
cd DPDP-Shield

2. Create a Virtual Environment

powershell
cd backend
python -m venv venv


3. Activate the Environment

powershell
.\venv\Scripts\activate

4. Install Dependencies

Install the project's dependencies using the dependency file if available:

powershell
pip install -r requirements.txt

5. Configure Environment Variables

Configure the required environment variables for the API key and PostgreSQL database connection.

Do not commit API keys or database credentials to GitHub.

6. Run the FastAPI Application

powershell
uvicorn main:app --reload

7. Access API Documentation

Open:
text
http://127.0.0.1:8000/docs

🧪 Testing

DPDP-Shield includes automated API and security tests using Pytest.

Current test coverage includes:

- API endpoint functionality
- PII detection and masking
- Consent management
- Data erasure
- API key authentication
- Rate limiting

Current test result: 15 tests passed.

Run the tests using:

powershell
pytest -v test_api.py

🔮 Roadmap

- [x] PII detection using Microsoft Presidio
- [x] Automated PII masking
- [x] Custom Indian PII recognizers
- [x] Custom NER model integration
- [x] FastAPI REST endpoints
- [x] PostgreSQL consent management
- [x] User data erasure
- [x] API key authentication
- [x] Rate limiting
- [x] Security audit logging
- [x] Automated API and security testing
- [ ] Retrieval-Augmented Generation (RAG) integration
- [ ] LLM-powered privacy assistant
- [ ] Interactive privacy inspector dashboard
- [ ] Docker-based deployment

🔐 Privacy Considerations

DPDP-Shield is designed around the principle of minimizing sensitive data exposure.

- Sensitive data should be masked before being transmitted to external AI services.
- Original prompts should not be unnecessarily logged or persisted.
- API credentials should be securely stored using environment variables.
- Detection and masking accuracy should be evaluated before production deployment.
- The current implementation is a development prototype and does not provide a complete production-grade privacy guarantee.
