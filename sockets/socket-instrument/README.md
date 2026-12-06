# socket-instrument ontology

Source schema of the instrument knowledge the **socket-instrument** socket
resolves from the PIDINST services (KIT SMS, HZDR B2INST) — see
`components/socket-instrument/` in the parent repository.

* `pidinst-schema.yaml` — the PIDINST instrument record shape
  (https://www.pidinst.org metadata profile).

The statements the socket emits on the bus are expressed in **regimo terms**
(target: `schema/target_models/regimo/regimo-schema.yaml` in the parent
repository) — a `Sensor` instance with an inlined typed `Identifier`
(`identifier_type: handle`), statement IRI `https://hdl.handle.net/<handle>`.
The resolved fields are mapped by the socket's declarative service table
(`resolver.SERVICE_MAPPINGS`: resolved URL prefix → source JSON paths →
regimo `Sensor` slots); promoting that table into a linkml-map between this
schema and the interlingua (FEAT-015 paradigm) is the next slice.

Status: **resolver real for the KIT SMS service** (device records); extend
per service (B2INST) and slice with verify scripts.
