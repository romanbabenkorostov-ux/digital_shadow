"""Check the dsv vocabulary and every published asset snapshot."""

from pathlib import Path

from rdflib import Graph, Namespace, RDF, RDFS, URIRef


ROOT = Path(__file__).resolve().parents[1]
DSV = Namespace("https://github.com/romanbabenkorostov-ux/digital_shadow/raw/refs/heads/main/ontology/dsv.ttl#")


def check_example(path, vocabulary, asset_types):
    graph = Graph().parse(path, format="turtle")
    for triple in graph:
        for term in triple:
            if isinstance(term, URIRef) and term.startswith(DSV) and term not in vocabulary:
                raise ValueError(f"{path}: undefined dsv term {term}")

    def targets(node, predicate, allowed_types):
        values = list(graph.objects(node, predicate))
        if not values:
            raise ValueError(f"{path}: {node} is missing {predicate}")
        for value in values:
            if allowed_types.isdisjoint(graph.objects(value, RDF.type)):
                raise ValueError(f"{path}: invalid or missing type for {value} linked by {predicate}")
        return values

    snapshots = list(graph.subjects(RDF.type, DSV.Snapshot))
    if not snapshots:
        raise ValueError(f"{path}: missing dsv:Snapshot")
    for snapshot in snapshots:
        has_project = (snapshot, DSV.project, None) in graph
        if has_project:
            targets(snapshot, DSV.project, {DSV.Project})
        if has_project or (snapshot, DSV.assetVersion, None) in graph:
            for version in targets(snapshot, DSV.assetVersion, {DSV.AssetVersion}):
                targets(version, DSV.asset, asset_types)
        if has_project and (snapshot, DSV.describesLot, None) not in graph:
            continue
        for lot in targets(snapshot, DSV.describesLot, {DSV.Lot}):
            for right in targets(lot, DSV.includesRight, {DSV.Right}):
                targets(right, DSV.asset, asset_types)


if __name__ == "__main__":
    ontology = Graph()
    for path in sorted((ROOT / "ontology").rglob("*.ttl")):
        ontology.parse(path, format="turtle")
    asset_types = set(ontology.transitive_subjects(RDFS.subClassOf, DSV.Asset))
    vocabulary = set(ontology.subjects(RDF.type))
    examples = sorted((ROOT / "examples").rglob("*.ttl"))
    if not examples:
        raise ValueError("No Turtle examples found")
    for path in examples:
        check_example(path, vocabulary, asset_types)
