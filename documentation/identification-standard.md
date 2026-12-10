---
document_id: HOC-RA-IS
document_type: standard
title: Record Identification Standard
version: "1.0"
date_created: "2026-12-10"
last_updated: "2026-12-10"
status: baseline_candidate
authority: House of Curwen
repository: https://github.com/House-of-Curwen/records-archive
---

# House of Curwen — Records Archive

# Record Identification Standard

**Document identifier:** HOC-RA-IS
**Version:** 1.0
**Status:** Baseline candidate — owner approval pending

## 1. Purpose

This standard establishes the identification requirements
for records maintained within the House of Curwen
Records Archive (HOC-RA).

Its purpose is to ensure that archive records and
their identifiable components remain:

- Independently identifiable.
- Unambiguously referenceable.
- Permanently associated with their assigned identifiers.
- Suitable for automated processing.
- Suitable for cross-referencing.
- Suitable for website integration.
- Suitable for historical and genealogical research.
- Suitable for future artificial intelligence integration.

## 2. Identification Principles

Archive identification shall be independent of:

- Record title.
- Record classification.
- Historical period.
- Geographical location.
- Family association.
- Acquisition status.
- Examination status.
- Research status.
- Website publication status.
- Website architecture.
- Repository hosting arrangements.

An identifier identifies an archive record.

The identifier does not independently establish
the identity, authenticity or historical accuracy
of the subject described by that record.

## 3. Permanent Record Identifier

Each accepted archive record shall receive a
permanent record identifier.

The identifier shall conform to the following format:

    HOC-RA-NNNNNN

Where:

- HOC identifies the House of Curwen.
- RA identifies the Records Archive.
- NNNNNN represents a six-digit sequential number.

The first available identifier is:

    HOC-RA-000001

The identifier HOC-RA-000000 is reserved and
shall not be assigned to an archive record.

The initial identification range extends from:

    HOC-RA-000001

to:

    HOC-RA-999999

Any future extension of this range shall require
an approved revision of this standard.

## 4. Machine-Readable Identifier Requirements

Permanent record identifiers shall be represented
as strings.

The identifier shall:

- Use uppercase alphabetic characters.
- Use the prescribed hyphen separators.
- Contain exactly six numerical digits.
- Preserve leading zeroes.
- Contain no whitespace.
- Contain no additional descriptive text.

The applicable regular expression is:

    ^HOC-RA-(?!000000)[0-9]{6}$

Identifier comparison shall use the complete
identifier string.

Identifiers shall not be converted into
unqualified numerical values.

## 5. Identifier Uniqueness

Permanent record identifiers shall be unique
across the entire Records Archive.

Separate numerical sequences shall not be
maintained for individual record types,
collections or acquisition workspaces.

A Book record and an Individual record shall
not share the same permanent identifier.

Identifier uniqueness shall be subject to
automated repository validation.

## 6. Identifier Permanence

Once assigned, a permanent record identifier
shall remain associated with that record.

The identifier shall not change because of:

- Corrections to record information.
- Changes to the record title.
- Additional source examination.
- Changes to historical interpretation.
- Changes to record status.
- Changes to record classification.
- Website publication.
- Record revision.
- Repository restructuring.

Previously assigned identifiers shall not
be reassigned to unrelated records.

## 7. Identifier Allocation

The House of Curwen project owner retains
authority over permanent identifier allocation.

Identifiers shall initially be allocated
through a single owner-controlled sequence.

Allocation shall proceed in ascending
numerical order.

An identifier shall be checked against
existing allocations before assignment.

Identifier allocation shall be recorded
in the applicable allocation register.

The highest allocated identifier shall
remain distinguishable from the highest
currently active record identifier.

Reserved, retired or otherwise unavailable
identifiers shall not be treated as available
merely because an active record file does
not exist.

Allocation gaps are permissible.

Gaps shall not be filled through the
reassignment of previously allocated identifiers.

## 8. Unassigned Records

Acquisition and research workspaces may
prepare records before permanent identifiers
have been allocated.

Unassigned record identifiers shall be
represented using the YAML null value.

Example:

    record:
      id: null

Unassigned records may be delivered to
the project owner for examination,
correction and acceptance.

Unassigned records shall not be committed
to the authoritative records directory.

Acquisition workspaces shall not invent
temporary permanent identifiers.

The owner shall assign the permanent
identifier before repository implementation.

## 9. Duplicate Identification

