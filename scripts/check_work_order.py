"""Validate a work-order JSON-LD document against the published ODSES profile."""
import argparse
import json
from pathlib import Path

from jsonschema import Draft202012Validator
from rdflib import Graph, RDF, URIRef


PROFILE = Path(__file__).resolve().parents[1] / "odses"


def check_determinations(rows):
    modes, samples, units, numbers = {}, {}, {}, {}
    seen = set()
    for row in rows:
        variant = row["lab:variant"]
        entry = row.get("lab:determination")
        if modes.setdefault(variant, bool(entry)) != bool(entry):
            raise ValueError("Incomplete determination plan within a variant")
        if not entry:
            continue
        kind = entry["lab:kind"]
        sample, point, series, unit, number = (entry.get("lab:" + k)
                                               for k in ("sample", "point", "series", "unit", "number"))
        if number is not None and type(number) is not int:
            raise ValueError("Determination number must be an integer")
        if entry.get("lab:portion") and not sample:
            raise ValueError("A portion requires a sample")
        if sample and unit and samples.setdefault((variant, sample), unit) != unit:
            raise ValueError("Sample assigned to different experimental units")
        if kind == "повторность опыта":
            if (units.setdefault((variant, unit), number) != number or
                    numbers.setdefault((variant, number), unit) != unit):
                raise ValueError("Conflicting experimental replicate")
        scope = kind if kind in ("единичный замер", "повторность опыта") else "parallel"
        key = (variant, scope, number, sample, None if sample else point, series,
               None if sample or point else unit)
        if key in seen:
            raise ValueError("Duplicate determination within variant")
        seen.add(key)


def validate(path):
    schema = json.loads((PROFILE / "work-order.schema.json").read_bytes())
    doc = json.loads(path.read_bytes())
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(doc)
    source, = doc["sources"]
    if source["id"] != "urn:sha256:" + source["sha256"]:
        raise ValueError("Source identifier differs from its SHA-256")
    rows = doc["lab:rows"]
    if len({r["id"] for r in rows}) != len(rows):
        raise ValueError("Duplicate planned row identifier")
    if len({(r["lab:variant"], r["lab:repeat"]) for r in rows}) != len(rows):
        raise ValueError("Duplicate replicate within variant")
    check_determinations(rows)
    vocabulary = Graph()
    for filename in ("provenance.ttl", "work-order.ttl"):
        vocabulary.parse(PROFILE / filename, format="turtle")
    terms = set(vocabulary.subjects(RDF.type))
    graph = Graph().parse(data=json.dumps(doc), format="json-ld")
    namespaces = (doc["@context"]["lab"], doc["@context"]["@vocab"])
    for triple in graph:
        for term in triple:
            if isinstance(term, URIRef) and term.startswith(namespaces) and term not in terms:
                raise ValueError(f"Undeclared profile term: {term}")
    return len(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("document", nargs="?", type=Path, default=PROFILE / "work-order.example.jsonld")
    print("Validated planned rows:", validate(parser.parse_args().document))
