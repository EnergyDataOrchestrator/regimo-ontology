# socket-publication ontology

Source schema of the knowledge the **socket-publication** socket resolves
from a DOI knowledge server (DataCite REST behind `doi.org`) — see
`components/socket-publication/` in the parent repository.

* `doi-schema.yaml` — LinkML description of the resolved publication
  knowledge (DataCite kernel 4.5 shape): `Publication` + `Creator`.

The statements the socket emits on the bus are expressed in **regimo terms**
(target: `schema/target_models/regimo/regimo-schema.yaml` in the parent
repository). The transformation between this schema and the interlingua will
be declared as a linkml-map under
`schema/transformations/` (FEAT-015 paradigm: source + target LinkML plus a
linkml-map; the engine stays schema-agnostic).

Status: **stub** — the classes above are the resolved-shape skeleton; extend
per slice with verify scripts (linkml-map-seed procedure).
