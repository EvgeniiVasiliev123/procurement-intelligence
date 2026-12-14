# Procurement and Document Data Schema

This schema defines the category-agnostic business layer and document evidence layer. Category-specific technical attributes are added only after selecting the first product family.

## Procurement case
- case_id: stable local identifier.
- title, project_reference, status, created_at, updated_at.
- Groups one request, supplier outreach, offers and evidence documents.

## Material request and request item
- request_id, case_id.
- requested_name_raw, category, requested_article/manufacturer if known.
- required_quantity, required_unit, required_delivery_date.
- required_attributes: category-specific key/value requirements.
- source_document_id and source_locator.
- notes and review status.
- request_item_id, request_id, sequence_number and item-level fields.

## Supplier
- supplier_id, supplier_name, website_url/source_url, categories, region, contact details, notes, last_verified_at.
- Contact details are local-only and optional.

## Outreach event
- outreach_id, case_id, request_id, supplier_id.
- request_date, channel, status (planned / sent / replied / no_response / declined).
- response_date, follow_up_date, notes.
- User-maintained in MVP; no automatic email sending.

## Supplier offer and offer item
- offer_id, case_id, request_id, supplier_id.
- offer_date, valid_until, source_document_id/source_url, source_type.
- offer_item_id, offer_id, product_name_raw, supplier_article, manufacturer, category.
- package_quantity_raw, package_unit_raw, normalized_quantity and normalized_unit (nullable).
- unit_price, package_price, currency, VAT status, price date.
- availability, lead_time, minimum_order_quantity.
- delivery_cost, payment_terms, notes.
- technical_document_url and document_review_status.
- Preserve raw source values and provenance for every normalized or extracted field.

## Source document
- document_id, case_id, original_filename, file_extension, mime_type, file_size, checksum_sha256.
- document_role: request, supplier_offer, technical_document, other.
- storage_path (local, outside repository), uploaded_at, parser_name, parser_version.
- parse_status: queued, parsed, partial, needs_ocr, unsupported, failed.
- related_supplier_id / request_id / offer_id are optional shortcuts; authoritative links live in a relation table.
- Original files stay local and are never committed to Git.

## Document relation
- relation_id, document_id, target_type (case, request_item, supplier, offer_item, product).
- target_id, relation_type, confirmation_status (suggested, confirmed, rejected).
- created_at, confirmed_at, notes.
- Matching text alone creates at most a suggested relation; user confirms it.

## Document extraction
- extraction_id, document_id, extracted_text (nullable), extracted_tables (structured JSON or normalized rows), parser_metadata, created_at.
- Store enough raw extraction to reproduce review; avoid storing duplicate binary content in the database if file storage is sufficient.

## Extracted field
- extracted_field_id, extraction_id, entity_type, entity_local_id (nullable until confirmed).
- field_key, raw_value, normalized_candidate, unit_candidate.
- source_locator: sheet/cell/table row, PDF page/table/row, DOCX paragraph/table/row.
- extraction_method, parser_version.
- review_status: extracted_unreviewed, confirmed, corrected, rejected, unknown.
- reviewed_at, reviewer_note.
- Confirmed values are copied/mapped into business entities while retaining the extraction record as evidence.

## Technical attributes
Store as category-specific key/value attributes with:
- attribute_key and display_name.
- raw_value and normalized_value.
- unit and allowed values where applicable.
- source_document_id, source_locator, source_type (request / offer / technical_document / manual).
- extraction_method and review_status.
- reviewer note.

## Comparison statuses
- match: both values are known and compatible under an explicit rule.
- conflict: both values are known and incompatible.
- unknown: one or both values are missing, ambiguous or not safely interpretable.
Unknown must never be silently converted into match. A technical-document URL alone does not mean its content has been reviewed.

## Commercial calculations
- Normalize package and unit prices only when package quantity, unit and currency are known.
- Compare total offer cost only when material quantity, price basis and delivery/other charges are sufficiently specified.
- Keep VAT, delivery, lead time, payment terms and minimum order visible.
- Never coerce unknown costs to zero or mix currencies without an explicit exchange-rate source/date.

## Category extension
Once a first category is selected, define required and critical attributes, units, allowed values, evidence sources and escalation rules with a domain expert. Do not treat generic document extraction as proof of technical equivalence.
