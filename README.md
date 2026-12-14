# Procurement Intelligence

Local-first procurement workflow and analytics for construction-material sourcing.

**Status:** Discovery reset / document-intake design  
**Platform:** Windows, launched locally in a browser  
**Primary user:** Construction procurement specialist  
**Initial material category:** Not selected; validate through interviews and sample cases  
**Language:** Python

## Product hypothesis

A local tool that helps a procurement specialist move from a material request to a transparent comparison of supplier offers. It supports three document roles: procurement request/specification, supplier commercial offer, and technical passport/datasheet. It extracts candidate data, preserves evidence, lets the user review it, and compares offers. The user retains the final decision.

## Intended workflow

1. Create a procurement case and upload a request/specification.
2. Review extracted items, quantities, units and technical requirements.
3. Maintain a manually curated supplier shortlist and track outreach.
4. Upload supplier offers or enter them manually.
5. Upload technical passports/datasheets or attach supplier URLs.
6. Review extracted candidate fields with source locations.
7. Normalize prices, package units, VAT, availability, lead time and delivery terms.
8. Compare offers against the request; show technical match, conflict and unknown states.
9. Make the final decision manually and export an auditable XLSX comparison.

## MVP document support

- XLSX and CSV: tabular data, sheet selection and column mapping.
- Text-based PDF: text and table extraction.
- DOCX: paragraph and table extraction.
- All three document roles: request, supplier offer, technical passport/datasheet.
- User confirms document role and reviews extracted values before they become accepted data.
- Every extracted value retains a source document and locator where available.
- Scanned/image-only PDF, OCR, legacy DOC and complex layout reconstruction are deferred.

## MVP workflow scope

- Local supplier directory, material requests and outreach tracking.
- Manual RFQ text template; user sends it independently.
- Manual offer entry and document upload.
- Field validation, raw-value preservation and provenance.
- Category-specific technical checks only after selecting the first product family.
- SQLite persistence, comparison screen and XLSX export.
- Synthetic sample data and automated tests.

## Out of scope

- Web scraping or automated supplier discovery.
- Automated email sending or inbox integrations.
- Paid APIs, external LLMs or cloud processing.
- OCR for scanned PDFs in the first release.
- ERP integrations, purchase orders or autonomous procurement decisions.
- Automatic technical equivalence decisions.
- Mobile application and support for every construction category at once.

## Technical principles

- Python 3.12+, Streamlit, Pandas, OpenPyXL, PyMuPDF, pdfplumber, python-docx, SQLAlchemy, Pydantic, Pytest and Ruff.
- Business logic remains independent from Streamlit.
- Extraction creates candidate values, not verified facts.
- Product-name similarity is a retrieval signal, not proof of equivalence.
- Unknown attributes remain unknown; critical conflicts require human review.
- A technical-document URL is a reference, not verified evidence until reviewed.
- Real supplier files remain local; public GitHub contains synthetic fixtures only.

## Research status and next steps

One interview has been completed. The respondent works across several material categories, handles sourcing weekly, and named supplier search and offer collection as the main pain. They cannot share company price lists but can share supplier technical-document links.

Next:
1. Conduct 2–3 more interviews.
2. Walk through one recent sourcing case end to end.
3. Record actual layouts for requests, offers and datasheets.
4. Select one category based on evidence.
5. Build synthetic fixtures and validate parsing before implementing advanced extraction.

See [docs/PRODUCT_SPEC.md](docs/PRODUCT_SPEC.md), [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md), [docs/ROADMAP.md](docs/ROADMAP.md), [docs/data_discovery.md](docs/data_discovery.md) and [docs/product_schema.md](docs/product_schema.md).

## Local Windows setup

1. Install Python 3.12 or newer.
2. Open PowerShell in the repository directory.
3. Create and activate a virtual environment:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

4. Install dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

5. Run the application:

```powershell
streamlit run app.py
```

## Development checks

```powershell
pytest
ruff check .
```

## Data privacy

Do not commit supplier quotations, confidential prices, customer data, personal contacts or original technical documents without permission. Keep real files local and private. Use synthetic fixtures in version control.
