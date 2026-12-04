#!/usr/bin/env python3
"""Generate ``regimo.ttl`` — the RDF form of the regimo interlingua.

socket-ux mounts ``schema/ontology`` into the container and derives its
``ontology_uri`` message header from ``ONTOLOGY_PATH=/app/ontology/regimo.ttl``.
This script makes that mount *literally* true: ``regimo.ttl`` at the ontology
root is the LinkML regimo interlingua schema (``Models/regimo-schema.yaml``)
serialised as RDF/Turtle via the LinkML RDF generator, so every socket that
claims to be ontology-aware has an actual ontology artefact to point at.

Usage (from the repository root, linkml available via the fuseki-proto tool
extra ``agnostic`` or any venv with linkml installed):

    python schema/ontology/Translation-Bindings/generate_regimo_ttl.py

The output is committed; regeneration is deterministic for a given schema
and linkml version.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ONTOLOGY_DIR = Path(__file__).resolve().parent.parent
SOURCE_SCHEMA = ONTOLOGY_DIR / "Models" / "regimo-schema.yaml"
OUTPUT = ONTOLOGY_DIR / "regimo.ttl"


def main() -> int:
    if not SOURCE_SCHEMA.exists():
        print(f"ERROR: source schema missing: {SOURCE_SCHEMA}", file=sys.stderr)
        return 2
    try:
        import linkml  # noqa: F401
    except ModuleNotFoundError:
        print(
            "ERROR: linkml not installed — run inside an environment that has "
            "it (e.g. `uv run --extra agnostic python ...` in "
            "infrastructure/fuseki-proto/tool)",
            file=sys.stderr,
        )
        return 2

    subprocess.run(
        [
            sys.executable,
            "-m",
            "linkml.generators.rdfgen",
            str(SOURCE_SCHEMA),
            "-o",
            str(OUTPUT),
        ],
        check=True,
    )

    # self-check: the artefact must parse as Turtle and name the schema
    import rdflib

    graph = rdflib.Graph()
    graph.parse(OUTPUT, format="turtle")
    print(f"OK: {OUTPUT.relative_to(ONTOLOGY_DIR)} "
          f"({len(graph)} triples) from {SOURCE_SCHEMA.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
