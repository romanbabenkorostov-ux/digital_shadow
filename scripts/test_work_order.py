"""Synthetic planned determinations and simple rows."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from jsonschema import ValidationError

from check_work_order import PROFILE, validate


class WorkOrder(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "order.jsonld"
        self.doc = json.loads((PROFILE / "work-order.example.jsonld").read_bytes())
        self.first, self.second = self.doc["lab:rows"]

    def check(self):
        self.path.write_text(json.dumps(self.doc), encoding="utf8")
        return validate(self.path)

    def test_scope(self):
        self.assertEqual(self.check(), 2)
        entry = self.second["lab:determination"]
        entry["lab:number"] = 1
        with self.assertRaisesRegex(ValueError, "Duplicate determination"):
            self.check()
        entry["lab:sample"] = "S2"
        self.assertEqual(self.check(), 2)
        entry.update({"lab:sample": "S1", "lab:unit": "P2"})
        with self.assertRaisesRegex(ValueError, "different experimental units"):
            self.check()

    def test_simple_rows(self):
        del self.second["lab:determination"]
        with self.assertRaisesRegex(ValueError, "Incomplete"):
            self.check()
        del self.first["lab:determination"]
        self.assertEqual(self.check(), 2)

    def test_required_fields(self):
        for key in ("lab:sample", "lab:series", "lab:number"):
            with self.subTest(key=key):
                entry = self.second["lab:determination"]
                value = entry.pop(key)
                with self.assertRaises(ValidationError):
                    self.check()
                entry[key] = value
        entry["lab:point"] = "T1"
        del entry["lab:sample"]
        with self.assertRaisesRegex(ValueError, "portion"):
            self.check()
        del entry["lab:portion"]
        self.assertEqual(self.check(), 2)

    def test_experimental_unit(self):
        for row in (self.first, self.second):
            row["lab:determination"] = {"lab:kind": "повторность опыта",
                                        "lab:number": row["lab:repeat"], "lab:unit": "P1"}
        with self.assertRaisesRegex(ValueError, "Conflicting"):
            self.check()
        self.second["lab:determination"]["lab:unit"] = "P2"
        self.assertEqual(self.check(), 2)


if __name__ == "__main__":
    unittest.main()
