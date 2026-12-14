# Architecture

## Guiding principles
- Local-first: source documents, offers and supplier data are processed/stored on the Windows machine.
- Evidence-first: extracted values retain document and location provenance.
- Human-in-the-loop: extraction produces candidates; users confirm or correct them.
- Explainable: comparisons show why offers are candidates and which fields conflict or are unknown.
- Conservative: no automatic product equivalence, canonical merge or supplier award.
- Layered: Streamlit is a UI adapter; business rules live in testable Python modules.
- Discovery-led: keep the first product category open until interviews and sample cases justify a choice.

## Logical workflow
Procurement case → request/specification document → extracted request items → user review → supplier shortlist/outreach → supplier offer documents → technical passport/datasheet documents → extraction/review → normalization → offer-to-request linking → commercial and technical comparison → human decision → SQLite history → XLSX export.

## Document ingestion pipeline
1. Register file metadata and calculate checksum.
2. User selects document role: request, supplier_offer or technical_document.
3. Validate extension, size and basic file integrity.
4. Route to format-specific parser.
5. Extract text/tables and source locators (sheet/cell/table row, PDF page/table, DOCX paragraph/table).
6. Run deterministic field extractors to propose candidate values.
7. Persist raw extraction and candidate fields as unreviewed.
8. Show preview; user confirms, edits or rejects each candidate.
9. Create/update canonical business records only from confirmed values.
10. Keep source-document relationships and audit history.

No file parser should directly create a confirmed offer or technical attribute. Extraction and business validation are separate stages.

## Target modules
- core/document_registry.py: document metadata, roles, checksums and status.
- core/file_parser.py: XLSX/CSV parsing and existing tabular import support.
- core/pdf_parser.py: text and table extraction from text-based PDF.
- core/word_parser.py: paragraphs and tables from DOCX.
- core/document_router.py: extension/role routing and parser orchestration.
- core/extraction/: deterministic extractors for request, commercial offer and technical attributes.
- core/extraction_review.py: review-state transitions and provenance.
- core/data_validator.py: schema and row-level validation.
- core/normalizer.py: names, text, package quantities and supported units.
- core/unit_converter.py: explicit, tested unit conversions.
- core/offer_comparator.py: compare commercial fields and expose missing values.
- core/matching_engine.py: candidate retrieval, attribute comparison and ranking after category selection.
- core/price_calculator.py: comparable unit prices and total offer cost when inputs permit.
- database/: SQLAlchemy models, SQLite connection and repositories.
- services/: orchestration for documents, requests, suppliers, outreach, offers, comparison and export.
- pages/: Streamlit UI pages for case workspace, document intake/review, requests, suppliers, outreach, offers and comparison.

## Initial persistence entities
- procurement_cases
- material_requests and request_items
- suppliers and outreach_events
- offers and offer_items
- source_documents
- document_extractions (raw extracted text/table payload and parser metadata)
- extracted_fields (candidate field, raw value, normalized candidate, locator, extraction method, review status)
- product_attributes
- comparison_decisions
- offer_history

## Document roles and relationships
A procurement case groups the request, suppliers, offers and technical evidence. A source document has one primary role, while a confirmed relation table links it to a case, request item, offer item, supplier or product. Do not infer document ownership solely from a matching product name. Store the relation's confirmation status and user/time audit fields.

## Provenance contract
Every extracted or normalized value should retain:
- source_document_id or explicit manual-entry source;
- locator: sheet/cell/table row, PDF page/table, DOCX paragraph/table, or URL;
- raw_value and normalized_value;
- extraction_method and parser version;
- review_status: extracted_unreviewed, confirmed, corrected, rejected or unknown;
- reviewed_by/reviewed_at when available;
- reviewer note.

A technical-document URL is a reference only. If the document has not been downloaded and parsed locally, no attributes may be claimed as extracted from it.

## Format support and boundaries
- XLSX/CSV: tabular parsing, worksheet selection, column mapping and row validation.
- Text-based PDF: PyMuPDF for text/page extraction; pdfplumber for table extraction where useful.
- DOCX: python-docx for paragraphs and tables.
- Scanned/image-only PDF: detect low/no text and mark needs_ocr; OCR is deferred from first release.
- Legacy DOC, password-protected/encrypted files, images, CAD/BIM and complex layout reconstruction are out of scope initially.
- Parsers must fail visibly and safely; no silent empty imports.

## Matching evaluation
Start with deterministic rules and RapidFuzz after a product category is selected. Add TF-IDF character n-grams as a retrieval baseline if it improves candidate discovery. Manually label product pairs before comparing methods. Evaluate candidate retrieval separately from human-confirmed final decisions. Consider supervised models only when the labeled dataset is large and representative enough.

## Security boundary
Never upload real supplier price lists, quotations or technical documents to external APIs. Public fixtures must be synthetic or based on permitted public sources. Local database, uploaded files and exports are ignored by Git. No web scraping or automated email sending in the MVP.
