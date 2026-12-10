---
document_id: HOC-RA-SS
document_type: standard
title: Record Lifecycle and Status Standard
version: "1.0"
date_created: "2026-12-10"
last_updated: "2026-12-10"
status: baseline_candidate
authority: House of Curwen
repository: https://github.com/House-of-Curwen/records-archive
---

# House of Curwen — Records Archive

# Record Lifecycle and Status Standard

**Document identifier:** HOC-RA-SS
**Version:** 1.0
**Status:** Baseline candidate — owner approval pending

## 1. Purpose

This standard establishes the record lifecycle and
status requirements of the House of Curwen
Records Archive (HOC-RA).

Its purpose is to ensure that the progress and
condition of archive records remain independently
identifiable, consistently represented and
machine-readable.

The standard supports:

- Source acquisition.
- Record preparation.
- Historical cataloguing.
- Source examination.
- Historical and genealogical research.
- Website publication.
- Record maintenance.
- Automated indexing.
- Artificial intelligence integration.

## 2. Lifecycle Principles

Archive records may develop progressively over time.

Acquisition, cataloguing, examination, research
and website publication are distinct activities.

Completion of one activity shall not automatically
establish completion of another.

A record may be accepted into the archive while
source examination or historical research remains
incomplete.

A record may be published on the website while
further examination and research remain possible.

Record status shall not independently establish
historical accuracy, authenticity, copyright
clearance or publication permission.

## 3. Replacement of Directory-Based Lifecycle Management

The original House of Curwen Research Record
System v1.0 uses directory locations to represent
stages of record preparation and implementation.

The Records Archive replaces directory-based
lifecycle management with structured status metadata.

Records shall remain at their assigned repository
locations wherever practicable.

Changes to lifecycle status shall not require
record relocation or filename amendment.

Git version history shall preserve committed
changes to record status and content.

The original Research Record System shall remain
authoritative until the applicable replacement
requirements have been approved.

## 4. Status Architecture

Each archive record shall contain a structured
status component.

The universal status component comprises:

- record
- acquisition
- cataloguing
- examination
- research
- website

Each dimension represents an independently
maintained aspect of the record lifecycle.

Example:

    status:
      record: active
      acquisition: acquired
      cataloguing: recorded
      examination: partial
      research: not_started
      website: pending

Status values shall conform to the approved
controlled vocabulary.

Status values shall not be represented using
uncontrolled descriptive text.

## 5. Record Status

The record status identifies the administrative
condition of the archive record itself.

### draft

The record has been prepared but has not been
accepted into the authoritative archive.

Draft records may be delivered to the project
owner for examination, correction and acceptance.

Draft records shall not be committed to the
authoritative records directory.

### active

The record has been accepted into the
authoritative archive by the project owner.

An active record may remain incomplete in
other lifecycle dimensions.

### superseded

The record has been replaced or consolidated
into another archive record.

Where appropriate and lawful, a replacement
reference shall be maintained.

The permanent identifier shall not be reassigned.

Ordinary record revisions shall not cause the
record to become superseded.

### withdrawn

The record has been withdrawn from active
archive use under owner authority.

Withdrawal may result from identification,
evidential, privacy, copyright, publication
or other justified requirements.

The permanent identifier shall not be reassigned.

Restricted information shall not be retained
publicly solely to preserve record continuity.

## 6. Acquisition Status

The acquisition status identifies the condition
of acquisition of the source material described
by the record.

### not_assessed

Acquisition requirements have not yet been
assessed.

### identified

The source has been identified but an
appropriate holding, copy or access location
has not been established.

### located

An appropriate holding, copy or access
location has been established.

The source has not yet been acquired.

### requested

An acquisition, reproduction or access request
has been submitted.

The request has not yet resulted in acquisition.

### partially_acquired

Only part of the identified source or intended
source material has been obtained.

The acquired portion and outstanding material
shall be documented.

### acquired

The identified source, documented reproduction
or intended source unit has been obtained
or brought under the owner's control.

The acquired form shall be documented.

Acquisition may concern physical or digital
material.

Acquisition of a reproduction shall not be
represented as acquisition of the original.

A catalogue entry, external link or search
result alone shall not constitute acquisition
of the underlying source.

### unavailable

