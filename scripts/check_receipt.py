"""Read an ODSES laboratory receipt offline, retaining raw values and reviews."""
import argparse
from datetime import date
import json
import math
from pathlib import Path
import re

from jsonschema import Draft202012Validator, ValidationError
from rdflib import Graph, RDF, URIRef


PROFILE = Path(__file__).resolve().parents[1] / "odses"


def classify(value):
    if value is None:
        return "missing", None, None
    if isinstance(value, (int, float)):
        return "numeric", "=", None
    if not value.strip():
        raise ValueError("Empty result text")
    match = re.fullmatch(r"<\s*(LOD|LOQ|[0-9]+(?:[.,][0-9]+)?)", value.strip(), re.I)
    if match:
        token = match[1].upper()
        if token in ("LOD", "LOQ"):
            return "below" + token, "<", None
        limit = float(token.replace(",", "."))
        if math.isfinite(limit) and limit > 0:
            return "upperBound", "<", limit
    return "text", None, None


def check_row(row):
    raw = row["value"]
    kind = classify(raw)
    if tuple(row.get(k) for k in ("result:kind", "result:qualifier", "result:limit")) != kind:
        raise ValueError("Inconsistent result kind, qualifier or limit")
    if raw is None and not (row.get("reason") or "").strip():
        raise ValueError("Missing result without a reason")
    status = "not_measured" if raw is None else None
    outcome = "not_checked"
    for version, review in enumerate(row["result:reviews"], 1):
        if review["result:version"] != version or not review["reason"].strip():
            raise ValueError("Invalid review sequence or reason")
        status, outcome = review["result:status"], review["result:outcome"]
        if raw is None and status != "not_measured":
            raise ValueError("Missing result marked as measured")
    if (row.get("result:status"), row["result:outcome"]) != (status, outcome):
        raise ValueError("Latest decision differs from the review history")


def unique_fields(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate JSON field")
    return result


def read_receipt(path):
    doc = json.loads(path.read_bytes(), object_pairs_hook=unique_fields)
    schema = json.loads((PROFILE / "receipt.schema.json").read_bytes())
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(doc)
    source, = doc["sources"]
    if source["id"] != "urn:sha256:" + source["sha256"]:
        raise ValueError("Source identifier differs from SHA-256")
    devices = doc["result:plannedEquipment"]
    if (len({d["result:set"]["id"] for d in devices}) > 1
            or len({d["result:instrument"]["id"] for d in devices}) != len(devices)):
        raise ValueError("Mixed equipment sets or duplicate instrument")
    for item in devices:
        if date.fromisoformat(item["result:from"]) > date.fromisoformat(item["result:to"]):
            raise ValueError("Reversed instrument dates")
    cells, identifiers = set(), set()
    for row in doc["observations"]:
        loc, = row["locations"]
        cell = loc["cell"]
        key = row["result:row"]["id"].removeprefix("urn:uuid:")
        if loc["file"] != source["id"] or row["id"] != source["id"] + "#" + key:
            raise ValueError(f"{cell}: inconsistent source or row reference")
        if cell in cells or URIRef(row["id"]) in identifiers:
            raise ValueError(f"{cell}: duplicate cell or observation")
        cells.add(cell)
        identifiers.add(URIRef(row["id"]))
        try:
            check_row(row)
        except ValueError as exc:
            raise ValueError(f"{cell}: {exc}") from exc

    # Only the fixed inline context accepted by the schema reaches the RDF parser.
    graph = Graph().parse(data=json.dumps(doc, allow_nan=False), format="json-ld")
    vocabulary = Graph()
    for name in ("provenance.ttl", "receipt.ttl"):
        vocabulary.parse(PROFILE / name, format="turtle")
    terms = (set(graph.predicates()) - {RDF.type}) | set(graph.objects(None, RDF.type))
    if terms - set(vocabulary.subjects(RDF.type)):
        raise ValueError("Undeclared receipt term")
    observation = URIRef(doc["@context"]["@vocab"] + "Observation")
    if set(graph.subjects(RDF.type, observation)) != identifiers:
        raise ValueError("Observation identifiers changed in RDF")
    return doc


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("document", nargs="?", type=Path, default=PROFILE / "receipt.example.jsonld")
    parser.add_argument("--json", action="store_true", help="Write the complete validated receipt to stdout")
    args = parser.parse_args()
    try:
        receipt = read_receipt(args.document)
    except ValidationError as exc:
        parser.error(f"{exc.json_path}: invalid receipt field")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(receipt, allow_nan=False))
    else:
        print("Validated receipt observations:", len(receipt["observations"]))
