# Record schemas v1.0 — provisional

JSON Schema Draft 2020-12. The universal schema defines shared components; each specialist schema references it and constrains the exact template fields and classification. The validator resolves schemas locally without fetching remote references.

Specialist particulars accept null, strings, numbers, booleans, structured uncertainty/date values, or arrays of those values. Images use a separate object shape. This deliberately preserves historical expressions and repeatable values; stricter per-field semantic types remain future work. Use strings for names, identifiers, dates, pagination and historical expressions. Null means unentered; an explicit information_state distinguishes unknown, not_applicable and unconfirmed. See vocabularies/evidence.json for initial controlled values. Relationship types and rights descriptions remain open text pending later standards. Do not invent historical facts to satisfy validation.

The validator checks schema structure, local identifiers, citation references, record references, filenames and collection paths. It does not establish historical accuracy, rights clearance, duplicate historical identity, allocation history, or all lifecycle dependencies. Fully qualified assertion reference resolution and withdrawn-record locator handling remain pending RA09–10. Draft templates are valid but draft records cannot enter records/. Public disclosure requires owner review.

Run from repository root: `pip install -r scripts/requirements.txt` then `python scripts/validate_records.py`. The workflow runs on pushes and pull requests. It reports failures but does not itself prevent direct commits.
