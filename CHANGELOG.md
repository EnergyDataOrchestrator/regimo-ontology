# Changelog

All notable changes to the EDO ontology repository are documented here.
Format: [Keep a Changelog](https://keepachangelog.com/); versioning: SemVer.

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
