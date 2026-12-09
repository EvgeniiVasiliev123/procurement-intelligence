# Procurement Intelligence

Local-first procurement workflow and analytics for construction-material sourcing.

**Status:** Discovery reset / prototype planning  
**Platform:** Windows, launched locally in a browser  
**Primary user:** Construction procurement specialist  
**Initial material category:** Not selected; validate through additional interviews and sample cases  
**Language:** Python

## Product hypothesis

A local tool that helps a procurement specialist move from a material request to a transparent comparison of supplier offers. It organizes supplier research and outreach, captures incoming offers, normalizes commercial data, highlights technical differences and unknowns, and exports a comparison. The user retains the final decision.

The first interview suggests that finding suppliers and collecting offers may be a more important pain than processing large price lists. This is a hypothesis from one respondent, not market validation.

## Intended workflow

1. Create a material request with quantity, unit, required properties and delivery date.
2. Maintain a manually curated supplier shortlist with source URLs and notes.
3. Track inquiries and responses (planned, sent, replied, no response, declined).
4. Capture offers via XLSX/CSV import or manual entry.
5. Attach product-page and technical-document URLs with review status.
6. Normalize prices, package units, VAT, availability, lead time and delivery terms.
7. Compare commercial terms and technical attributes with match, conflict and unknown explanations.
8. Review 3–5 options and make the final decision manually.
9. Export an auditable XLSX comparison.

## MVP scope

- Local supplier directory and material requests.
- Manual outreach tracking and reusable RFQ text template.
- XLSX/CSV import with preview, worksheet selection and column mapping.
- Manual offer entry.
- Row-level validation and preservation of original values.
- Common commercial-field normalization and provenance.
- Category-specific technical checks only after selecting the first product family.
- SQLite persistence, comparison screen and XLSX export.
- Synthetic sample data and automated tests.

## Out of scope

- Web scraping or automated supplier discovery.
- Automated email sending or inbox integrations.
- Paid APIs, external LLMs or cloud processing.
- ERP integrations, purchase orders or autonomous procurement decisions.
- Automatic technical equivalence decisions.
- Mobile application and support for every construction category at once.

## Technical principles

- Python 3.12+, Streamlit, Pandas, OpenPyXL, RapidFuzz, scikit-learn, SQLite, SQLAlchemy, Pydantic, Pytest and Ruff.
- Business logic remains independent from Streamlit.
- Product-name similarity is a retrieval signal, not proof of equivalence.
- Unknown attributes remain unknown; critical conflicts require human review.
- A technical-document URL is a reference, not verified evidence until reviewed.
- Real supplier files remain local; public GitHub contains synthetic fixtures only.

## Research status and next steps

One interview has been completed. The respondent works across several material categories, handles sourcing weekly, and named supplier search and offer collection as the main pain. They cannot share company price lists but can share supplier technical-document links.

Next:
1. Conduct 2–3 more interviews.
2. Walk through one recent sourcing case end to end.
3. Record actual offer formats and required comparison fields.
4. Select one repeated category based on evidence.
5. Build a synthetic end-to-end example before expanding implementation.

See [docs/PRODUCT_SPEC.md](docs/PRODUCT_SPEC.md), [docs/ROADMAP.md](docs/ROADMAP.md), [docs/data_discovery.md](docs/data_discovery.md) and [docs/product_schema.md](docs/product_schema.md).

## Local Windows setup

1. Install Python 3.12 or newer.
2. Open PowerShell in the repository directory.
3. Create and activate a virtual environment:

\`\`\`powershell
py -3.12 -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
\`\`\`

4. Install dependencies:

\`\`\`powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
\`\`\`

5. Run the application:

\`\`\`powershell
streamlit run app.py
\`\`\`

## Development checks

\`\`\`powershell
pytest
ruff check .
\`\`\`

## Data privacy

Do not commit supplier quotations, confidential prices, customer data or personal contacts. Keep any real files local and private. Use synthetic fixtures in version control.