Acquisition is presently unavailable.

The reason and relevant circumstances should
be documented where established.

This status shall not imply that acquisition
will remain permanently impossible.

### not_applicable

Source acquisition does not apply to the
particular record.

## 7. Cataloguing Status

The cataloguing status identifies the progress
of structured record preparation.

### not_started

Cataloguing has not commenced.

### in_progress

Cataloguing is underway.

Available information may be incomplete
or subject to further examination.

### recorded

Sufficient information has been documented
for the intended catalogue purpose.

Not every optional field is required to
be completed.

Missing information, uncertainty and
outstanding requirements shall remain
appropriately represented.

### reviewed

Catalogue information has undergone review
against the applicable record requirements.

Review shall not independently establish
historical verification.

### not_applicable

Cataloguing does not apply to the
particular record.

## 8. Examination Status

The examination status identifies the extent
to which underlying source material has
been examined.

### not_started

The underlying material has not been examined.

Identification or acquisition alone shall
not establish examination.

### preliminary

An initial inspection has been undertaken.

The examination may establish general
content, source form, relevance or condition.

### partial

Selected portions of the material have
been examined.

The examination scope and outstanding
portions shall be documented where applicable.

### complete

The defined examination scope has
been completed.

Completion shall be interpreted in relation
to the documented examination scope.

Completion of a selected examination
objective shall not be represented as
examination of an entire source.

Further examination may subsequently
be undertaken.

### not_applicable

Source examination does not apply to
the particular record.

## 9. Research Status

The research status identifies the progress
of substantive historical or genealogical
investigation associated with a record.

### not_started

Substantive research has not commenced.

Source acquisition, cataloguing or
preliminary examination may already
have been undertaken.

### in_progress

Substantive historical or genealogical
research is underway.

### pending_evidence

Further progress depends upon additional
evidence, source acquisition, examination
or resolution of an identified uncertainty.

Outstanding requirements should be
documented within the research component.

### reviewed

Current research findings have undergone
review.

Review does not necessarily establish
that all research objectives have been
completed or that all uncertainties
have been resolved.

### complete

A defined research objective has been
completed and accepted under the
applicable research requirements.

The completed objective shall be
identifiable within the research component.

Completion shall not imply that all
possible historical research concerning
the subject has been exhausted.

### not_applicable

Substantive research is not required
for the particular record.

## 10. Website Status

The website status identifies the condition
of corresponding House of Curwen website
implementation.

### not_assessed

Website publication requirements have
not yet been assessed.

### pending

Website implementation is intended
but has not been completed.

### ready

The record or applicable information
has been approved for website implementation.

Relevant evidence, copyright, access
and privacy requirements shall have
been assessed.

The project owner shall authorise
readiness for implementation.

### published

Corresponding website implementation
has been completed and confirmed by
the project owner.

Actual website URLs and implementation
information shall be recorded.

Publication shall not be inferred
from a proposed website destination.

### update_required

Corresponding website content exists
but requires amendment.

The reason for amendment should be
documented where applicable.

### withdrawn

Previously published corresponding
website content has been withdrawn.

Historical implementation information
may be retained where appropriate
and lawful.

### not_applicable

No corresponding website publication
is intended or required.

## 11. Status Vocabulary

The initial controlled status vocabulary is:

| Dimension | Permitted values |
|---|---|
| record | draft, active, superseded, withdrawn |
| acquisition | not_assessed, identified, located, requested, partially_acquired, acquired, unavailable, not_applicable |
| cataloguing | not_started, in_progress, recorded, reviewed, not_applicable |
| examination | not_started, preliminary, partial, complete, not_applicable |
| research | not_started, in_progress, pending_evidence, reviewed, complete, not_applicable |
| website | not_assessed, pending, ready, published, update_required, withdrawn, not_applicable |

Machine-readable vocabulary definitions shall
be maintained within the vocabularies directory.

Applicable schemas shall enforce the
permitted values for each status dimension.

Status values shall use lowercase
snake_case representation.

Display labels may be formatted for
human readability without altering
the underlying controlled values.

## 12. Initial Record Status

A newly prepared record shall ordinarily
use the following initial status structure:

    status:
      record: draft
      acquisition: not_assessed
      cataloguing: not_started
      examination: not_started
      research: not_started
      website: not_assessed

