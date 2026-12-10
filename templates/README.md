# Record templates

Provisional conversion of Research Record System v1.0. Use the register to select a specialist template. Copy it; never edit the master to create a record. Keep the identifier null until owner allocation. All templates are drafts, not accepted records. Provisional schema validation is available; see ../schemas/README.md.

## Filling fields

Null means not entered or researched. Empty arrays mean no entries recorded. For explicit uncertainty use a structured object with value, information_state (unknown, not_applicable, unconfirmed), and where appropriate precision, qualifier, original_expression and citation_ids. Preserve exact historical dates as strings. Specialist fields are initially null; use arrays for repeatable information and structured objects for dates or uncertain values. Specialist fields use the provisional flexible value types described in the schema documentation. Keep overlapping particulars and universal metadata consistent.

## Repeatable components

Use local identifiers from the identification standard. The following are illustrative shapes, not actual entries.

```yaml
sources:
  - id: SRC-001
    record_id: null
    title: null
    creator: null
    repository: null
    collection: null
    repository_reference: null
    edition: null
    source_form: null
    original_filename: null
    digital_url: null
    date_accessed: null
    acquisition_status: not_assessed
    acquired_form: null
    provenance: null
    dependence: null
    limitations: []
    notes: null
citations:
  - id: CIT-001
    source_id: SRC-001
    printed_pages: null
    digital_pages: null
    folio: null
    entry: null
    section: null
    other_locator: null
    full_citation: null
    short_citation: null
    notes: null
assertions:
  - id: AST-001
    statement: null
    classification: null
    verification_status: null
    citation_ids: []
    related_record_ids: []
    conflicting_assertion_refs: []
    original_wording: null
    transcription: null
    translation: null
    interpretation: null
    notes: null
relationships:
  - id: REL-001
    relationship_type: null
    target_record_id: null
    target_label: null
    evidence_status: null
    citation_ids: []
    notes: null
subjects:
  individuals:
    - name: null
      record_id: null
      citation_ids: []
      notes: null
discovered_sources:
  - id: DSC-001
    title: null
    creator: null
    source_type: null
    date: null
    repository: null
    collection: null
    repository_reference: null
    citation_ids: []
    digital_url: null
    acquisition_status: identified
    record_id: null
    relevance: null
    notes: null
research:
  questions:
    - id: RQ-001
      question: null
      status: not_started
      citation_ids: []
      related_record_ids: []
      evidence_required: []
      findings: null
      notes: null
particulars:
  images:
    - filename: null
      description: null
      source: null
      creator: null
      date: null
```

Use the same subject entry shape for all subject categories. Do not publish private paths, restricted images or confidential notes. Source-register eligibility is provisional and does not establish acquisition. See [field mapping](field-mapping-audit.md) and [template register](template-register.md).
