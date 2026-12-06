# socket-publisher ontology

Source schema of the knowledge the **socket-publisher** socket resolves for
the *publisher/contributor* side — see `components/socket-publisher/` in the
parent repository.

* `orcid-schema.yaml` — ORCID knowledge (persons, employments, works),
* `ror-organization-schema.yaml` — ROR organization knowledge (behind
  publishers and contributors).

The statements the socket emits on the bus are expressed in **regimo terms**
(target: `schema/target_models/regimo/regimo-schema.yaml` in the parent
repository); the transformation will be declared as a linkml-map under
`schema/transformations/` (FEAT-015 paradigm).

Status: **stub** — skeletons; extend per slice with verify scripts.
