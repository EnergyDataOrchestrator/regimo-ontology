# socket-founder ontology

Source schema of the funder knowledge the **socket-founder** socket resolves
from the ROR REST API — see `components/socket-founder/` in the parent
repository.

* `ror-funder-schema.yaml` — funder records and (where exposed) funding
  awards.

The statements the socket emits on the bus are expressed in **regimo terms**
(target: `schema/target_models/regimo/regimo-schema.yaml` in the parent
repository); the transformation will be declared as a linkml-map under
`schema/transformations/` (FEAT-015 paradigm). The organization side of ROR
lives in `../socket-publisher/ror-organization-schema.yaml`.

Status: **stub** — skeletons; extend per slice with verify scripts.
