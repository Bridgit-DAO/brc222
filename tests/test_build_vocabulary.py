"""The vocabulary build refuses a relationship that has no test. Run: python3 -m unittest discover tests"""

import contextlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("build_vocabulary", ROOT / "tools/build-vocabulary.py")
build = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build)


@contextlib.contextmanager
def changed(name, change):
    """The vocabulary with one relationship's entry changed, loaded from a temporary copy."""
    vocab = json.loads((ROOT / "sites/www/vocabulary.json").read_text())
    change(next(r for r in vocab["relationships"] if r["name"] == name))
    with tempfile.TemporaryDirectory() as d:
        old, build.VOCAB = build.VOCAB, Path(d) / "vocabulary.json"
        build.VOCAB.write_text(json.dumps(vocab))
        try:
            yield
        finally:
            build.VOCAB = old


class EveryRelationshipHasATest(unittest.TestCase):
    def refused(self, name, change, why):
        with changed(name, change), self.assertRaises(SystemExit) as e:
            build.load_vocabulary()
        self.assertIn(why, str(e.exception))

    def test_the_published_vocabulary_passes_and_every_entry_says_what_settles_it(self):
        for r in build.load_vocabulary()["relationships"]:
            self.assertTrue(r["proofTemplate"]["verifierChecks"], r["name"])
            self.assertIn(r["proofTemplate"]["checkedBy"], build.CHECKED_BY, r["name"])

    def test_no_template_or_no_checks(self):
        self.refused("extends", lambda r: r.pop("proofTemplate"), "needs a proofTemplate")
        self.refused("extends", lambda r: r["proofTemplate"].update(verifierChecks=[]), "verifierChecks")

    def test_nothing_said_about_what_settles_it(self):
        self.refused("extends", lambda r: r["proofTemplate"].pop("checkedBy"), "needs checkedBy")
        self.refused("extends", lambda r: r["proofTemplate"].update(checkedBy="ai"), "needs checkedBy")

    def test_credit_and_page_credit_go_together(self):
        self.refused("extends", lambda r: r["proofTemplate"].update(checkedBy="credit"), "needs pageCredit")
        self.refused("samples", lambda r: r["proofTemplate"].update(checkedBy="words"), "'credit' or 'person'")


if __name__ == "__main__":
    unittest.main()
