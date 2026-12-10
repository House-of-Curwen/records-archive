# Original field mapping audit

All original blank field labels are mapped below. Specialist fields retain their original meaning; overlapping specialist and universal values must agree. Private paths remain offline.

## Origins

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Research question | particulars.research_question |
| RECORD PARTICULARS | Earliest documented evidence | particulars.earliest_documented_evidence |
| RECORD PARTICULARS | Origin traditions | particulars.origin_traditions |
| RECORD PARTICULARS | Proposed origins | particulars.proposed_origins |
| RECORD PARTICULARS | Historical context | particulars.historical_context |
| RECORD PARTICULARS | Chronology | particulars.chronology |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Historical Period

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Period title | particulars.period_title |
| RECORD PARTICULARS | Start date | particulars.start_date |
| RECORD PARTICULARS | End date | particulars.end_date |
| RECORD PARTICULARS | Geographical scope | particulars.geographical_scope |
| RECORD PARTICULARS | Historical context | particulars.historical_context |
| RECORD PARTICULARS | Family developments | particulars.family_developments |
| RECORD PARTICULARS | Key events | particulars.key_events |
| RECORD PARTICULARS | Periodisation limitations | particulars.periodisation_limitations |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Historical Article

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Article title | particulars.article_title |
| RECORD PARTICULARS | Author | particulars.author |
| RECORD PARTICULARS | Abstract | particulars.abstract |
| RECORD PARTICULARS | Historical scope | particulars.historical_scope |
| RECORD PARTICULARS | Narrative | particulars.narrative |
| RECORD PARTICULARS | Conclusions | particulars.conclusions |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Historical Timeline Entry

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Event date | particulars.event_date |
| RECORD PARTICULARS | Date precision | particulars.date_precision |
| RECORD PARTICULARS | Event title | particulars.event_title |
| RECORD PARTICULARS | Location | particulars.location |
| RECORD PARTICULARS | Participants | particulars.participants |
| RECORD PARTICULARS | Description | particulars.description |
| RECORD PARTICULARS | Chronological uncertainty | particulars.chronological_uncertainty |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Historical Event

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Event title | particulars.event_title |
| RECORD PARTICULARS | Start date | particulars.start_date |
| RECORD PARTICULARS | End date | particulars.end_date |
| RECORD PARTICULARS | Location | particulars.location |
| RECORD PARTICULARS | Participants and roles | particulars.participants_and_roles |
| RECORD PARTICULARS | Family association | particulars.family_association |
| RECORD PARTICULARS | Description | particulars.description |
| RECORD PARTICULARS | Consequences | particulars.consequences |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Estate

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Estate name | particulars.estate_name |
| RECORD PARTICULARS | Alternative names | particulars.alternative_names |
| RECORD PARTICULARS | Historical jurisdiction | particulars.historical_jurisdiction |
| RECORD PARTICULARS | Modern location | particulars.modern_location |
| RECORD PARTICULARS | Boundaries | particulars.boundaries |
| RECORD PARTICULARS | Tenure and rights | particulars.tenure_and_rights |
| RECORD PARTICULARS | Ownership succession | particulars.ownership_succession |
| RECORD PARTICULARS | Occupants | particulars.occupants |
| RECORD PARTICULARS | History | particulars.history |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Residence

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Residence name | particulars.residence_name |
| RECORD PARTICULARS | Alternative names | particulars.alternative_names |
| RECORD PARTICULARS | Location | particulars.location |
| RECORD PARTICULARS | Building type | particulars.building_type |
| RECORD PARTICULARS | Construction dates | particulars.construction_dates |
| RECORD PARTICULARS | Architectural history | particulars.architectural_history |
| RECORD PARTICULARS | Owners | particulars.owners |
| RECORD PARTICULARS | Occupants | particulars.occupants |
| RECORD PARTICULARS | Associated estate | particulars.associated_estate |
| RECORD PARTICULARS | Current condition | particulars.current_condition |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Settlement

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Settlement name | particulars.settlement_name |
| RECORD PARTICULARS | Historical names | particulars.historical_names |
| RECORD PARTICULARS | Historical jurisdiction | particulars.historical_jurisdiction |
| RECORD PARTICULARS | Modern jurisdiction | particulars.modern_jurisdiction |
| RECORD PARTICULARS | Coordinates | particulars.coordinates |
| RECORD PARTICULARS | Settlement history | particulars.settlement_history |
| RECORD PARTICULARS | Family associations | particulars.family_associations |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Church

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Church name | particulars.church_name |
| RECORD PARTICULARS | Dedication | particulars.dedication |
| RECORD PARTICULARS | Denomination | particulars.denomination |
| RECORD PARTICULARS | Parish | particulars.parish |
| RECORD PARTICULARS | Location | particulars.location |
| RECORD PARTICULARS | Building history | particulars.building_history |
| RECORD PARTICULARS | Patronage | particulars.patronage |
| RECORD PARTICULARS | Burials and memorials | particulars.burials_and_memorials |
| RECORD PARTICULARS | Register coverage | particulars.register_coverage |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Geographical Distribution

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Region | particulars.region |
| RECORD PARTICULARS | Period | particulars.period |
| RECORD PARTICULARS | Population or group | particulars.population_or_group |
| RECORD PARTICULARS | Data source | particulars.data_source |
| RECORD PARTICULARS | Counting method | particulars.counting_method |
| RECORD PARTICULARS | Coverage | particulars.coverage |
| RECORD PARTICULARS | Distribution findings | particulars.distribution_findings |
| RECORD PARTICULARS | Limitations | particulars.limitations |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Individual

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Surname | particulars.surname |
| RECORD PARTICULARS | Given names | particulars.given_names |
| RECORD PARTICULARS | Alternative names | particulars.alternative_names |
| RECORD PARTICULARS | Recorded name variations | particulars.recorded_name_variations |
| RECORD PARTICULARS | Sex | particulars.sex |
| RECORD PARTICULARS | Birth date | particulars.birth_date |
| RECORD PARTICULARS | Birth place | particulars.birth_place |
| RECORD PARTICULARS | Baptism date | particulars.baptism_date |
| RECORD PARTICULARS | Baptism place | particulars.baptism_place |
| RECORD PARTICULARS | Death date | particulars.death_date |
| RECORD PARTICULARS | Death place | particulars.death_place |
| RECORD PARTICULARS | Burial date | particulars.burial_date |
| RECORD PARTICULARS | Burial place | particulars.burial_place |
| RECORD PARTICULARS | Father | particulars.father |
| RECORD PARTICULARS | Mother | particulars.mother |
| RECORD PARTICULARS | Siblings | particulars.siblings |
| RECORD PARTICULARS | Spouses | particulars.spouses |
| RECORD PARTICULARS | Marriage dates and places | particulars.marriage_dates_and_places |
| RECORD PARTICULARS | Children | particulars.children |
| RECORD PARTICULARS | Titles | particulars.titles |
| RECORD PARTICULARS | Occupations | particulars.occupations |
| RECORD PARTICULARS | Appointments | particulars.appointments |
| RECORD PARTICULARS | Residences | particulars.residences |
| RECORD PARTICULARS | Estates | particulars.estates |
| RECORD PARTICULARS | Family branch | particulars.family_branch |
| RECORD PARTICULARS | Biography | particulars.biography |
| RECORD PARTICULARS | Chronology | particulars.chronology |
| RECORD PARTICULARS | Coat of arms | particulars.coat_of_arms |
| RECORD PARTICULARS | Crest | particulars.crest |
| RECORD PARTICULARS | Motto | particulars.motto |
| RECORD PARTICULARS | Seals | particulars.seals |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Family

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Family name | particulars.family_name |
| RECORD PARTICULARS | Principal individuals | particulars.principal_individuals |
| RECORD PARTICULARS | Partners and unions | particulars.partners_and_unions |
| RECORD PARTICULARS | Marriage details | particulars.marriage_details |
| RECORD PARTICULARS | Children | particulars.children |
| RECORD PARTICULARS | Other household members | particulars.other_household_members |
| RECORD PARTICULARS | Relationship types | particulars.relationship_types |
| RECORD PARTICULARS | Locations | particulars.locations |
| RECORD PARTICULARS | Family history | particulars.family_history |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Family Tree

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Tree title | particulars.tree_title |
| RECORD PARTICULARS | Tree type | particulars.tree_type |
| RECORD PARTICULARS | Principal individual | particulars.principal_individual |
| RECORD PARTICULARS | Scope | particulars.scope |
| RECORD PARTICULARS | Generations | particulars.generations |
| RECORD PARTICULARS | Individuals and identifiers | particulars.individuals_and_identifiers |
| RECORD PARTICULARS | Relationship links | particulars.relationship_links |
| RECORD PARTICULARS | Uncertain links | particulars.uncertain_links |
| RECORD PARTICULARS | Text equivalent | particulars.text_equivalent |
| RECORD PARTICULARS | Diagram filename | particulars.diagram_filename |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Lineage

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Lineage title | particulars.lineage_title |
| RECORD PARTICULARS | Starting individual | particulars.starting_individual |
| RECORD PARTICULARS | Ending individual | particulars.ending_individual |
| RECORD PARTICULARS | Generational sequence | particulars.generational_sequence |
| RECORD PARTICULARS | Evidence for each relationship | particulars.evidence_for_each_relationship |
| RECORD PARTICULARS | Gaps | particulars.gaps |
| RECORD PARTICULARS | Distinction from property or title succession | particulars.distinction_from_property_or_title_succession |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Family Branch

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Branch name | particulars.branch_name |
| RECORD PARTICULARS | Earliest documented representative | particulars.earliest_documented_representative |
| RECORD PARTICULARS | Parent branch | particulars.parent_branch |
| RECORD PARTICULARS | Proposed origin | particulars.proposed_origin |
| RECORD PARTICULARS | Geographical associations | particulars.geographical_associations |
| RECORD PARTICULARS | Branch members | particulars.branch_members |
| RECORD PARTICULARS | Descent evidence | particulars.descent_evidence |
| RECORD PARTICULARS | Succession | particulars.succession |
| RECORD PARTICULARS | Heraldic associations | particulars.heraldic_associations |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Associated Family

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Family name | particulars.family_name |
| RECORD PARTICULARS | Alternative names | particulars.alternative_names |
| RECORD PARTICULARS | Historical background | particulars.historical_background |
| RECORD PARTICULARS | Curwen connections | particulars.curwen_connections |
| RECORD PARTICULARS | Association type | particulars.association_type |
| RECORD PARTICULARS | Individuals involved | particulars.individuals_involved |
| RECORD PARTICULARS | Genealogical evidence | particulars.genealogical_evidence |
| RECORD PARTICULARS | Heraldic associations | particulars.heraldic_associations |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Surname

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Surname | particulars.surname |
| RECORD PARTICULARS | Recorded forms | particulars.recorded_forms |
| RECORD PARTICULARS | Transcriptions | particulars.transcriptions |
| RECORD PARTICULARS | Normalised forms | particulars.normalised_forms |
| RECORD PARTICULARS | Language | particulars.language |
| RECORD PARTICULARS | Earliest documented occurrences | particulars.earliest_documented_occurrences |
| RECORD PARTICULARS | Proposed etymology | particulars.proposed_etymology |
| RECORD PARTICULARS | Geographical distribution | particulars.geographical_distribution |
| RECORD PARTICULARS | Transmission evidence | particulars.transmission_evidence |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Coat of Arms

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Arms title | particulars.arms_title |
| RECORD PARTICULARS | Bearer | particulars.bearer |
| RECORD PARTICULARS | Family or branch | particulars.family_or_branch |
| RECORD PARTICULARS | Jurisdiction | particulars.jurisdiction |
| RECORD PARTICULARS | Original blazon | particulars.original_blazon |
| RECORD PARTICULARS | Modern blazon | particulars.modern_blazon |
| RECORD PARTICULARS | Shield description | particulars.shield_description |
| RECORD PARTICULARS | Tinctures | particulars.tinctures |
| RECORD PARTICULARS | Charges | particulars.charges |
| RECORD PARTICULARS | Quarterings | particulars.quarterings |
| RECORD PARTICULARS | Differencing | particulars.differencing |
| RECORD PARTICULARS | Grant or confirmation | particulars.grant_or_confirmation |
| RECORD PARTICULARS | Earliest documented usage | particulars.earliest_documented_usage |
| RECORD PARTICULARS | Entitlement evidence | particulars.entitlement_evidence |
| RECORD PARTICULARS | Variations | particulars.variations |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Crest

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Crest title | particulars.crest_title |
| RECORD PARTICULARS | Associated individual | particulars.associated_individual |
| RECORD PARTICULARS | Associated family | particulars.associated_family |
| RECORD PARTICULARS | Associated branch | particulars.associated_branch |
| RECORD PARTICULARS | Heraldic jurisdiction | particulars.heraldic_jurisdiction |
| RECORD PARTICULARS | Original blazon | particulars.original_blazon |
| RECORD PARTICULARS | Modern blazon | particulars.modern_blazon |
| RECORD PARTICULARS | Description | particulars.description |
| RECORD PARTICULARS | Colours and tinctures | particulars.colours_and_tinctures |
| RECORD PARTICULARS | Heraldic elements | particulars.heraldic_elements |
| RECORD PARTICULARS | Torse | particulars.torse |
| RECORD PARTICULARS | Coronet | particulars.coronet |
| RECORD PARTICULARS | Associated coat of arms | particulars.associated_coat_of_arms |
| RECORD PARTICULARS | Associated motto | particulars.associated_motto |
| RECORD PARTICULARS | Known variations | particulars.known_variations |
| RECORD PARTICULARS | Earliest documented usage | particulars.earliest_documented_usage |
| RECORD PARTICULARS | Recorded bearers | particulars.recorded_bearers |
| RECORD PARTICULARS | Grant or confirmation | particulars.grant_or_confirmation |
| RECORD PARTICULARS | Historical usage | particulars.historical_usage |
| RECORD PARTICULARS | Evidence of entitlement | particulars.evidence_of_entitlement |
| RECORD PARTICULARS | Historical context | particulars.historical_context |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Motto

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Motto title | particulars.motto_title |
| RECORD PARTICULARS | Original wording | particulars.original_wording |
| RECORD PARTICULARS | Language | particulars.language |
| RECORD PARTICULARS | Transcription | particulars.transcription |
| RECORD PARTICULARS | Translation | particulars.translation |
| RECORD PARTICULARS | Interpretation | particulars.interpretation |
| RECORD PARTICULARS | Recorded bearer | particulars.recorded_bearer |
| RECORD PARTICULARS | Earliest documented usage | particulars.earliest_documented_usage |
| RECORD PARTICULARS | Variations | particulars.variations |
| RECORD PARTICULARS | Associated arms or crest | particulars.associated_arms_or_crest |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Historical Seal

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Seal title | particulars.seal_title |
| RECORD PARTICULARS | Attributed owner | particulars.attributed_owner |
| RECORD PARTICULARS | Matrix or impression | particulars.matrix_or_impression |
| RECORD PARTICULARS | Document association | particulars.document_association |
| RECORD PARTICULARS | Date | particulars.date |
| RECORD PARTICULARS | Material | particulars.material |
| RECORD PARTICULARS | Shape | particulars.shape |
| RECORD PARTICULARS | Dimensions | particulars.dimensions |
| RECORD PARTICULARS | Condition | particulars.condition |
| RECORD PARTICULARS | Legend | particulars.legend |
| RECORD PARTICULARS | Transcription | particulars.transcription |
| RECORD PARTICULARS | Translation | particulars.translation |
| RECORD PARTICULARS | Design | particulars.design |
| RECORD PARTICULARS | Provenance | particulars.provenance |
| RECORD PARTICULARS | Repository reference | particulars.repository_reference |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Heraldic History

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Article title | particulars.article_title |
| RECORD PARTICULARS | Period | particulars.period |
| RECORD PARTICULARS | Jurisdiction | particulars.jurisdiction |
| RECORD PARTICULARS | Historical context | particulars.historical_context |
| RECORD PARTICULARS | Heraldic developments | particulars.heraldic_developments |
| RECORD PARTICULARS | Recorded usage | particulars.recorded_usage |
| RECORD PARTICULARS | Entitlement questions | particulars.entitlement_questions |
| RECORD PARTICULARS | Narrative | particulars.narrative |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Book

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Title | particulars.title |
| RECORD PARTICULARS | Author | particulars.author |
| RECORD PARTICULARS | Editor | particulars.editor |
| RECORD PARTICULARS | Edition | particulars.edition |
| RECORD PARTICULARS | Volume | particulars.volume |
| RECORD PARTICULARS | Publisher | particulars.publisher |
| RECORD PARTICULARS | Publication place | particulars.publication_place |
| RECORD PARTICULARS | Publication year | particulars.publication_year |
| RECORD PARTICULARS | ISBN | particulars.isbn |
| RECORD PARTICULARS | Extent | particulars.extent |
| RECORD PARTICULARS | Summary | particulars.summary |
| RECORD PARTICULARS | Relevant chapters | particulars.relevant_chapters |
| RECORD PARTICULARS | Printed pages | particulars.printed_pages |
| RECORD PARTICULARS | Digital pages | particulars.digital_pages |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Academic Paper

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Paper title | particulars.paper_title |
| RECORD PARTICULARS | Authors | particulars.authors |
| RECORD PARTICULARS | Journal or conference | particulars.journal_or_conference |
| RECORD PARTICULARS | Publication date | particulars.publication_date |
| RECORD PARTICULARS | Volume | particulars.volume |
| RECORD PARTICULARS | Issue | particulars.issue |
| RECORD PARTICULARS | Pages | particulars.pages |
| RECORD PARTICULARS | DOI | particulars.doi |
| RECORD PARTICULARS | Version consulted | particulars.version_consulted |
| RECORD PARTICULARS | Abstract | particulars.abstract |
| RECORD PARTICULARS | Methodology | particulars.methodology |
| RECORD PARTICULARS | Findings | particulars.findings |
| RECORD PARTICULARS | Corrections or retractions | particulars.corrections_or_retractions |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Journal Article

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Article title | particulars.article_title |
| RECORD PARTICULARS | Author | particulars.author |
| RECORD PARTICULARS | Journal title | particulars.journal_title |
| RECORD PARTICULARS | Editor | particulars.editor |
| RECORD PARTICULARS | Publication date | particulars.publication_date |
| RECORD PARTICULARS | Volume | particulars.volume |
| RECORD PARTICULARS | Issue | particulars.issue |
| RECORD PARTICULARS | Pages | particulars.pages |
| RECORD PARTICULARS | DOI | particulars.doi |
| RECORD PARTICULARS | Version consulted | particulars.version_consulted |
| RECORD PARTICULARS | Summary | particulars.summary |
| RECORD PARTICULARS | Relevant extracts | particulars.relevant_extracts |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Newspaper Article

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Article title | particulars.article_title |
| RECORD PARTICULARS | Author | particulars.author |
| RECORD PARTICULARS | Newspaper title | particulars.newspaper_title |
| RECORD PARTICULARS | Publication date | particulars.publication_date |
| RECORD PARTICULARS | Publication place | particulars.publication_place |
| RECORD PARTICULARS | Edition | particulars.edition |
| RECORD PARTICULARS | Issue number | particulars.issue_number |
| RECORD PARTICULARS | Page number | particulars.page_number |
| RECORD PARTICULARS | Column number | particulars.column_number |
| RECORD PARTICULARS | Article summary | particulars.article_summary |
| RECORD PARTICULARS | Full transcription | particulars.full_transcription |
| RECORD PARTICULARS | Relevant extracts | particulars.relevant_extracts |
| RECORD PARTICULARS | Historical context | particulars.historical_context |
| RECORD PARTICULARS | Individuals mentioned | particulars.individuals_mentioned |
| RECORD PARTICULARS | Families mentioned | particulars.families_mentioned |
| RECORD PARTICULARS | Places mentioned | particulars.places_mentioned |
| RECORD PARTICULARS | Historical events | particulars.historical_events |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Society Publication

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Title | particulars.title |
| RECORD PARTICULARS | Author | particulars.author |
| RECORD PARTICULARS | Society | particulars.society |
| RECORD PARTICULARS | Series | particulars.series |
| RECORD PARTICULARS | Publication date | particulars.publication_date |
| RECORD PARTICULARS | Volume | particulars.volume |
| RECORD PARTICULARS | Issue | particulars.issue |
| RECORD PARTICULARS | Pages | particulars.pages |
| RECORD PARTICULARS | Editor | particulars.editor |
| RECORD PARTICULARS | Summary | particulars.summary |
| RECORD PARTICULARS | Relevant extracts | particulars.relevant_extracts |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Other Publication

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Title | particulars.title |
| RECORD PARTICULARS | Author | particulars.author |
| RECORD PARTICULARS | Publication type | particulars.publication_type |
| RECORD PARTICULARS | Publisher | particulars.publisher |
| RECORD PARTICULARS | Publication date | particulars.publication_date |
| RECORD PARTICULARS | Edition | particulars.edition |
| RECORD PARTICULARS | Pages | particulars.pages |
| RECORD PARTICULARS | Version consulted | particulars.version_consulted |
| RECORD PARTICULARS | Summary | particulars.summary |
| RECORD PARTICULARS | Relevant extracts | particulars.relevant_extracts |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Manuscript

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Work title | particulars.work_title |
| RECORD PARTICULARS | Author or compiler | particulars.author_or_compiler |
| RECORD PARTICULARS | Scribe | particulars.scribe |
| RECORD PARTICULARS | Composition date | particulars.composition_date |
| RECORD PARTICULARS | Copy date | particulars.copy_date |
| RECORD PARTICULARS | Language | particulars.language |
| RECORD PARTICULARS | Material | particulars.material |
| RECORD PARTICULARS | Extent | particulars.extent |
| RECORD PARTICULARS | Folio references | particulars.folio_references |
| RECORD PARTICULARS | Provenance | particulars.provenance |
| RECORD PARTICULARS | Summary | particulars.summary |
| RECORD PARTICULARS | Transcription | particulars.transcription |
| RECORD PARTICULARS | Translation | particulars.translation |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Archival Document

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Document title | particulars.document_title |
| RECORD PARTICULARS | Document type | particulars.document_type |
| RECORD PARTICULARS | Execution date | particulars.execution_date |
| RECORD PARTICULARS | Copy date | particulars.copy_date |
| RECORD PARTICULARS | Parties and roles | particulars.parties_and_roles |
| RECORD PARTICULARS | Place | particulars.place |
| RECORD PARTICULARS | Language | particulars.language |
| RECORD PARTICULARS | Physical description | particulars.physical_description |
| RECORD PARTICULARS | Provenance | particulars.provenance |
| RECORD PARTICULARS | Summary | particulars.summary |
| RECORD PARTICULARS | Transcription | particulars.transcription |
| RECORD PARTICULARS | Translation | particulars.translation |
| RECORD PARTICULARS | Seals | particulars.seals |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Birth Record

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Child name | particulars.child_name |
| RECORD PARTICULARS | Birth date | particulars.birth_date |
| RECORD PARTICULARS | Birth place | particulars.birth_place |
| RECORD PARTICULARS | Father | particulars.father |
| RECORD PARTICULARS | Mother | particulars.mother |
| RECORD PARTICULARS | Registration date | particulars.registration_date |
| RECORD PARTICULARS | Registration district | particulars.registration_district |
| RECORD PARTICULARS | Entry number | particulars.entry_number |
| RECORD PARTICULARS | Informant | particulars.informant |
| RECORD PARTICULARS | Informant relationship | particulars.informant_relationship |
| RECORD PARTICULARS | Certificate issue date | particulars.certificate_issue_date |
| RECORD PARTICULARS | Recorded particulars | particulars.recorded_particulars |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Death Record

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Deceased name | particulars.deceased_name |
| RECORD PARTICULARS | Death date | particulars.death_date |
| RECORD PARTICULARS | Death place | particulars.death_place |
| RECORD PARTICULARS | Recorded age | particulars.recorded_age |
| RECORD PARTICULARS | Cause of death | particulars.cause_of_death |
| RECORD PARTICULARS | Occupation | particulars.occupation |
| RECORD PARTICULARS | Registration date | particulars.registration_date |
| RECORD PARTICULARS | Registration district | particulars.registration_district |
| RECORD PARTICULARS | Entry number | particulars.entry_number |
| RECORD PARTICULARS | Informant | particulars.informant |
| RECORD PARTICULARS | Informant relationship | particulars.informant_relationship |
| RECORD PARTICULARS | Certificate issue date | particulars.certificate_issue_date |
| RECORD PARTICULARS | Recorded particulars | particulars.recorded_particulars |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Marriage Record

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Spouse one | particulars.spouse_one |
| RECORD PARTICULARS | Spouse two | particulars.spouse_two |
| RECORD PARTICULARS | Marriage date | particulars.marriage_date |
| RECORD PARTICULARS | Marriage place | particulars.marriage_place |
| RECORD PARTICULARS | Ages | particulars.ages |
| RECORD PARTICULARS | Marital status | particulars.marital_status |
| RECORD PARTICULARS | Occupations | particulars.occupations |
| RECORD PARTICULARS | Residences | particulars.residences |
| RECORD PARTICULARS | Parents | particulars.parents |
| RECORD PARTICULARS | Witnesses | particulars.witnesses |
| RECORD PARTICULARS | Officiant | particulars.officiant |
| RECORD PARTICULARS | Registration district | particulars.registration_district |
| RECORD PARTICULARS | Entry number | particulars.entry_number |
| RECORD PARTICULARS | Registration date | particulars.registration_date |
| RECORD PARTICULARS | Recorded particulars | particulars.recorded_particulars |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Baptism Record

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Child name | particulars.child_name |
| RECORD PARTICULARS | Baptism date | particulars.baptism_date |
| RECORD PARTICULARS | Birth date if recorded | particulars.birth_date_if_recorded |
| RECORD PARTICULARS | Parish | particulars.parish |
| RECORD PARTICULARS | Church | particulars.church |
| RECORD PARTICULARS | Parents | particulars.parents |
| RECORD PARTICULARS | Abode | particulars.abode |
| RECORD PARTICULARS | Occupation | particulars.occupation |
| RECORD PARTICULARS | Sponsors | particulars.sponsors |
| RECORD PARTICULARS | Officiant | particulars.officiant |
| RECORD PARTICULARS | Register entry | particulars.register_entry |
| RECORD PARTICULARS | Transcription | particulars.transcription |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Parish Marriage Record

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Spouses | particulars.spouses |
| RECORD PARTICULARS | Marriage date | particulars.marriage_date |
| RECORD PARTICULARS | Parish | particulars.parish |
| RECORD PARTICULARS | Church | particulars.church |
| RECORD PARTICULARS | Marital status | particulars.marital_status |
| RECORD PARTICULARS | Residences | particulars.residences |
| RECORD PARTICULARS | Parents | particulars.parents |
| RECORD PARTICULARS | Witnesses | particulars.witnesses |
| RECORD PARTICULARS | Officiant | particulars.officiant |
| RECORD PARTICULARS | Banns or licence | particulars.banns_or_licence |
| RECORD PARTICULARS | Register entry | particulars.register_entry |
| RECORD PARTICULARS | Transcription | particulars.transcription |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Burial Record

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Deceased name | particulars.deceased_name |
| RECORD PARTICULARS | Burial date | particulars.burial_date |
| RECORD PARTICULARS | Death date if recorded | particulars.death_date_if_recorded |
| RECORD PARTICULARS | Parish | particulars.parish |
| RECORD PARTICULARS | Church or burial ground | particulars.church_or_burial_ground |
| RECORD PARTICULARS | Age | particulars.age |
| RECORD PARTICULARS | Abode | particulars.abode |
| RECORD PARTICULARS | Officiant | particulars.officiant |
| RECORD PARTICULARS | Register entry | particulars.register_entry |
| RECORD PARTICULARS | Transcription | particulars.transcription |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Banns and Marriage Licence

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Record type | particulars.record_type |
| RECORD PARTICULARS | Intended spouses | particulars.intended_spouses |
| RECORD PARTICULARS | Banns dates | particulars.banns_dates |
| RECORD PARTICULARS | Licence date | particulars.licence_date |
| RECORD PARTICULARS | Parishes | particulars.parishes |
| RECORD PARTICULARS | Residences | particulars.residences |
| RECORD PARTICULARS | Consent | particulars.consent |
| RECORD PARTICULARS | Sureties | particulars.sureties |
| RECORD PARTICULARS | Issuing authority | particulars.issuing_authority |
| RECORD PARTICULARS | Marriage evidence separately established | particulars.marriage_evidence_separately_established |
| RECORD PARTICULARS | Transcription | particulars.transcription |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Other Parish Record

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Record type | particulars.record_type |
| RECORD PARTICULARS | Parish | particulars.parish |
| RECORD PARTICULARS | Date | particulars.date |
| RECORD PARTICULARS | Individuals | particulars.individuals |
| RECORD PARTICULARS | Roles | particulars.roles |
| RECORD PARTICULARS | Recorded particulars | particulars.recorded_particulars |
| RECORD PARTICULARS | Register entry | particulars.register_entry |
| RECORD PARTICULARS | Transcription | particulars.transcription |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Will and Codicil

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Testator | particulars.testator |
| RECORD PARTICULARS | Residence | particulars.residence |
| RECORD PARTICULARS | Execution date | particulars.execution_date |
| RECORD PARTICULARS | Codicil dates | particulars.codicil_dates |
| RECORD PARTICULARS | Death date | particulars.death_date |
| RECORD PARTICULARS | Probate date | particulars.probate_date |
| RECORD PARTICULARS | Jurisdiction | particulars.jurisdiction |
| RECORD PARTICULARS | Executors | particulars.executors |
| RECORD PARTICULARS | Beneficiaries | particulars.beneficiaries |
| RECORD PARTICULARS | Recorded relationships | particulars.recorded_relationships |
| RECORD PARTICULARS | Bequests | particulars.bequests |
| RECORD PARTICULARS | Witnesses | particulars.witnesses |
| RECORD PARTICULARS | Transcription | particulars.transcription |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Grant of Probate

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Deceased | particulars.deceased |
| RECORD PARTICULARS | Grant date | particulars.grant_date |
| RECORD PARTICULARS | Jurisdiction | particulars.jurisdiction |
| RECORD PARTICULARS | Will date | particulars.will_date |
| RECORD PARTICULARS | Executors authorised | particulars.executors_authorised |
| RECORD PARTICULARS | Estate value | particulars.estate_value |
| RECORD PARTICULARS | Conditions | particulars.conditions |
| RECORD PARTICULARS | Grant reference | particulars.grant_reference |
| RECORD PARTICULARS | Transcription | particulars.transcription |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Administration Record

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Deceased | particulars.deceased |
| RECORD PARTICULARS | Death date | particulars.death_date |
| RECORD PARTICULARS | Grant date | particulars.grant_date |
| RECORD PARTICULARS | Jurisdiction | particulars.jurisdiction |
| RECORD PARTICULARS | Administrators | particulars.administrators |
| RECORD PARTICULARS | Recorded relationships | particulars.recorded_relationships |
| RECORD PARTICULARS | Basis of grant | particulars.basis_of_grant |
| RECORD PARTICULARS | Sureties | particulars.sureties |
| RECORD PARTICULARS | Conditions | particulars.conditions |
| RECORD PARTICULARS | Transcription | particulars.transcription |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Inventory and Valuation

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Deceased or estate | particulars.deceased_or_estate |
| RECORD PARTICULARS | Inventory date | particulars.inventory_date |
| RECORD PARTICULARS | Valuers | particulars.valuers |
| RECORD PARTICULARS | Items | particulars.items |
| RECORD PARTICULARS | Original units and currency | particulars.original_units_and_currency |
| RECORD PARTICULARS | Gross or net value | particulars.gross_or_net_value |
| RECORD PARTICULARS | Coverage | particulars.coverage |
| RECORD PARTICULARS | Transcription | particulars.transcription |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Estate Administration

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Estate | particulars.estate |
| RECORD PARTICULARS | Administrator | particulars.administrator |
| RECORD PARTICULARS | Accounting period | particulars.accounting_period |
| RECORD PARTICULARS | Receipts | particulars.receipts |
| RECORD PARTICULARS | Expenses | particulars.expenses |
| RECORD PARTICULARS | Distributions | particulars.distributions |
| RECORD PARTICULARS | Beneficiaries | particulars.beneficiaries |
| RECORD PARTICULARS | Actual payments | particulars.actual_payments |
| RECORD PARTICULARS | Outstanding liabilities | particulars.outstanding_liabilities |
| RECORD PARTICULARS | Transcription | particulars.transcription |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Probate Proceedings

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Case title | particulars.case_title |
| RECORD PARTICULARS | Jurisdiction | particulars.jurisdiction |
| RECORD PARTICULARS | Dates | particulars.dates |
| RECORD PARTICULARS | Parties | particulars.parties |
| RECORD PARTICULARS | Allegations | particulars.allegations |
| RECORD PARTICULARS | Testimony | particulars.testimony |
| RECORD PARTICULARS | Findings | particulars.findings |
| RECORD PARTICULARS | Outcome | particulars.outcome |
| RECORD PARTICULARS | Transcription | particulars.transcription |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Charter and Grant

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Grantor | particulars.grantor |
| RECORD PARTICULARS | Grantee | particulars.grantee |
| RECORD PARTICULARS | Execution date | particulars.execution_date |
| RECORD PARTICULARS | Confirmation date | particulars.confirmation_date |
| RECORD PARTICULARS | Property or rights | particulars.property_or_rights |
| RECORD PARTICULARS | Tenure | particulars.tenure |
| RECORD PARTICULARS | Conditions | particulars.conditions |
| RECORD PARTICULARS | Witnesses in order | particulars.witnesses_in_order |
| RECORD PARTICULARS | Seals | particulars.seals |
| RECORD PARTICULARS | Transcription | particulars.transcription |
| RECORD PARTICULARS | Translation | particulars.translation |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Deed and Conveyance

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Parties and roles | particulars.parties_and_roles |
| RECORD PARTICULARS | Execution date | particulars.execution_date |
| RECORD PARTICULARS | Delivery date | particulars.delivery_date |
| RECORD PARTICULARS | Registration date | particulars.registration_date |
| RECORD PARTICULARS | Property | particulars.property |
| RECORD PARTICULARS | Interest conveyed | particulars.interest_conveyed |
| RECORD PARTICULARS | Consideration | particulars.consideration |
| RECORD PARTICULARS | Conditions | particulars.conditions |
| RECORD PARTICULARS | Witnesses | particulars.witnesses |
| RECORD PARTICULARS | Transcription | particulars.transcription |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Settlement and Entail

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Parties | particulars.parties |
| RECORD PARTICULARS | Execution date | particulars.execution_date |
| RECORD PARTICULARS | Property | particulars.property |
| RECORD PARTICULARS | Interests | particulars.interests |
| RECORD PARTICULARS | Beneficiaries | particulars.beneficiaries |
| RECORD PARTICULARS | Remainders | particulars.remainders |
| RECORD PARTICULARS | Conditions | particulars.conditions |
| RECORD PARTICULARS | Intended succession | particulars.intended_succession |
| RECORD PARTICULARS | Actual succession evidence | particulars.actual_succession_evidence |
| RECORD PARTICULARS | Transcription | particulars.transcription |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Lease and Tenancy

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Lessor | particulars.lessor |
| RECORD PARTICULARS | Lessee | particulars.lessee |
| RECORD PARTICULARS | Property | particulars.property |
| RECORD PARTICULARS | Execution date | particulars.execution_date |
| RECORD PARTICULARS | Commencement date | particulars.commencement_date |
| RECORD PARTICULARS | Term | particulars.term |
| RECORD PARTICULARS | Rent | particulars.rent |
| RECORD PARTICULARS | Measuring lives | particulars.measuring_lives |
| RECORD PARTICULARS | Conditions | particulars.conditions |
| RECORD PARTICULARS | Occupation evidence | particulars.occupation_evidence |
| RECORD PARTICULARS | Transcription | particulars.transcription |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Manorial Record

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Manor | particulars.manor |
| RECORD PARTICULARS | Court or record type | particulars.court_or_record_type |
| RECORD PARTICULARS | Date | particulars.date |
| RECORD PARTICULARS | Lord | particulars.lord |
| RECORD PARTICULARS | Tenants | particulars.tenants |
| RECORD PARTICULARS | Parties | particulars.parties |
| RECORD PARTICULARS | Tenure | particulars.tenure |
| RECORD PARTICULARS | Rights | particulars.rights |
| RECORD PARTICULARS | Proceedings | particulars.proceedings |
| RECORD PARTICULARS | Transcription | particulars.transcription |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Survey and Rental

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Estate | particulars.estate |
| RECORD PARTICULARS | Survey date | particulars.survey_date |
| RECORD PARTICULARS | Surveyor | particulars.surveyor |
| RECORD PARTICULARS | Tenants | particulars.tenants |
| RECORD PARTICULARS | Holdings | particulars.holdings |
| RECORD PARTICULARS | Boundaries | particulars.boundaries |
| RECORD PARTICULARS | Original units | particulars.original_units |
| RECORD PARTICULARS | Rents | particulars.rents |
| RECORD PARTICULARS | Coverage | particulars.coverage |
| RECORD PARTICULARS | Transcription | particulars.transcription |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Territorial Rights

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Territory | particulars.territory |
| RECORD PARTICULARS | Right type | particulars.right_type |
| RECORD PARTICULARS | Holder | particulars.holder |
| RECORD PARTICULARS | Granting authority | particulars.granting_authority |
| RECORD PARTICULARS | Date | particulars.date |
| RECORD PARTICULARS | Extent | particulars.extent |
| RECORD PARTICULARS | Conditions | particulars.conditions |
| RECORD PARTICULARS | Jurisdiction | particulars.jurisdiction |
| RECORD PARTICULARS | Evidence of exercise | particulars.evidence_of_exercise |
| RECORD PARTICULARS | Transcription | particulars.transcription |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Property Proceedings

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Case title | particulars.case_title |
| RECORD PARTICULARS | Jurisdiction | particulars.jurisdiction |
| RECORD PARTICULARS | Dates | particulars.dates |
| RECORD PARTICULARS | Parties | particulars.parties |
| RECORD PARTICULARS | Property | particulars.property |
| RECORD PARTICULARS | Disputed interests | particulars.disputed_interests |
| RECORD PARTICULARS | Allegations | particulars.allegations |
| RECORD PARTICULARS | Testimony | particulars.testimony |
| RECORD PARTICULARS | Findings | particulars.findings |
| RECORD PARTICULARS | Outcome | particulars.outcome |
| RECORD PARTICULARS | Transcription | particulars.transcription |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Photograph

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Image title | particulars.image_title |
| RECORD PARTICULARS | Subjects | particulars.subjects |
| RECORD PARTICULARS | Identification status | particulars.identification_status |
| RECORD PARTICULARS | Original caption | particulars.original_caption |
| RECORD PARTICULARS | Capture date | particulars.capture_date |
| RECORD PARTICULARS | Print date | particulars.print_date |
| RECORD PARTICULARS | Photographer | particulars.photographer |
| RECORD PARTICULARS | Location | particulars.location |
| RECORD PARTICULARS | Physical format | particulars.physical_format |
| RECORD PARTICULARS | Inscriptions | particulars.inscriptions |
| RECORD PARTICULARS | Provenance | particulars.provenance |
| RECORD PARTICULARS | Restoration or alteration | particulars.restoration_or_alteration |
| RECORD PARTICULARS | Alt text | particulars.alt_text |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Source Catalogue Entry

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Source title | particulars.source_title |
| RECORD PARTICULARS | Creator | particulars.creator |
| RECORD PARTICULARS | Source type | particulars.source_type |
| RECORD PARTICULARS | Edition or version | particulars.edition_or_version |
| RECORD PARTICULARS | Creation date | particulars.creation_date |
| RECORD PARTICULARS | Publication date | particulars.publication_date |
| RECORD PARTICULARS | Provenance | particulars.provenance |
| RECORD PARTICULARS | Coverage | particulars.coverage |
| RECORD PARTICULARS | Examination status | particulars.examination_status |
| RECORD PARTICULARS | Examination date and scope | particulars.examination_date_and_scope |
| RECORD PARTICULARS | Source form | particulars.source_form |
| RECORD PARTICULARS | Information origin | particulars.information_origin |
| RECORD PARTICULARS | Source dependence | particulars.source_dependence |
| RECORD PARTICULARS | Limitations | particulars.limitations |
| RECORD PARTICULARS | Assessment | particulars.assessment |
| RECORD PARTICULARS | Full citation | particulars.full_citation |
| RECORD PARTICULARS | Short citation | particulars.short_citation |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Research Investigation

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Investigation title | particulars.investigation_title |
| RECORD PARTICULARS | Research question | particulars.research_question |
| RECORD PARTICULARS | Scope | particulars.scope |
| RECORD PARTICULARS | Research plan | particulars.research_plan |
| RECORD PARTICULARS | Searches performed | particulars.searches_performed |
| RECORD PARTICULARS | Negative findings and coverage | particulars.negative_findings_and_coverage |
| RECORD PARTICULARS | Hypotheses | particulars.hypotheses |
| RECORD PARTICULARS | Evidence analysis | particulars.evidence_analysis |
| RECORD PARTICULARS | Findings | particulars.findings |
| RECORD PARTICULARS | Conclusions | particulars.conclusions |
| RECORD PARTICULARS | Next actions | particulars.next_actions |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## Research Update

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Update title | particulars.update_title |
| RECORD PARTICULARS | Update date | particulars.update_date |
| RECORD PARTICULARS | Related investigation | particulars.related_investigation |
| RECORD PARTICULARS | Previous conclusion | particulars.previous_conclusion |
| RECORD PARTICULARS | New evidence | particulars.new_evidence |
| RECORD PARTICULARS | Revised conclusion | particulars.revised_conclusion |
| RECORD PARTICULARS | Affected records | particulars.affected_records |
| RECORD PARTICULARS | Reason for revision | particulars.reason_for_revision |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |

