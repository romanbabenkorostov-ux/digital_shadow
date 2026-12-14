"""Exercise the receipt profile on synthetic observations only."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from jsonschema import ValidationError

from check_receipt import PROFILE, read_receipt


class Receipt(unittest.TestCase):
    def setUp(self):
        self.example = PROFILE / "receipt.example.jsonld"
        self.doc = json.loads(self.example.read_bytes())

    def test_raw_records(self):
        doc = read_receipt(self.example)
        self.assertEqual(self.doc, doc)
        rows = {r["result:kind"]: r for r in doc["observations"]}
        self.assertEqual({k: r["value"] for k, r in rows.items()}, {
            "numeric": 0, "upperBound": "<0,50", "belowLOD": "<LOD", "belowLOQ": "<LOQ",
            "text": "следы", "missing": None})
        self.assertEqual(rows["upperBound"]["result:limit"], 0.5)
        self.assertEqual(len(rows["numeric"]["result:reviews"]), 2)

    def test_inconsistent_records(self):
        rows = self.doc["observations"]
        devices = self.doc["result:plannedEquipment"]
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "receipt.jsonld"
            for field, key, value in (
                (devices[0], "result:to", "2025-12-31"),
                (devices[0], "result:instrument", devices[1]["result:instrument"]),
                (rows[0], "result:outcome", "rejected"),
                (rows[0]["result:reviews"][1], "result:version", 4),
                (rows[0]["result:reviews"][0], "reason", " "),
                (rows[1], "result:limit", 5),
                (rows[2], "value", "<LOQ"),
                (rows[3]["locations"][0], "cell", "D2"),
                (rows[4]["result:row"], "id", rows[0]["result:row"]["id"]),
                (rows[5], "reason", ""),
                (self.doc, "@context", "https://example.invalid/blocked"),
            ):
                with self.subTest(key=key):
                    old = field[key]
                    field[key] = value
                    path.write_text(json.dumps(self.doc), encoding="utf-8")
                    field[key] = old
                    with self.assertRaises((ValueError, ValidationError)):
                        read_receipt(path)


if __name__ == "__main__":
    unittest.main()