These values represent an initial template
condition rather than mandatory values
for every newly prepared record.

Actual status values shall reflect
activities already undertaken.

A record prepared from an acquired and
examined source may have acquisition
and examination statuses reflecting
those completed activities.

Status values shall not be assigned
solely from template defaults where
the actual condition is known.

## 13. Record Acceptance

Record acceptance is an administrative
decision of the project owner.

Before implementation within the
authoritative records directory:

- The record shall receive an approved
  permanent identifier.
- Applicable structural requirements
  shall be satisfied.
- Public information boundaries shall
  be assessed.
- The project owner shall accept the
  record for inclusion.

Following acceptance, the record status
shall ordinarily become active.

Acceptance does not independently
establish that examination, research
or website implementation is complete.

## 14. Status Independence

Status dimensions shall remain independent
except where explicit logical dependencies
are established.

The following conditions may legitimately
coexist:

- Acquired and not examined.
- Acquired and partially catalogued.
- Recorded and not researched.
- Recorded and partially examined.
- Examined and pending additional evidence.
- Published and partially examined.
- Published and subject to further research.
- Active and unavailable for acquisition.

An unavailable source may have an
accepted catalogue record.

A historical entity record may have
an acquisition status of not_applicable
while containing references to acquired
supporting sources.

## 15. Status Transitions

Status transitions shall reflect actual
changes in the condition of a record.

Status progression shall not be
restricted to a universally linear
sequence.

Examples of legitimate transitions include:

- identified to located
- located to requested
- requested to acquired
- unavailable to located
- recorded to in_progress
- partial to complete
- complete to partial
- reviewed to in_progress
- pending_evidence to in_progress
- pending to ready
- ready to published
- published to update_required
- update_required to published

A previously completed activity may
be reopened where new requirements,
evidence or circumstances arise.

Status changes shall not conceal
previously established information.

Git version history shall preserve
committed status transitions.

## 16. Acquisition Scope

Acquisition status shall relate to
an identifiable source or source unit.

Where a record describes multiple
source copies, editions, reproductions
or manifestations, the acquisition
condition of each relevant item
shall remain distinguishable.

The overall acquisition status shall
not conceal missing volumes, incomplete
reproductions or inaccessible portions.

Acquired form and acquisition scope
shall be documented through the
applicable source metadata.

A source discovered within another
publication shall not inherit the
acquisition status of that publication.

## 17. Examination Scope

Examination status shall be supported
by identifiable examination information
where applicable.

This may include:

- Examination date.
- Source version examined.
- Printed pages examined.
- Digital pages examined.
- Chapters or sections examined.
- Folios or entries examined.
- Examination objectives.
- Outstanding examination requirements.

Examination completion shall relate
to the documented scope.

Examination of a transcription shall
not be represented as examination
of the original document.

Examination of selected pages shall
not be represented as complete
examination of an entire publication.

## 18. Research Scope

Research status shall relate to an
identifiable research subject or objective.

A single record may contain multiple
research questions or opportunities.

Completion of one research objective
shall not automatically establish
completion of other objectives.

Individual research questions may
require their own structured status
information.

The overall research status shall
accurately represent the documented
scope of associated research.

Formal historical and genealogical
conclusions remain subject to the
applicable research requirements.

## 19. Website Revision Consistency

Website implementation shall remain
distinguishable from archive record
revision.

Where applicable, the website component
shall identify the archive record
revision associated with the most
recent confirmed implementation.

A subsequent archive revision shall
not automatically establish that
website content requires amendment.

Changes to internal references,
cataloguing details or research
opportunities may have no effect
on published website content.

Where an archive amendment affects
published website information,
the website status shall become
update_required until the applicable
amendment has been implemented
and confirmed.

The project owner retains authority
over website implementation and
publication decisions.

## 20. Rights and Access Independence

Copyright, licensing, access and
publication permission shall be
represented independently within
the rights component.

The following shall remain distinct:

- Public availability.
- Lawful access.
- Acquisition.
- Copyright status.
- Reproduction permission.
- Publication permission.
- Archive record acceptance.
- Website publication.

Acquired material shall not automatically
be treated as authorised for reproduction
or publication.

