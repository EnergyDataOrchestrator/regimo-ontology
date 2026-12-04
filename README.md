# EDO Ontology (regimo-ontology)

Semantic source of truth for the EDO data models: the RDA maDMP 1.2 standard,
the EDO working subset derived from it, and the Pigeon (RDMO project values)
transformation groundwork.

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

## Pipeline (RDA standard → LinkML model)

1. `Structures/maDMP-schema-1.2.json` (RDA source)
2. `Translation-Bindings/maDMP-pre-process.py` → `Structures/maDMP-schema-normalised-lifted.json`
3. schema-automator import → `Models/maDMP-model-1.2.yaml` (+ `Docs/` diagrams)
