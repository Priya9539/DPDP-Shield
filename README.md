🛡️ DPDP-Shield
Privacy-Aware AI Middleware for Secure LLM Applications

DPDP-Shield is a privacy-focused middleware designed to protect Personally Identifiable Information (PII) in user prompts before they are transmitted to Large Language Models (LLMs). It leverages NLP-based entity recognition and automated data masking to reduce the exposure of sensitive information in AI-powered applications.

The project aims to bridge the gap between Generative AI capabilities and data privacy by providing a reusable privacy layer for AI chatbots and enterprise applications.


🚀 Key Features

PII Detection:Detects sensitive entities such as names, email addresses, and phone numbers using Microsoft Presidio and spaCy.
Automated Data Masking:Replaces detected sensitive information with configurable placeholders.
Privacy-Aware Middleware: Designed to sanitize user prompts before external LLM processing.
Entity-Level Inspection:Identifies detected PII categories and their positions in the input text.
REST API Integration:FastAPI-based endpoints for integrating privacy protection into AI applications.
LLM Integration:Planned integration with Google Gemini for privacy-aware AI conversations.
Privacy Inspector Dashboard:Planned interface to visualize detected entities and masked prompts.


System Architecture

flowchart TD
    A[User Prompt] --> B[PII Detection Engine]
    B --> C[Entity Recognition]
    C --> D[PII Masking]
    D --> E[Sanitized Prompt]
    E --> F[LLM Application]
    F --> G[AI Response]
    G --> H[User]

🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| PII Detection | Microsoft Presidio |
| NLP Engine | spaCy |
| AI Integration | Google Gemini API - Planned |
| Frontend | React.js, TypeScript, Tailwind CSS - Planned |
| Database | PostgreSQL - Planned |
| Testing | Pytest - Planned |
| Version Control | Git, GitHub |

📂 Project Structure

DPDP-Shield/
│
├── backend/
│   ├── app/
│   │   └── privacy/
│   │       ├── detector.py
│   │       └── masker.py
│   │
│   └── test_run.py
│
├── .gitignore
└── README.md

💻 Current Implementation

The initial implementation provides PII detection and masking using Microsoft Presidio and spaCy.

Example

Input Prompt

text
My name is Priya Gupta. My email is priya@gmail.com.
My phone number is 9876543210.

Masked Output

text
My name is [REDACTED]. My email is [REDACTED].
My phone number is [REDACTED].

Detection Results

The system identifies detected entities, their categories, and character positions within the input text.


⚙️ Installation and Setup

1. Clone the Repository

bash
git clone https://github.com/Priya9539/DPDP-Shield.git
cd DPDP-Shield


2. Create a Virtual Environment

bash
cd backend
python -m venv venv

3. Activate the Environment

Windows PowerShell

powershell
.\venv\Scripts\activate

4. Install Dependencies

bash
pip install presidio-analyzer presidio-anonymizer spacy fastapi


5. Download the spaCy Model

bash
python -m spacy download en_core_web_lg


6. Run the PII Masking Test

bash
python test_run.py

🔮 Roadmap

- [x] Initial PII detection using Microsoft Presidio
- [x] Automated PII masking
- [x] Entity-level detection results
- [ ] FastAPI REST endpoints
- [ ] Google Gemini API integration
- [ ] Interactive React privacy inspector
- [ ] Custom Indian PII recognizers
- [ ] Privacy analytics dashboard
- [ ] PostgreSQL integration
- [ ] API key authentication
- [ ] Docker-based deployment
- [ ] Automated unit and integration testing

🔐 Privacy Considerations

DPDP-Shield is designed around the principle of minimizing sensitive data exposure.

- Sensitive prompts should be sanitized before being sent to external AI services.
- Original prompts should not be unnecessarily logged or persisted.
- API credentials should be stored securely using environment variables.
- Detection and masking accuracy should be evaluated before production deployment.

The current implementation is a development prototype and does not yet provide a complete production-grade privacy guarantee.

