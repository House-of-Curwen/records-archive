---
document_id: HOC-RA-PS
document_type: standard
title: Website Integration and Publication Standard
version: "1.0"
date_created: "2026-12-10"
last_updated: "2026-12-10"
status: baseline_candidate
authority: House of Curwen
repository: https://github.com/House-of-Curwen/records-archive
website: https://houseofcurwen.com
---

# House of Curwen — Records Archive

# Website Integration and Publication Standard

**Document identifier:** HOC-RA-PS
**Version:** 1.0
**Status:** Baseline candidate — owner approval pending

## 1. Purpose

This standard establishes the relationship between
the House of Curwen Records Archive (HOC-RA)
and the House of Curwen website.

Its purpose is to ensure that the archive and
website operate as complementary resources
while maintaining distinct responsibilities.

The standard establishes requirements for:

- Website integration.
- Archive references.
- External source references.
- Publication boundaries.
- Website implementation tracking.
- Publication readiness.
- Record revision consistency.
- Link integrity.
- Historical provenance.
- Machine-readable website associations.

## 2. Official Resources

The principal House of Curwen website is:

https://houseofcurwen.com

The House of Curwen Records Archive is:

https://github.com/House-of-Curwen/records-archive

The website is the principal public historical
publication platform.

The Records Archive is the structured documentary,
cataloguing and research infrastructure supporting
the website.

Neither resource shall be treated as an independent
replacement for the other.

## 3. Website Responsibilities

The House of Curwen website provides the
principal public presentation of:

- Historical information.
- Genealogical information.
- Historical articles.
- Family histories.
- Historical places and estates.
- Heraldic information.
- Published literature.
- Historical and archival documents.
- Photographs and artistic material.
- Research publications.
- Authorised digital reproductions.
- Downloadable historical resources.
- External historical resources.

Website presentation and implementation shall
remain subject to the approved website architecture,
documentation and publication requirements.

## 4. Records Archive Responsibilities

The Records Archive maintains:

- Structured historical records.
- Bibliographical records.
- Archival descriptions.
- Genealogical records.
- Source provenance.
- Structured citations.
- Historical assertions.
- Evidence classifications.
- Record relationships.
- Historical subject references.
- Acquisition information.
- Examination information.
- Research opportunities.
- Publication status information.
- Derived registers and indexes.

The archive shall support historical discovery,
research and website publication without
independently assuming the responsibilities
of the website.

## 5. Separation of Records and Source Material

The Records Archive shall principally contain
structured records describing historical material.

The repository shall not serve as the general
storage location for:

- Complete historical publications.
- Scanned books.
- Original archival document images.
- Historical photograph collections.
- High-resolution artwork.
- Audio recordings.
- Video recordings.
- Restricted historical material.
- Private research archives.

Such material shall remain within appropriate
owner-controlled storage, institutional
repositories or authorised website collections.

Archive records may contain lawful descriptive
information, limited quotations, transcriptions,
citations and references where appropriate.

The inclusion of such information remains
subject to copyright, privacy and publication
requirements.

## 6. Website Publication Priority

The House of Curwen website shall remain
the principal destination for public-facing
historical presentation and downloadable
historical resources.

Where corresponding website content exists,
archive records should provide direct links
to that content.

Archive records shall remain independently
useful for documentary identification,
source discovery and machine-readable research.

The archive shall not unnecessarily duplicate
complete website articles or presentations.

## 7. Permanent Archive Identification

Website integration shall use the permanent
archive identifiers established under the
Record Identification Standard.

Example:

    HOC-RA-000001

The identifier shall remain independent of:

- Website page title.
- Website page location.
- Website collection.
- Website presentation.
- Website implementation status.
- Website revision.

Changes to website architecture shall not
require changes to permanent archive identifiers.

## 8. Archive Record URLs

A public archive record may be referenced
using its GitHub repository URL.

Illustrative example:

    https://github.com/House-of-Curwen/records-archive/blob/main/records/library/HOC-RA-000001.md

The actual record path shall be obtained
from the archive Record Locator.

Record URLs shall not be constructed from
unverified assumptions about record locations.

