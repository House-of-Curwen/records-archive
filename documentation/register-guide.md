---
version: "1.0"
status: baseline_candidate
last_updated: "2026-12-10"
authority: House of Curwen
---

# Register guide — v1.0 baseline candidate

The Master Source Register indexes active, eligible records with acquired or partially_acquired status. Eligibility comes from the template register. Each principal record appears once; alternative copies belong in its source metadata. Distinct records are not automatically merged on title or URL similarity. Review possible duplicates before allocation. The previous HOC-MSR was empty and requires no entry migration.

The owner maintains `indexes/identifier-allocation-register.json`. Add an allocation object such as `{"id":"HOC-RA-000001","status":"reserved"}` before assigning an ID. Use the next number above every allocation, including retired ones. Change reserved to assigned in the same commit as the accepted record. For withdrawn or superseded records use retired; never remove allocations or reuse identifiers. These are illustrative values, not actual allocations. Retired or reserved identifiers without files remain in the locator with null paths. Optional `replacement_id` on retired allocations identifies an existing non-reserved allocation; chains must be acyclic. Optional `previous_paths` lists prior repository paths for that same identifier. Both are projected into the locator; no HTTP redirects are created. Preserve allocation history through owner review and Git history.

Run `python scripts/generate_registers.py` after installing scripts/requirements.txt. It runs existing validation before generating deterministic Markdown and JSON. Use `--check` to detect stale outputs. The separate GitHub workflow runs on main and manual dispatch, commits only generated files, and requires repository permission to write. Concurrent external pushes may cause a safe push failure; rerun the workflow. Generated data is public: ensure source metadata is suitable for public disclosure before committing. No generation timestamp is embedded, to avoid needless commits; Git history records generation changes.

Source details in JSON describe the documented source entries, not independently verified holdings. Creator/date/edition summary fields are best-effort projections; consult the principal record for complete particulars. Structural validation does not establish historical identity, acquisition or copyright clearance.

Use `--validate-only` for read-only allocation reconciliation. The Acquisition Index includes outstanding discovered sources with their originating record and local DSC identifier; linked discovery entries may overlap principal-record acquisition entries and must be reconciled by the owner.
