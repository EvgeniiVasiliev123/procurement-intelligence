# Product and Offer Data Schema — Category-Agnostic Draft

This is a common data layer, not a final technical schema for every construction material. Select one initial product family after additional discovery, then add a category-specific attribute extension. Do not treat the current schema as evidence of technical equivalence.

## Core entities

### Material request
- request_id: stable local identifier.
- requested_name: original wording from the project/procurement request.
- category: provisional material category.
- required_quantity: decimal, nullable until known.
- required_unit: source unit.
- required_attributes: structured key/value requirements, category-specific.
- required_delivery_date: optional date.
- project/location: optional user-entered reference.
- notes and source_reference.

### Supplier
- supplier_id: stable local identifier.
- supplier_name: display name.
- website_url / source_url: reference used to find the supplier.
- categories: supported categories, if known.
- region: optional.
- contact details: optional and locally stored.
- notes and last_verified_at.

### Outreach event
- outreach_id, request_id, supplier_id.
- request_date, channel, status (planned / sent / replied / no_response / declined).
- response_date, follow_up_date, notes.
- No automatic email sending in MVP; status is user-maintained.

### Supplier offer and offer item
- offer_id, request_id, supplier_id.
- offer_date, valid_until, source_file/source_url, source_type.
- product_name_raw, supplier_article, manufacturer, category.
- package_quantity_raw, package_unit_raw, normalized_quantity and normalized_unit (nullable).
- unit_price, package_price, currency, VAT status, price date.
- availability, lead_time, minimum_order_quantity.
- delivery_cost, payment_terms, notes.
- technical_document_url, document_review_status.
- Preserve raw source values and provenance for every normalized or extracted field.

## Technical attributes
Store as category-specific key/value attributes with:
- attribute_key and display_name.
- raw_value and normalized_value.
- unit and allowed values where applicable.
- source_type (request / offer / product page / technical document / manual review).
- source_reference (URL or file/page reference).
- extraction_method and review_status (known / unknown / needs_review).
- reviewer note.

## Comparison statuses
- match: both values are known and compatible under an explicit rule.
- conflict: both values are known and incompatible.
- unknown: one or both values are missing, ambiguous or not safely interpretable.

Unknown must never be silently converted into match. A technical document URL alone does not mean its content has been reviewed.

## Commercial calculations
- Normalize package and unit prices only when package quantity, unit and currency are known.
- Compare total offer cost only when material quantity, price basis and delivery/other charges are sufficiently specified.
- Keep VAT, delivery, lead time, payment terms and minimum order visible.
- Never coerce unknown costs to zero or mix currencies without an explicit exchange-rate source/date.

## Category extension
The first category is intentionally undecided. Once selected, define required and critical attributes, units, allowed values, evidence sources and escalation rules with a domain expert. Do not retain tile-adhesive-specific fields as universal fields.
