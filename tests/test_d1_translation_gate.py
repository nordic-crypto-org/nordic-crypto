#!/usr/bin/env python3
"""Tests for D1 story translation and the headlines translation gate."""
import json, os, sys, tempfile, unittest
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from tools import d1_store, headlines, story_translate as st
from tests.test_story_translate import fake


class D1TranslationGate(unittest.TestCase):
    def test_run_d1_fills_missing_translations_and_passes_gate(self):
        tmp = tempfile.mkdtemp()
        os.makedirs(os.path.join(tmp, "data"))
        with open(os.path.join(tmp, "data", "title_i18n.json"), "w", encoding="utf-8") as fh:
            json.dump({"items": {}}, fh)
        store = d1_store.open_sqlite(os.path.join(tmp, "test.db"))
        d1_store.apply_schema(store)
        item = {
            "id": "5e261442357d",
            "url": "https://example.no/bitcoin-tid",
            "title": "Bitcoin er tid: en klokke uten urmaker",
            "title_en": "Bitcoin is time: a clock without a clockmaker",
            "language": "Norwegian",
            "country": "NO",
            "source": "enogtjue",
            "source_name": "Enogtjue",
            "published": "2026-11-11",
            "status": "published",
            "summary": "Bitcoin stores value across time. Each tick requires proof-of-work.",
        }
        d1_store.import_stories(store, [item], d1_store.now_iso(), actor="test")
        cat_path = os.path.join(tmp, "data", "title_i18n.json")
        self.assertEqual(headlines.check(path=cat_path, items=[item]), 1)
        st.run_d1(root=tmp, translate=fake, sami=lambda texts, src, alt=None: [f'Sami {t}' for t in texts], log=lambda m: None, workers=2, store=store)
        row = store.query("SELECT payload FROM stories WHERE id=?", [item["id"]])[0]
        updated = json.loads(row["payload"])
        self.assertEqual(set(updated["summary_i18n"]), set(st.LANGS))
        self.assertEqual(set(updated["title_i18n"]), set(headlines.needed_langs("Norwegian")))
        self.assertEqual(headlines.check(path=cat_path, items=[updated]), 0)


if __name__ == "__main__":
    unittest.main()
