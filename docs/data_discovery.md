# Supplier, Procurement and Document Discovery

## Purpose
Validate the product hypothesis and document-ingestion scope before committing to a construction-material category. Current evidence comes from one interview only.

## Interview evidence (one respondent)
- Procurement tasks occur weekly.
- The respondent works across blocks/bricks/wall materials, finishing materials, dry mixes, insulation/waterproofing, construction equipment and other categories.
- Main stated pain: finding suppliers and collecting offers.
- For unfamiliar materials, 5–10 supplier inquiries may be sent; replies can take 2–3 days.
- At least three offers are normally compared; the preferred output is a list of 3–5 options with explanations.
- Lowest price does not automatically win; quality/technical fit matters.
- The respondent cannot provide company price lists, but can provide links to supplier technical documents.
- This is a single qualitative interview; do not generalize to the whole market.

## Document roles and formats to investigate
| Role | Typical contents | Candidate formats |
|---|---|---|
| Request/specification | Requested items, quantity, unit, required properties, deadline | XLSX, DOCX, text-PDF |
| Supplier offer/quotation | Product, article, price, package, VAT, stock, delivery, terms | XLSX, CSV, DOCX, text-PDF |
| Technical passport/datasheet | Manufacturer, product identity, technical properties, usage limits | DOCX, text-PDF, supplier URL |

For each example, record whether the PDF is text-based or scanned, whether tables span pages, whether the document is password-protected, and whether values are selectable/copyable.

## Next research steps
- Interview 2–3 additional procurement specialists from different construction firms.
- Ask each respondent to walk through one recent purchase from request to decision.
- Record frequency, number of suppliers contacted, time spent, response delays and document formats.
- Ask which steps are painful enough to justify a separate tool.
- Determine whether users can share public links, redacted sample documents or synthetic examples.
- Identify the most repeated material category before defining category-specific attributes.

## Case-study capture template
| Field | What to record |
|---|---|
| Request / material | Original wording and required specification |
| Category | Material family |
| Quantity / unit | Required quantity and unit |
| Required date | Deadline or delivery window |
| Supplier search | Where and how suppliers are found |
| Suppliers contacted | Count and selection criteria |
| Response time | Time from inquiry to response |
| Offer format | Email, PDF, XLSX, CSV, website, other |
| Technical documents | URL, document type, date and reviewed status |
| Comparison criteria | Price, quality, availability, lead time, delivery, payment |
| Decision rationale | Why the chosen offer won; why alternatives lost |
| Manual effort | Approximate time by step |
| Failure / uncertainty | Missing data, substitution, quality issue, delay |

## Document sample audit
For each permitted public or synthetic document, record:
- Role, format, page/sheet count and language.
- Text-based or scanned PDF.
- Presence of tables, merged cells, multi-page tables, headers/footers.
- Fields expected and whether they are visible in text extraction.
- Source locator available (sheet/cell, PDF page/table, DOCX paragraph/table).
- Parsing result, warnings and manually checked extraction quality.

## Supplier offer data audit
When sample offers or public examples become available, record supplier key, source URL, offer date/validity, product/article/manufacturer, package quantity/unit, price/currency/VAT, availability, lead time, minimum order, delivery, payment terms and technical document reference.

## Synthetic data
Create fabricated requests, supplier offers and technical datasheets in XLSX/CSV, text-PDF and DOCX. Include different layouts, tables, paragraphs, missing/ambiguous values, multi-page PDF and at least one scanned-PDF-like unsupported fixture. Clearly label every fixture synthetic.

## Privacy
Do not commit confidential supplier offers, company names, customer details, personal contacts or commercially sensitive prices. Real files stay local and private. Use public links only when their terms permit use; otherwise create synthetic examples.
