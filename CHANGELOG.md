# Changelog

All notable changes to the EDO ontology repository are documented here.
Format: [Keep a Changelog](https://keepachangelog.com/); versioning: SemVer.

## [0.4.3] - 2026-12-04

DDD refactoring merge (`refactor/ddd` → `main`, Phases 0–3): the ontology repository becomes the single source of truth.

### Added
- `Models/regimo-schema.yaml` — the regimo interlingua LinkML schema, aligned with the PID-graph design (`core/docs/energy_research_pid_graph_schema_metadata_design.md`); generated `Structures/regimo-schema.json`, `regimo.ttl` + `Translation-Bindings/generate_regimo_ttl.py`.
- `Docs/` — internal-format spec, linkage strategy, LinkML diagrams/modelling decisions, ERD diagrams (`regimo-erd.mmd`, `madmp-erd.mmd`, `sms-erd.mmd`), and the `Docs/provenance/05_P05_S05_internal-format-json-schema-crate/` provenance crate promoted from the retired `infrastructure/fuseki-proto/inputs/`.

## [0.4.2] - 2026-12-04

Canonical ontology models as the single source of truth (REL-004 patch cut):

### Added
- `Models/madmp-edo.yaml` — the canonical maDMP LinkML schema (previously maintained as a copy under `infrastructure/fuseki-proto/inputs/linkml/`).
- `Models/pigeon-to-madmp-mapping.yaml` and `_pigeon/Translation-Bindings/pigeon-to-madmp.linkml-map.yaml` — merged from the five v2dmp/metamap iterations.

### Changed
- Transformations in the parent repo reference `schema/ontology/Models/madmp-edo.yaml`; `_pigeon` layout renamed (`pigeon-schema.yaml`, typo dir fixed); README rewritten.

## [0.1.0] - 2026-11-23

First release.

### Added
- `edo:` vocabulary consumed by the sync engine, SHACL shapes and RO-Crate generation (Project, Contact/Person, Dataset, Distribution, Funder/Funding, Sensor, MeasuredProperty).
- Pigeon (RDMO project values) → maDMP mapping spec and iterative transformation scripts (CF3-001 groundwork).
