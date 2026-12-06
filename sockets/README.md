# Socket ontologies

One folder per **PID source socket** (first batch, pigeon-to-regimo usability
plan Phase 4): each socket describes the knowledge it resolves from its
authority as a LinkML **source schema** here, and emits Statements in regimo
terms on the bus.

| Socket | Component (parent repo) | Authority | Schema |
|--------|--------------------------|-----------|--------|
| socket-publication | `components/socket-publication/` | DOI knowledge server (DataCite REST) | `socket-publication/doi-schema.yaml` |
| socket-publisher | `components/socket-publisher/` | ORCID public API + ROR REST API | `socket-publisher/orcid-schema.yaml`, `socket-publisher/ror-organization-schema.yaml` |
| socket-founder | `components/socket-founder/` | ROR REST API (funders) | `socket-founder/ror-funder-schema.yaml` |
| socket-instrument | `components/socket-instrument/` | PIDINST (KIT SMS, HZDR B2INST) | `socket-instrument/pidinst-schema.yaml` |

Doctrine (parent repo, `schema/README.md` + `schema/transformations/README.md`):
source schema (here) + target schema (the regimo interlingua,
`schema/target_models/regimo/`) + linkml-map (`schema/transformations/`) —
the transformation engine stays schema-agnostic.

All schemas are **stubs**: resolved-shape skeletons to be extended per slice
with verify scripts (linkml-map-seed procedure).