Before a new identifier is allocated,
the archive shall be examined for
existing records describing the same
source or historical entity.

Duplicate identification may consider:

- Record titles.
- Alternative titles.
- Personal names.
- Alternative names.
- Historical surname variations.
- Creators and authors.
- Publication dates.
- Editions and versions.
- Repository references.
- Source URLs.
- Historical dates.
- Existing record relationships.
- Other identifying information.

Similarity alone shall not establish
that two records describe the same
source or historical entity.

Where an appropriate record already exists,
additional information should ordinarily
be incorporated into that record.

Distinct editions, versions, manifestations
or historical entities may require
independent records where justified.

Uncertain duplicate identifications shall
be referred to the project owner.

## 10. Record Filenames

Individual archive record filenames shall
consist of the permanent record identifier
followed by the Markdown file extension.

Example:

    HOC-RA-000001.md

The filename shall correspond exactly
to the permanent identifier contained
within the record metadata.

Descriptive titles, dates, revision numbers
and status values shall not be appended
to permanent archive record filenames.

Record titles and descriptions shall be
maintained within the record metadata
and human-readable content.

## 11. Repository Locations

Records shall be maintained within the
appropriate archive collection directory.

Example:

    records/library/HOC-RA-000001.md

The applicable collection shall be
determined by the approved archive
classification requirements.

Record locations shall remain stable
wherever practicable.

Records shall not be relocated solely
because their lifecycle status has changed.

Where an approved classification correction
or repository restructuring requires relocation,
the permanent identifier shall remain unchanged.

The applicable indexes and record references
shall be updated accordingly.

Historical paths shall be preserved in
the record locator infrastructure where
necessary to support reference continuity.

GitHub file paths shall not be treated
as inherently permanent across relocation.

## 12. Record Locator

The archive shall maintain a machine-readable
record locator derived from individual
archive records.

The record locator shall associate each
permanent identifier with its current
repository-relative record path.

The locator may additionally include:

- Record title.
- Record type.
- Collection.
- Record availability.
- Replacement record identifier.
- Previous repository paths.

The record locator shall not independently
alter authoritative record information.

Its purpose is to support identifier-based
record discovery and resolution.

The detailed locator structure shall be
established through the applicable
indexing and schema requirements.

## 13. Record Revisions

Record revisions shall not require the
allocation of new permanent identifiers.

Revision information shall be maintained
within the record metadata and Git
version history.

A reference to a permanent record
identifier identifies the record
independently of a particular revision.

Where a particular historical revision
must be referenced, the reference may
include the applicable Git commit
or approved record revision information.

## 14. Record Consolidation

Where two or more records are subsequently
established to describe the same source
or historical entity, consolidation may
be authorised by the project owner.

The consolidation process shall:

- Identify the retained record.
- Preserve relevant source information.
- Preserve supporting citations.
- Preserve historical relationships.
- Preserve relevant revision history.
- Identify superseded record identifiers.
- Establish replacement references.

Superseded identifiers shall not be
reassigned to unrelated records.

Where appropriate and lawful, a minimal
replacement reference shall remain
available for previously assigned
identifiers.

Consolidation shall not conceal genuine
historical uncertainty or conflicting
source information.

## 15. Record Withdrawal

A record may be withdrawn where justified
by circumstances including:

- Incorrect record identification.
- Duplicate record creation.
- Copyright restrictions.
- Privacy requirements.
- Publication restrictions.
- Owner-directed withdrawal.

Withdrawal shall not make its permanent
identifier available for reassignment.

Where lawful and appropriate, the
identifier may retain a minimal
withdrawal or replacement reference.

Restricted information shall not be
preserved publicly merely to maintain
reference continuity.

The owner shall determine the appropriate
treatment of withdrawn records.

## 16. Local Component Identifiers

Individually referenceable components
within a record may receive local
component identifiers.

Local component identifiers shall
be unique within their parent record.

The initial component identifier
classifications are:

| Prefix | Component |
|---|---|
| SRC | Source |
| CIT | Citation |
| AST | Historical or genealogical assertion |
| REL | Record relationship |
| DSC | Discovered source |
| RQ | Research question |

Local component identifiers shall use
the applicable prefix followed by a
hyphen and a numerical sequence.

The numerical sequence shall contain
a minimum of three digits.

Examples:

    SRC-001
    CIT-001
    AST-001
    REL-001
    DSC-001
    RQ-001

