---
version: "1.0"
status: approved
last_updated: "2026-12-10"
authority: House of Curwen
---

# Archive User Guide — v1.0 (approved baseline)

## Authority and scope

The owner approves standards, allocations, record acceptance, purchases and publication. The Records Archive stores public structured metadata and narrative, not original historical files. The website is the principal publication destination. HOC-RA v1.0 supersedes the original Research Record System for archive record preparation; existing approved website requirements remain authoritative. Resolve conflicts with the owner; do not invent templates or historical conclusions.

## Acquisition workflow

1. Consult the live Master Source Register, Record Catalogue, Source Discovery Index and principal records. A static snapshot may be stale. Compare editions, copies and provenance; do not merge on name alone.
2. Identify and lawfully obtain material where possible. Preserve original files separately in the owner's offline archive. Record access restrictions separately from copyright and publication permissions.
3. Select the registered specialist template. If none fits, refer the gap to the owner; a source catalogue entry may document discovery without pretending to be a specialist record.
4. Copy the template as UTF-8 Markdown. Preserve YAML structure and matching narrative. Leave unentered values null; use explicit information states for investigated unknowns, unconfirmed values and inapplicable fields. Do not invent dates, identities or identifiers.
5. Record actual sources, precise citations, attributed assertions, subject mentions, relationships, discovered sources and examination scope. Keep discovery, acquisition, cataloguing, examination, research and website status distinct. Record unresolved evidence and rights limitations. See the Citation Standard.
6. Deliver the draft and any lawfully acquired material to the owner. Acquisition chats work independently with the owner; CA00 is activated only as needed. No parallel manual register or mandatory reporting layer is required.
7. The owner checks for duplicates, assigns the next unused permanent identifier, accepts the record and commits it at `records/<collection>/<id>.md` with the corresponding allocation entry. Do not publish drafts, restricted material, credentials or private paths.
8. Run validation and verify GitHub Actions and generated registers. Correct the principal record, never the generated indexes. A failed workflow requires correction or rerun; a successful workflow does not prove historical accuracy.
9. Website preparation and deployment follow the approved website documentation and HOC-WCIM. Only record actual verified URLs, implementation dates and implemented revisions after owner confirmation. Keep website status independent of examination completion.

## Maintenance and preservation

Retain identifiers and local references across revisions; increment record revision and update the revision date when changing accepted content. Keep Git history and independent offline backups of repository snapshots and original material. GitHub is not the sole preservation mechanism. Never reuse retired identifiers. Use owner-approved replacement references and previous paths where appropriate; do not preserve restricted information publicly merely for continuity. Review rights and privacy before every public commit; public Git history may retain deleted content.

## Validation

Install `scripts/requirements.txt`. Run `python scripts/generate_registers.py --validate-only` for read-only structural and allocation checks. Run `python scripts/generate_registers.py` to regenerate locally and `--check` to verify generated outputs. The main branch workflow writes generated indexes automatically. Do not upload original PDFs or deployment ZIPs. Concurrent external pushes may require rerunning generation. Consult the Register Guide for allocation details.

## Limitations

Flexible specialist fields require human semantic review. No automatic identity merging, identifier allocation, historical truth determination or rights clearance is provided. Visual and artistic template gaps require owner-directed extension. A private reporting contact remains to be designated by the owner.

## Baseline transition and limitations

Following owner acceptance on 10 December 2026, HOC-RA v1.0 replaces the original TXT Research Record System for archive record preparation and the original empty manual HOC-MSR for acquired-source indexing. Retain both offline as historical references. Website standards and HOC-WCIM remain separately authoritative. The live repository is the current record reference; a baseline ZIP is a dated fallback, not a live register.

The approved baseline retains 57 specialist templates. Visual/artistic and institution-specific extensions require owner direction. Flexible field semantics, overlapping metadata, source identity, rights and historical accuracy require human review. Replacement references are logical, not HTTP redirects; historical allocation non-reuse depends on owner review. Discovered-source acquisition entries may overlap principal records. Concurrent pushes may require rerunning generation. Large-scale performance, exhaustive specialist semantics and multi-record replacement tests have not been established. A private reporting route remains an owner decision.
