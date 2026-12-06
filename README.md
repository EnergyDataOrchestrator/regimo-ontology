# EDO Ontology (regimo-ontology)

Semantic source of truth for the EDO data models: the RDA maDMP 1.2 standard,
the EDO working subset derived from it, and the Pigeon (RDMO project values)
transformation groundwork.

## Domain layering: sources → RDMO → maDMP → regimo

EDO assumes **many sources, one interlingua**. Every source is a questionary
— a set of questions/attributes captured in RDMO — and every such set is
transformable into the **standard RDMO domain**. From there the canonical
chain is fixed:

    questionary (RDMO questions/attributes)
        → RDMO standard domain
        → maDMP (RDA DMP standard)
        → regimo (the EDO interlingua)

Layer by layer:

1. **Source layer** — the questionaries (e.g. Pigeon, SMS, spreadsheet
   columns). Each one's question/attribute set is expressed in RDMO terms,
   so the standard RDMO domain is the pivot every source normalises to.
2. **RDMO standard domain** — RDMO's own domain model (questions,
   attributes, option sets). Anything a questionary can ask has a home
   here.
3. **maDMP** — the RDA maDMP 1.2 exchange standard (`Models/`
   `maDMP-model-1.2.yaml`, EDO subset `madmp-edo.yaml`).
4. **regimo** — the interlingua (`Models/regimo-schema.yaml`, serialised as
   `regimo.ttl`). All DMPs converge here; downstream sockets/consumers only
   ever see regimo.

**How a transformation is described — and what executes it.** Every
transformation between two layers is fully described by three declarative
artefacts: a **LinkML description of the source schema**, a **LinkML
description of the target schema**, and a **linkml-map
TransformationSpecification** (`map.linkml-map.yaml`) describing the mapping
between them. The software realising the transformation is a **generic
driver**: it is agnostic to the source and target schemas — it reads whatever
map it is given and needs no code change when a new source, target, or mapping
is added (see `schema/transformations/README.md`, paradigm FEAT-015).

This layering drives the **schema folder restructuration**. Target state:

```
schema/
  ontology/          # interlingua + standards (regimo, maDMP) — this folder
  domains/rdmo/      # the standard RDMO domain schema (the pivot layer)
  sources/<source>/  # one folder per source questionary, RDMO-domain form
  transformations/   # linkml-map specs chaining layer → layer
```

Current state (restructured 2026-12-06, doctrine applied): the folder tree
matches the target layout — `schema/domains/rdmo/` (pivot, schema to be
authored), `schema/sources/pigeon/` (canonical questionary; variants
dc-core / kit-open / zenodo / oep are attribute families within the pigeon
domain), and the chain transformations `pigeon__to__rdmo` (to be authored),
`pigeon__to__madmp` (to be re-authored declaratively) and
`madmp__to__regimo` (fully declarative, CF2-004 rules P1–P47). The former
direct-to-regimo shortcuts (`sms__to__regimo`, `columns__to__regimo`) and
the driver-entangled `answers__to__madmp` were **removed** — their
transformation knowledge lived outside linkml/linkml-map (driver assembly,
engine-level adaptation), which the paradigm forbids; recover them from git
history and re-express that knowledge inside the maps of the chain. The
`PreviewTransformationScreen` (rdmo-questionary TUI) is the tool for
reviewing any of these maps side-by-side: source schema left, target schema
right, the spec's derivation steps below.

## Contents

* `Models/`
  * `maDMP-model-1.2.yaml` — full RDA maDMP 1.2 reference model (generated
    from the JSON Schema, see the pipeline below).
  * `madmp-edo.yaml` — **EDO maDMP subset, canonical copy** (single source of
    truth for the round trip; target schema of
    `schema/transformations/pigeon__to__madmp/`, source schema of
    `schema/transformations/madmp__to__regimo/`). The copy under
    `infrastructure/fuseki-proto/inputs/linkml/` is legacy.
  * `pigeon-to-madmp-mapping.yaml` — Pigeon (RDMO project values) → maDMP
    design mapping (slot-level `map_to` paths).
  * `project_ontology.md` / `project_ontology.owl` — maDMP ER diagram (Mermaid)
    and OWL serialisation of the research-project ontology.
* `Structures/`
  * `maDMP-schema-1.2.json` — authoritative RDA maDMP 1.2 JSON Schema source.
  * `maDMP-schema-normalised-lifted.json` — normalised variant (see pipeline).
* `Translation-Bindings/`
  * `maDMP-pre-process.py` — JSON-Schema → schema-automator pre-processing
    (OneOf normalisation, `$defs` flattening, array reification); generates the
    normalised-lifted structure from which `Models/maDMP-model-1.2.yaml` was
    generated.
* `Docs/` — **promoted to the EDO vault** (`projecting_spaces/EDO/Artefacts/`,
  2026-12-06): card deliverable fragments (internal-format-spec,
  linkage-strategy, linkml-diagrams + `.mmd` sources,
  linkml-modelling-decisions) → `07_Fragments/`; the generated model
  diagram `maDMP-model-1.2.puml` → `02_Models/`; the exemplified linked
  instance → `04_Instantiations/`; the pipeline documentation →
  `03_Methods/maDMP-LinkML-Pipeline.md`; the provenance RO-Crate →
  `09_ROCrates/05_P05_S05_internal-format-json-schema-crate/`. The folder
  no longer exists here.
* `_pigeon/` — CF3-001 groundwork sandbox. The pigeon source schema now
  lives canonically in `schema/sources/pigeon/pigeon-schema.yaml` and the
  v2dmp transformer baseline in
  `schema/transformations/pigeon__to__madmp/legacy-pigeon-to-madmp.linkml-map.yaml`
  (both moved 2026-12-06, schema restructuration); what remains here is the
  legacy `Makefile` (linkml-map run, repointed at the new schema location)
  and sample metadata/outputs.

## `regimo.ttl` — the RDF form of the interlingua

`regimo.ttl` (repository root) is `Models/regimo-schema.yaml` — the regimo
interlingua — serialised as RDF/Turtle via the LinkML RDF generator. It is
the artefact the runtime mounts make real: socket-ux mounts this repository
(`ONTOLOGY_PATH=/app/ontology/regimo.ttl`) and derives its `ontology_uri`
message header from it, so "ontology-aware socket" is literally true.

Regenerate after editing `Models/regimo-schema.yaml` (deterministic for a
given schema + linkml version; the embedded `linkml:generation_date`
changes per run):

    python schema/ontology/Translation-Bindings/generate_regimo_ttl.py

(linkml must be importable, e.g. from an environment with the
fuseki-proto tool's `agnostic` extra.) The script self-checks that the
output parses as Turtle before exiting 0.

## Pipeline (RDA standard → LinkML model)

1. `Structures/maDMP-schema-1.2.json` (RDA source)
2. `Translation-Bindings/maDMP-pre-process.py` → `Structures/maDMP-schema-normalised-lifted.json`
3. schema-automator import → `Models/maDMP-model-1.2.yaml` (+ `Docs/` diagrams)
