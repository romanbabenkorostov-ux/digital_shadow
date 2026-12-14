"""Exercise the local scale on a synthetic interval only."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from jsonschema import ValidationError

from check_scale import PROFILE, validate


class LocalScale(unittest.TestCase):
    def test_intervals(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "scale.jsonld"
            doc = json.loads((PROFILE / "scale.example.jsonld").read_bytes())

            def check():
                path.write_text(json.dumps(doc), encoding="utf8")
                return validate(path)

            step, = doc["steps"]
            row, = step["thresholds"]
            self.assertEqual(check(), (1, 1))
            step["lowerInclusive"] = False
            with self.assertRaisesRegex(ValueError, "without a bound"):
                check()
            step["lowerInclusive"] = None
            step["thresholds"].append(row)
            with self.assertRaisesRegex(ValueError, "Duplicate key"):
                check()
            step["thresholds"].pop()
            row["type"] = "Observation"
            with self.assertRaises(ValidationError):
                check()


if __name__ == "__main__":
    unittest.main()