The permanent identifier shall remain the
principal logical reference to the record.

A GitHub URL identifies a repository location
and may require amendment if the record
is subsequently relocated.

## 9. Archive Revision References

References to the current version of an
archive record may use its current main
branch repository URL.

Where an exact historical record revision
must be preserved, a Git commit-specific
URL may be used.

Revision-specific references shall use
the actual applicable Git commit identifier.

A current record URL shall not be represented
as a permanently fixed historical revision.

## 10. Website References to Archive Records

Where appropriate, website records should
identify their corresponding archive records.

A human-readable reference may contain:

    House of Curwen Records Archive
    Record: HOC-RA-000001

The permanent identifier may be accompanied
by a hyperlink to the corresponding archive
record.

The website may additionally maintain
machine-readable archive references within
its approved HTML architecture.

The precise HTML implementation shall be
determined through the website management
environment.

This standard does not independently
establish or amend website HTML templates.

## 11. Archive References to Website Content

Archive records shall maintain corresponding
website references within their structured
website metadata.

Where website content has been implemented,
the actual published URLs shall be recorded.

The Markdown body should provide appropriate
human-readable links to the corresponding
House of Curwen website content.

Website references shall distinguish:

- Intended website destinations.
- Actual published website pages.
- Related website content.
- Historical or withdrawn website locations.

A proposed website destination shall not
be represented as an implemented page.

## 12. Website Metadata Component

The universal website metadata component is:

    website:
      template_id: null
      intended_collection: null
      urls: []
      date_implemented: null
      last_website_revision: null
      implemented_record_revision: null
      notes: null

This component shall be maintained in
accordance with the applicable archive
schema and record template.

Website metadata shall remain distinguishable
from external source metadata.

## 13. Website Template Identifier

The template_id field identifies the
applicable website template established
within the House of Curwen website
record system.

Example:

    template_id: T14-A

The website template identifier shall
not be treated as the permanent archive
record identifier.

Multiple archive record types may use
the same website template identifier.

The applicable website template mapping
shall be preserved within the archive
Template Register.

Changes to website template mappings
shall require owner approval.

## 14. Intended Website Collection

The intended_collection field identifies
the planned website collection associated
with the record.

Example:

    intended_collection: /library/books/

This field establishes the intended
collection association.

It does not establish that:

- An individual website page exists.
- The collection has been implemented.
- A particular URL has been allocated.
- The record has been approved for publication.
- Website implementation has been completed.

Actual website implementation shall be
recorded separately.

## 15. Published Website URLs

The urls field shall contain actual
published House of Curwen website URLs.

Example:

    urls:
      - https://houseofcurwen.com/

The above example illustrates URL
representation only.

Individual record URLs shall be entered
only after their corresponding website
implementation has been confirmed.

Multiple URLs may be recorded where
a record is represented across multiple
website locations.

Where applicable, the primary corresponding
website URL should appear first.

External institutional and source URLs
shall not be entered as corresponding
House of Curwen website URLs.

## 16. Website Implementation Date

The date_implemented field identifies
the date on which the corresponding
website implementation was first confirmed.

The date shall use ISO 8601 calendar
date representation.

Example:

    date_implemented: "2026-12-10"

An implementation date shall not be
invented or inferred from the date
of archive record creation.

Subsequent website amendments shall
not ordinarily replace the original
implementation date.

## 17. Last Website Revision

The last_website_revision field identifies
the date of the most recent confirmed
website amendment associated with
the record.

This field shall be maintained separately
from the archive record last_updated field.

An archive record amendment shall not
automatically establish that the
website has been amended.

Where the initial website implementation
is also the most recent website revision,
the same date may be recorded in both
website date fields.

## 18. Implemented Record Revision

The implemented_record_revision field
identifies the archive record revision
associated with the most recent
confirmed website implementation.

Example:

    implemented_record_revision: 3

The value shall correspond to an
actual archive record revision.

Subsequent archive record revisions
may contain additional information
that has not been incorporated into
the website.

The implemented record revision shall
not be advanced solely because the
archive record has been amended.