## External Resource

| Original section | Original field | Destination |
|---|---|---|
| RECORD DETAILS | Record identifier | record.id |
| RECORD DETAILS | Record version | record.revision |
| RECORD DETAILS | Date created | record.date_created |
| RECORD DETAILS | Last updated | record.last_updated |
| RECORD PARTICULARS | Resource name | particulars.resource_name |
| RECORD PARTICULARS | Provider | particulars.provider |
| RECORD PARTICULARS | Resource type | particulars.resource_type |
| RECORD PARTICULARS | Jurisdiction | particulars.jurisdiction |
| RECORD PARTICULARS | Description | particulars.description |
| RECORD PARTICULARS | Research relevance | particulars.research_relevance |
| RECORD PARTICULARS | Official URL | particulars.official_url |
| RECORD PARTICULARS | Access arrangement | particulars.access_arrangement |
| RECORD PARTICULARS | Date link checked | particulars.date_link_checked |
| RECORD PARTICULARS | Limitations | particulars.limitations |
| SOURCE DETAILS | Source catalogue identifier | sources[].record_id |
| SOURCE DETAILS | Repository | sources[].repository |
| SOURCE DETAILS | Collection | sources[].collection |
| SOURCE DETAILS | Repository reference | sources[].repository_reference |
| SOURCE DETAILS | Original filename or archive path | sources[].original_filename (public-safe filename only; private path offline) |
| SOURCE DETAILS | Digital source URL | sources[].digital_url |
| SOURCE DETAILS | Date accessed | sources[].date_accessed |
| SOURCE DETAILS | Actual source form or version consulted | sources[].source_form |
| SOURCES AND EVIDENCE | Source references | sources[] |
| SOURCES AND EVIDENCE | Precise page folio or entry references | citations[] |
| SOURCES AND EVIDENCE | Claim and supporting citation pairs | assertions[].citation_ids + citations[] |
| SOURCES AND EVIDENCE | Conflicting evidence | research.conflicting_evidence |
| SOURCES AND EVIDENCE | Unconfirmed information | research.unconfirmed_information |
| SOURCES AND EVIDENCE | Source assessment | research.assessment |
| ASSOCIATED RECORDS | Related individuals | subjects.individuals + relationships[] |
| ASSOCIATED RECORDS | Related families | subjects.families + relationships[] |
| ASSOCIATED RECORDS | Related places | subjects.places + relationships[] |
| ASSOCIATED RECORDS | Related documents and records | relationships[] |
| ASSOCIATED RECORDS | Related publications | relationships[] |
| ASSOCIATED RECORDS | Related research investigations | research.related_investigations |
| IMAGES AND RIGHTS | Image filename | particulars.images[].filename (public-safe only) |
| IMAGES AND RIGHTS | Image description | particulars.images[].description |
| IMAGES AND RIGHTS | Image source | particulars.images[].source |
| IMAGES AND RIGHTS | Image creator | particulars.images[].creator |
| IMAGES AND RIGHTS | Image date | particulars.images[].date |
| IMAGES AND RIGHTS | Access classification | rights.access_classification |
| IMAGES AND RIGHTS | Copyright status | rights.copyright_status |
| IMAGES AND RIGHTS | Rights holder | rights.rights_holder |
| IMAGES AND RIGHTS | Publication permissions | rights.publication_permissions |
| IMAGES AND RIGHTS | Publication restrictions | rights.publication_restrictions |
| RESEARCH NOTES | Research notes | research.notes |
| RESEARCH NOTES | Outstanding questions | research.questions |
| WEBSITE IMPLEMENTATION | Website URL | website.urls |
| WEBSITE IMPLEMENTATION | Date implemented | website.date_implemented |
| WEBSITE IMPLEMENTATION | Last website revision | website.last_website_revision |
