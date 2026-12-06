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

Current state (documented shortcuts, to be re-routed as the chain matures):
the transformation specs live under `schema/transformations/<source>__to__<target>/`
with per-transformation source schemas (e.g.
`sms__to__regimo/sms-source-schema.yaml`), and several sources map
**directly** to regimo (`sms__to__regimo`, `columns__to__regimo`,
`dmp__to__regimo`) instead of going through RDMO → maDMP. These direct maps
stay valid until each source is lifted into the RDMO domain and re-routed
through the chain above. The `PreviewTransformationScreen` (rdmo-questionary
TUI) is the tool for reviewing any of these maps side-by-side: source schema
left, target schema right, the spec's derivation steps below.

## Contents

* `Models/`
  * `maDMP-model-1.2.yaml` — full RDA maDMP 1.2 reference model (generated
    from the JSON Schema, see the pipeline below).
  * `madmp-edo.yaml` — **EDO maDMP subset, canonical copy** (single source of
    truth for the round trip; referenced by
    `schema/transformations/answers__to__madmp/`). The copy under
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
* `Docs/` — generated diagrams (`maDMP-model-1.2.puml`) and pipeline notes.
* `_pigeon/` — CF3-001 groundwork: `Model/pigeon-schema.yaml` (Pigeon source
  schema), `Translation-Bindings/pigeon-to-madmp.linkml-map.yaml`
  (transformer spec, consolidated from the v2dmp iterations), `Makefile`
  (linkml-map run), and sample metadata/outputs.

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