## 19. Website Lifecycle Status

Website implementation status shall
be maintained using the approved
Record Lifecycle and Status Standard.

The permitted values are:

- not_assessed
- pending
- ready
- published
- update_required
- withdrawn
- not_applicable

Website status shall remain independent
of acquisition, cataloguing, examination
and research status.

Publication shall not establish that
historical research is complete.

## 20. Website Publication Readiness

A record may receive the website
status ready when:

- Applicable publication requirements
  have been assessed.
- Intended historical claims are
  adequately supported.
- Relevant uncertainties are identified.
- Source citations are available.
- Copyright and access requirements
  have been assessed.
- Privacy requirements have been assessed.
- The owner has approved preparation
  for website implementation.

Publication readiness shall not
constitute confirmation that website
implementation has occurred.

## 21. Website Implementation Workflow

The ordinary website implementation
workflow comprises:

1. Acquisition or identification of
   relevant historical material.

2. Preparation of the applicable
   structured archive record.

3. Owner review and archive acceptance.

4. Assessment of website publication
   requirements.

5. Owner approval of website readiness.

6. Transfer of the applicable record
   information to the website management
   environment.

7. Preparation of website implementation
   material using the approved website
   architecture and templates.

8. Owner-controlled website implementation.

9. Verification of actual published
   website content and URLs.

10. Amendment of the archive website
    metadata and publication status.

11. Automatic regeneration of applicable
    archive indexes.

The archive shall not independently
deploy website content.

## 22. Website Implementation Confirmation

Website status shall become published
only after implementation has been
confirmed by the project owner.

Confirmation should establish:

- The corresponding website page
  or presentation exists.
- The applicable URL is correct.
- Intended content has been implemented.
- Relevant citations are present.
- Applicable archive references
  have been incorporated.
- Publication restrictions have
  been respected.

An archive record shall not be marked
published solely because website
implementation files have been prepared.

## 23. Website Revision Requirements

Subsequent archive amendments shall
be assessed for their effect on
published website information.

Changes requiring website amendment
may include:

- Historical factual corrections.
- Genealogical corrections.
- Revised source attribution.
- Material citation corrections.
- Revised historical interpretation.
- Copyright or publication restrictions.
- Changes to published source availability.
- Material changes to published
  historical descriptions.

Where amendment is required, the
website status shall become:

    update_required

The status shall return to published
after the applicable amendment has
been implemented and confirmed.

## 24. Archive Amendments Not Requiring Website Revision

Not every archive amendment requires
a corresponding website amendment.

Examples may include:

- Additional internal cross-references.
- Additional research opportunities.
- Further examination notes.
- Additional catalogue metadata.
- Administrative record corrections.
- Additional source discovery references.
- Changes to acquisition planning.

The effect of an archive amendment
on website content shall be assessed
according to its actual significance.

## 25. External Source References

External source references shall
identify the actual source, holding
institution, catalogue entry or
reproduction consulted.

Where applicable, references should
preserve:

- Repository name.
- Collection name.
- Repository reference.
- Source title.
- Creator or author.
- Edition or version.
- Source form.
- External URL.
- Date accessed.
- Precise citation locator.

A link to the House of Curwen website
shall not replace an identifiable
external source citation.

## 26. Source Link Classification

Source references shall distinguish
between:

- Original historical sources.
- Institutional catalogue entries.
- Digital reproductions.
- Published editions.
- Transcriptions.
- Translations.
- Derivative historical accounts.
- External research resources.

The actual source form consulted
shall remain identifiable.

A catalogue entry shall not be
represented as examination of the
underlying historical material.

## 27. Link Integrity

Website and external source links
shall be recorded accurately.

Links should use HTTPS where supported
by the destination.

Existing links shall not be silently
replaced with unrelated resources.

Where a source URL becomes unavailable,
the original source identification
and repository reference shall be
preserved wherever appropriate.

Replacement URLs shall be verified
before being represented as equivalent
source locations.

A broken link shall not independently
invalidate previously documented
historical evidence.

## 28. Link Verification

Link verification may establish:

