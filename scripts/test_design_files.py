import json
import unittest

from jsonschema import ValidationError

from check_design_files import PROFILE, validate


class DesignFiles(unittest.TestCase):
    def test_manifest(self):
        doc = json.loads((PROFILE / "design-files.example.jsonld").read_bytes())
        validate(doc)
        source, = doc["sources"]
        with self.assertRaises(ValueError):
            validate(dict(doc, sources=[source, source]))
        with self.assertRaises(ValueError):
            validate({**doc, "prov:wasRevisionOf": {"id": doc["id"]}})
        for change in ({"sha256": "bad"}, {"dcat:byteSize": -1}, {"content": "private"}):
            with self.subTest(change=change), self.assertRaises(ValidationError):
                validate(dict(doc, sources=[{**source, **change}]))


if __name__ == "__main__":
    unittest.main()