Sequences exceeding three digits shall
retain their full numerical value.

Example:

    CIT-1000

The zero sequence shall not be assigned.

Local component identifiers shall
remain stable when components are
reordered, expanded or corrected.

Previously assigned local component
identifiers shall not be reassigned
to unrelated components.

Additional component classifications
shall require owner approval.

## 17. Fully Qualified Component References

A local component may be referenced
outside its parent record using a
fully qualified component reference.

The reference shall consist of:

1. Permanent parent record identifier.
2. Hash separator.
3. Local component identifier.

Example:

    HOC-RA-000001#AST-001

This reference identifies a specific
assertion within the identified record.

A fully qualified component reference
is a logical archive reference.

It does not necessarily constitute
a directly navigable browser URL.

Browser navigation may be supported
through separately implemented
anchors or record resolution mechanisms.

## 18. Record Relationships

Relationships between accepted archive
records shall use permanent record
identifiers.

A relationship shall not depend
exclusively on a record title,
filename or website URL.

Where a corresponding archive record
has not yet been established, the
relationship may retain an unresolved
descriptive reference.

An identifier shall not be invented
for an unresolved historical entity.

Unresolved references may subsequently
be associated with permanent identifiers
following identification and owner
acceptance.

## 19. External Identifiers

Archive records may retain identifiers
assigned by external organisations
and information systems.

These may include:

- Archival catalogue references.
- Institutional accession numbers.
- Library catalogue identifiers.
- ISBN identifiers.
- DOI identifiers.
- Authority control identifiers.
- External genealogical identifiers.
- Other documented reference systems.

External identifiers shall remain
distinguishable from permanent
House of Curwen record identifiers.

External identifiers shall retain
their originating authority or
reference system wherever possible.

An external identifier shall not
automatically establish equivalence
between historical entities.

## 20. Source and Entity Identification

A source record identifies a particular
documented source or source entity.

An individual record identifies a
particular historical or genealogical
subject as represented within the archive.

A permanent archive identifier does
not independently establish that:

- A historical person has been correctly identified.
- Two historical references concern the same person.
- A genealogical relationship has been verified.
- A historical document is authentic.
- A publication is historically accurate.
- A heraldic entitlement has been established.

Historical identification and evidential
verification remain separate research
responsibilities.

## 21. Website Integration

Permanent archive identifiers may be
used within House of Curwen website
references and source citations.

Website URLs shall remain independently
maintained within the applicable
record metadata.

Changes to website architecture
shall not require changes to
permanent archive identifiers.

The identifier may be used to
establish references between the
website and Records Archive.

Detailed website linking requirements
shall be established through the
applicable integration standard.

## 22. Automated Validation

The archive shall support automated
validation of:

- Permanent identifier syntax.
- Permanent identifier uniqueness.
- Identifier and filename correspondence.
- Record allocation consistency.
- Local component identifier syntax.
- Local component identifier uniqueness.
- Fully qualified component references.
- Record relationship references.
- Replacement record references.
- Record locator consistency.

Structural validation shall not
constitute historical verification.

Validation shall not independently
allocate identifiers without an
approved allocation mechanism.

## 23. Artificial Intelligence Requirements

Artificial intelligence systems
interacting with the archive shall:

- Preserve permanent identifiers.
- Preserve leading zeroes.
- Use existing identifiers where established.
- Distinguish local and permanent identifiers.
- Distinguish logical references from URLs.
- Preserve unresolved references.
- Identify potential duplicates.
- Avoid unsupported entity consolidation.
- Avoid independently allocating permanent identifiers.

Artificial intelligence systems shall
not infer historical relationships
solely from identifier sequences,
record proximity or shared classifications.

## 24. Allocation Automation

Future identifier allocation automation
may be implemented where it preserves:

- Identifier uniqueness.
- Sequential allocation.
- Allocation history.
- Owner authority.
- Concurrent allocation safety.
- Protection against identifier reuse.
- Repository validation requirements.

Automated allocation shall not be
introduced without owner approval.

## 25. Authority

The House of Curwen project owner
retains final authority over:

- Permanent identifier allocation.
- Record acceptance.
- Duplicate resolution.
- Record consolidation.
- Record withdrawal.
- Identifier standard amendments.
- Allocation automation.
- Repository implementation.

This standard shall become authoritative
upon formal approval by the project owner.

---

House of Curwen — Records Archive

Record Identification Standard v1.0