- Whether a URL is reachable.
- Whether a resource has moved.
- Whether a redirect exists.
- Whether access restrictions apply.
- Whether the expected resource
  remains available.

Automated link verification shall
not independently establish:

- Historical accuracy.
- Source authenticity.
- Copyright clearance.
- Equivalence of historical editions.
- Correctness of genealogical claims.
- Website publication approval.

Temporary access failures shall
not automatically result in removal
of source references.

## 29. Copyright and Publication Boundaries

Archive acceptance and website
publication are separate decisions.

Permission to describe a source
does not necessarily establish
permission to reproduce it.

Permission to publish material on
one platform does not necessarily
establish permission to publish it
on another platform.

Copyright, licensing, access and
privacy restrictions shall remain
independently identifiable.

Restricted material shall not be
committed to the public repository
merely because it has been acquired.

Detailed licensing and contribution
requirements shall be established
through the applicable archive policies.

## 30. Website Withdrawal

Where previously published website
content is withdrawn, the applicable
website status shall become withdrawn.

The reason for withdrawal should
be documented where appropriate
and lawful.

Historical website references may
be retained where doing so does
not conflict with privacy, copyright
or other restrictions.

Withdrawal from the website shall
not automatically require withdrawal
of the corresponding archive record.

Archive withdrawal shall remain a
separate owner-controlled decision.

## 31. Search and Public Discovery

The Records Archive may support
public discovery of the House of
Curwen website through:

- Descriptive archive record titles.
- Bibliographical information.
- Historical subject metadata.
- Source descriptions.
- Relevant website references.
- Publicly accessible indexes.
- Repository documentation.

Website links shall be relevant
to the associated archive content.

Links shall not be invented or
unnecessarily repeated solely to
influence search engine rankings.

The archive shall retain its
documentary and research purpose.

## 32. Derived Website Indexes

Website implementation indexes
shall be generated from authoritative
archive record metadata.

The applicable indexes include:

- Website Implementation Index.
- Website Update Index.

These indexes shall identify records
requiring website-related activity
according to their recorded statuses.

Derived indexes shall not independently
change publication status or establish
that implementation has occurred.

## 33. Automated Integration Boundaries

Archive automation may support:

- Website metadata validation.
- Record identifier validation.
- Website implementation indexing.
- Website update indexing.
- Link integrity assessment.
- Machine-readable record discovery.

Archive automation shall not
independently:

- Publish website content.
- Modify website architecture.
- Allocate website destinations.
- Approve historical claims.
- Approve copyright permissions.
- Confirm website implementation.
- Change owner-controlled publication
  decisions.

Any future automated website deployment
mechanism shall require separate
owner approval.

## 34. Artificial Intelligence Requirements

Artificial intelligence systems
interacting with the archive shall:

- Preserve permanent archive identifiers.
- Distinguish intended and actual URLs.
- Distinguish archive records from
  website publications.
- Distinguish external source links
  from website links.
- Preserve source provenance.
- Preserve publication restrictions.
- Identify outstanding implementation
  requirements.
- Avoid inventing website destinations.
- Avoid unsupported publication status
  amendments.

Artificial intelligence systems shall
not represent archive acceptance as
historical verification or website
publication approval.

## 35. Website Architecture Preservation

This standard shall not independently
amend:

- Website navigation.
- Website collection architecture.
- Website HTML templates.
- Website styling.
- Website JavaScript.
- Website sitemap.
- Website URL conventions.
- Website publication infrastructure.

Implementation requirements affecting
these components shall be referred
to the website management environment.

Existing approved website documentation
shall remain authoritative within
its applicable scope.

## 36. Authority

The House of Curwen project owner
retains final authority over:

- Website publication decisions.
- Archive publication decisions.
- Website implementation.
- Website architecture.
- Historical content acceptance.
- Copyright and licensing decisions.
- Website withdrawal.
- Archive withdrawal.
- Integration standard amendments.
- Future automated integration.

This standard shall become authoritative
upon formal approval by the project owner.

---

House of Curwen — Records Archive

Website Integration and Publication Standard v1.0
