"""Validate a local scale with archival thresholds, offline."""
import argparse
import json
from pathlib import Path

from jsonschema import Draft202012Validator
from rdflib import Graph, RDF, URIRef


PROFILE = Path(__file__).resolve().parents[1] / "odses"


def validate(path):
    doc = json.loads(path.read_bytes())
    schema = json.loads((PROFILE / "scale.schema.json").read_bytes())
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(doc)
    if doc["@context"] != json.loads((PROFILE / "context.jsonld").read_bytes())["@context"]:
        raise ValueError("Unexpected ODSES context")
    steps = doc["steps"]
    rows = [r for s in steps for r in s["thresholds"]]
    for items, field in ((steps, "position"), (steps, "key"), (rows, "key")):
        if len({r[field] for r in items}) != len(items):
            raise ValueError(f"Duplicate {field}")
    for item in steps + rows:
        for edge in ("lower", "upper"):
            if item[edge] is None and item[edge + "Inclusive"] is not None:
                raise ValueError(f"{item['key']}: inclusion flag without a bound")
    graph = Graph().parse(data=json.dumps(doc, allow_nan=False), format="json-ld")
    vocabulary = Graph().parse(PROFILE / "provenance.ttl", format="turtle")
    terms = (set(graph.predicates()) - {RDF.type}) | set(graph.objects(None, RDF.type))
    if terms - set(vocabulary.subjects(RDF.type)):
        raise ValueError("Undeclared scale terms")
    for term, items in (("ScaleStep", steps), ("ArchiveThreshold", rows)):
        nodes = set(graph.subjects(RDF.type, URIRef(doc["@context"]["@vocab"] + term)))
        if len(nodes) != len(items):
            raise ValueError(f"Unexpected {term} count in RDF")
    return len(steps), len(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("document", nargs="?", type=Path, default=PROFILE / "scale.example.jsonld")
    print("Scale steps and archival thresholds:", *validate(parser.parse_args().document))
