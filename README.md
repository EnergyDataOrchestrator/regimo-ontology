# EDO Ontology (regimo-ontology) — retired as a model home

**This submodule no longer holds models.** In the 2026-12-06 DDD
restructuration of `schema/` (model taxonomy: `source_models/` →
`rdmo_model/` → `target_models/`, see `schema/README.md`), every artefact
moved to its role-based home in the parent repository:

| was here | now lives in |
|----------|--------------|
| `Models/maDMP-model-1.2.yaml`, `Models/madmp-edo.yaml`, `Models/pigeon-to-madmp-mapping.yaml`, `Models/project_ontology.{md,owl}`, `Structures/maDMP-*.json`, `Translation-Bindings/maDMP-pre-process.py` | `schema/target_models/madmp/` |
| `Models/regimo-schema.{yaml,md}`, `Structures/regimo-schema.json`, `Translation-Bindings/generate_regimo_ttl.py`, `regimo.ttl` | `schema/target_models/regimo/` |
| `_pigeon/` (CF3-001 groundwork: Makefile, rdmo-client notebooks, sample Metadata) | `schema/source_models/pigeon/groundwork/` |

The pigeon source schema had already moved to
`schema/source_models/pigeon/pigeon-schema.yaml` (2026-12-06, earlier step).

What remains of the *retired* model home is the project metadata (README,
CHANGELOG, LICENSE) — the historical record of the ontology work. The
doctrine this submodule once carried (the domain-layering /
declarative-transformation text) is now maintained in the parent repository:
`schema/README.md` (model taxonomy), `schema/transformations/README.md`
(linkml-map paradigm FEAT-015) and
`projecting_spaces/EDO/Artefacts/03_Methods/maDMP-LinkML-Pipeline.md`.

---

# Revived (2026-12-06): the socket ontologies

The submodule has a new role: the **ontologies of the PID source sockets**.
Each socket of the first batch (pigeon-to-regimo usability plan, Phase 4,
decisions §5) describes the knowledge it resolves from its authority as a
LinkML source schema here:

| Socket | Authority | Ontology |
|--------|-----------|----------|
| `socket-publication` | DOI knowledge server (DataCite) | `sockets/socket-publication/` |
| `socket-publisher` | ORCID (persons/works) + ROR (organizations) | `sockets/socket-publisher/` |
| `socket-founder` | ROR (funders, funding awards) | `sockets/socket-founder/` |
| `socket-instrument` | PIDINST (SMS / B2INST) | `sockets/socket-instrument/` |

The statements a socket emits on the bus are expressed in **regimo terms**
(target: `schema/target_models/regimo/regimo-schema.yaml` in the parent
repository); source → interlingua transformations are declared as
linkml-maps under `schema/transformations/` (FEAT-015 paradigm — the engine
stays schema-agnostic). See `sockets/README.md`.
