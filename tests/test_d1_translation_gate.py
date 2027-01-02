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


S1 = "Firm X committed fraud, the police say. The case is open."
S2 = "Firm X was cleared, the police say. The case is closed."
T1, T2 = "Police: Firm X committed fraud", "Police clear Firm X"


def tagged(hook=None):
    """fake(), with every Latin-script reply marked by the English summary it was made from."""
    calls = []

    def translate(system, user):
        calls.append(user)
        if hook and len(calls) == 1:
            hook()  # the editor acts while the model call is in flight
        out = fake(system, user)
        tag = "FRAUD" if "fraud" in user else "CLEARED" if "cleared" in user else "OTHER"
        for code, fields in out.items():
            if code not in st.SCRIPT:
                for f in fields:
                    fields[f] = f"Tekst {code} {tag}. Andre setning."
        return out
    translate.calls = calls
    return translate


def sami(texts, src, alt=None):
    return [f"Sami {'FRAUD' if 'fraud' in t else 'CLEARED'} {t}" for t in texts]


class D1TranslationFollowsReview(unittest.TestCase):
    """An editor's corrected summary reaches every language, and a run_d1 never undoes a review."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.tmp, "data"))
        with open(os.path.join(self.tmp, "data", "title_i18n.json"), "w", encoding="utf-8") as fh:
            json.dump({"items": {}}, fh)
        self.store = d1_store.open_sqlite(os.path.join(self.tmp, "test.db"))
        d1_store.apply_schema(self.store)
        self.id = "5e261442357d"
        item = {"id": self.id, "url": "https://example.no/sak", "title": "Politiet: Firma X svindlet", "title_en": T1,
                "language": "Norwegian", "country": "NO", "source": "enogtjue", "source_name": "Enogtjue",
                "published": "2026-12-01", "status": "published", "summary": S1}
        other = {**item, "id": "0b1c2d3e4f50", "url": "https://example.no/annen", "title": "Bitcoin er tid",
                 "title_en": "Bitcoin is time", "summary": "Bitcoin stores value across time. Each tick needs work."}
        d1_store.import_stories(self.store, [item, other], "2026-12-01T10:00:00+00:00", actor="test")
        self.logs = []

    def run_d1(self, translate):
        return st.run_d1(root=self.tmp, translate=translate, sami=sami, log=self.logs.append, workers=1, store=self.store)

    def payload(self):
        return json.loads(self.store.query("SELECT payload FROM stories WHERE id=?", [self.id])[0]["payload"])

    def reapprove(self, summary, title_en=None):
        row = self.store.query("SELECT * FROM stories WHERE id=?", [self.id])[0]
        extra = {"title_en": title_en} if title_en else None
        plan = d1_store.plan_story_review(row, "approve", summary, None, "editor", "2026-12-02T09:00:00+00:00", extra)
        d1_store.apply_story_plan(self.store, plan, "editor", plan["reviewed_at"])

    def assert_translates(self, p, summary, tag):
        self.assertEqual(p["summary"], summary)
        self.assertEqual(p["summary_i18n_source"], summary)
        self.assertEqual(set(p["summary_i18n"]), set(st.LANGS))
        for lang in ("nb", "sv", "de", "se"):
            self.assertIn(tag, p["summary_i18n"][lang], lang)

    def test_corrected_summary_is_translated_again(self):
        self.run_d1(tagged())
        self.assert_translates(self.payload(), S1, "FRAUD")
        self.reapprove(S2)
        again = tagged()
        self.run_d1(again)
        self.assertTrue(again.calls)
        self.assertTrue(all("cleared" in u for u in again.calls))  # only the corrected story is redone
        self.assert_translates(self.payload(), S2, "CLEARED")
        idle = tagged()
        self.run_d1(idle)
        self.assertEqual(idle.calls, [])

    def test_review_during_translation_is_not_reverted(self):
        self.run_d1(tagged(hook=lambda: self.reapprove(S2, T2)))
        p = self.payload()
        self.assertEqual((p["title_en"], p["summary"]), (T2, S2))
        self.assertNotIn("summary_i18n", p)  # the translations of S1 were not written over the review
        self.assertTrue(any("changed during translation" in m for m in self.logs))
        self.run_d1(tagged())
        p = self.payload()
        self.assertEqual(p["title_en"], T2)
        self.assert_translates(p, S2, "CLEARED")


if __name__ == "__main__":
    unittest.main()