Public domain status shall not
independently establish unrestricted
access to a particular reproduction.

A publicly accessible source may
remain subject to copyright or
institutional restrictions.

## 21. Unknown and Inapplicable Conditions

Status values shall describe the
actual condition of the applicable
activity.

The value not_applicable shall only
be used where the activity does not
apply to the record.

It shall not be used to represent
an activity that has not commenced
or has not been assessed.

The values not_assessed and not_started
shall retain their distinct meanings.

Unknown historical information shall
be represented through the applicable
record metadata requirements rather
than through invented status values.

Required status dimensions shall
not be omitted from accepted records.

## 22. Superseded and Withdrawn Records

Superseded and withdrawn records shall
remain distinguishable from active
records within applicable indexes.

Where lawful and appropriate,
replacement or withdrawal references
shall be retained.

Historical identifiers shall not
be reassigned.

Sensitive or restricted information
shall not be preserved publicly
solely for lifecycle continuity.

Minimal replacement or withdrawal
references may require a specialised
record representation.

The applicable schema and indexing
requirements shall define the
treatment of these representations.

## 23. Status-Based Indexing

Archive indexes may provide filtered
views based on lifecycle status.

These may include:

- Acquired sources.
- Located but unacquired sources.
- Outstanding acquisition requests.
- Partially acquired sources.
- Records awaiting cataloguing.
- Sources awaiting examination.
- Partially examined sources.
- Outstanding research opportunities.
- Research awaiting additional evidence.
- Records awaiting website implementation.
- Published records.
- Published records requiring updates.

Status-based indexes shall be derived
from authoritative record metadata.

Indexes shall not independently
alter record statuses.

## 24. Master Source Register Integration

The Master Source Register shall
distinguish acquired sources from
unacquired discoveries.

Records with an acquisition status
of acquired may qualify for inclusion
within the acquired source register.

Partially acquired sources shall
remain explicitly distinguishable
from fully acquired sources.

Records describing identified,
located, requested or unavailable
sources may be included within
separate discovery or acquisition
opportunity indexes.

Discovered sources encountered within
existing records shall not automatically
be represented as acquired sources.

The applicable indexing standard
shall establish detailed inclusion
and deduplication requirements.

## 25. Automated Validation

Archive validation shall support
assessment of:

- Required status dimensions.
- Permitted controlled values.
- Record acceptance requirements.
- Identifier and record status consistency.
- Applicable examination scope information.
- Applicable research scope information.
- Website publication references.
- Replacement and withdrawal references.
- Explicit logical status dependencies.

Automated validation shall not
independently establish that an
activity has actually been completed.

Structural validity shall not
constitute historical verification
or publication authorisation.

## 26. Artificial Intelligence Requirements

Artificial intelligence systems
interacting with the archive shall:

- Preserve independent status dimensions.
- Use approved controlled status values.
- Distinguish discovery from acquisition.
- Distinguish acquisition from examination.
- Distinguish cataloguing from research.
- Distinguish examination from verification.
- Distinguish publication from completion.
- Preserve documented examination scope.
- Preserve documented research scope.
- Identify outstanding acquisition and
  research opportunities.
- Avoid unsupported status progression.

Artificial intelligence systems shall
not independently represent records
as accepted, approved for publication
or implemented on the website.

Proposed status amendments shall
remain subject to owner acceptance.

## 27. Vocabulary Maintenance

Status vocabulary changes shall be
version-controlled.

New values, revised definitions
and removed values shall require
owner approval.

Changes shall be assessed against:

- Existing archive records.
- Record templates.
- Validation schemas.
- Generated indexes.
- Repository automation.
- Website integration.
- Artificial intelligence integrations.

Existing values shall not be silently
redefined.

Where migration is required, the
applicable migration requirements
shall be documented.

## 28. Authority

The House of Curwen project owner
retains final authority over:

- Record acceptance.
- Record withdrawal.
- Record consolidation.
- Research conclusion acceptance.
- Website readiness approval.
- Website implementation confirmation.
- Status vocabulary amendments.
- Lifecycle standard amendments.
- Repository implementation.

This standard shall become authoritative
upon formal approval by the project owner.

---

House of Curwen — Records Archive

Record Lifecycle and Status Standard v1.0
