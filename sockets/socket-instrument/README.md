# socket-instrument ontology

Source schema of the instrument knowledge the **socket-instrument** socket
resolves from the PIDINST services (KIT SMS, HZDR B2INST) — see
`components/socket-instrument/` in the parent repository.

* `pidinst-schema.yaml` — the PIDINST instrument record shape
  (https://www.pidinst.org metadata profile).

The statements the socket emits on the bus are expressed in **regimo terms**
(target: `schema/target_models/regimo/regimo-schema.yaml` in the parent
repository); the transformation will be declared as a linkml-map under
`schema/transformations/` (FEAT-015 paradigm).

Status: **stub** — skeletons; extend per slice with verify scripts.
