"""Check a design file manifest offline without opening the referenced files."""
import argparse
import json
from pathlib import Path

from jsonschema import Draft202012Validator
from rdflib import Graph, Namespace, RDF, URIRef

PROFILE = Path(__file__).resolve().parents[1] / "odses"


def validate(doc):
    schema = json.loads((PROFILE / "design-files.schema.json").read_bytes())
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(doc)
    if doc.get("prov:wasRevisionOf", {}).get("id") == doc["id"]:
        raise ValueError("A revision cannot refer to itself")
    sources = doc["sources"]
    if len({s["filename"] for s in sources}) != len(sources):
        raise ValueError("Duplicate filename")
    graph = Graph().parse(data=json.dumps(doc, allow_nan=False), format="json-ld")
    ns = Namespace(json.loads((PROFILE / "context.jsonld").read_bytes())["@context"]["@vocab"])
    vocabulary = Graph().parse(PROFILE / "provenance.ttl", format="turtle")
    for term in (ns.sources, ns.SourceFile, ns.filename, ns.sha256):
        if not (term, RDF.type, None) in vocabulary:
            raise ValueError(f"Undeclared ODSES term {term}")
    nodes = list(graph.objects(URIRef(doc["id"]), ns.sources))
    actual = {(str(graph.value(n, ns.filename)), str(graph.value(n, ns.sha256)))
              for n in nodes if (n, RDF.type, ns.SourceFile) in graph}
    if actual != {(s["filename"], s["sha256"]) for s in sources}:
        raise ValueError("File references changed during RDF conversion")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, nargs="?", default=PROFILE / "design-files.example.jsonld")
    args = parser.parse_args()
    validate(json.loads(args.manifest.read_bytes()))
