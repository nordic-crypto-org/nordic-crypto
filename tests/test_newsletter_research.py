"""Newsletter research queue: newsletter/research_queue.json and the digest block.
  python3 -m unittest tests.test_newsletter_research
"""
import datetime as dt, json, os, re, sys, tempfile, unittest
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "tools"), os.path.join(ROOT, "newsletter")]
import digest

DAY = dt.date(2026, 12, 3)
QUEUE = os.path.join(ROOT, "newsletter", "research_queue.json")


def _own_norwegian_ai(md, titles):
    """Same rule as digest.main: AI/KI in our Norwegian copy, not in a quoted title."""
    bad = [m.group(0) for m in digest.NO_AIKI.finditer(re.sub(r"https?://\S+", "", md))]
    return [b for b in bad if not any(b in (t or "") for t in titles)]


class NewsletterResearch(unittest.TestCase):
    def test_missing_and_empty_render_nothing(self):
        self.assertEqual(digest.new_research(DAY, DAY, path=os.path.join(ROOT, "no-such-research-queue.json")), [])
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "research_queue.json")
            for body in ("", "{", '{"items": []}', json.dumps({"items": [
                {"title": "Old paper", "added_at": "2026-01-01", "url": "https://example.invalid/old"},
            ]})):
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write(body)
                self.assertEqual(digest.new_research(DAY, DAY, path), [])
        md, _tx, html = digest.render([], "nb", DAY, DAY)
        self.assertNotIn("Ny forskning", md)
        self.assertNotIn("Ny forskning", html)

    def test_queue_window_and_localised_heading(self):
        rows = digest.new_research(DAY - dt.timedelta(days=6), DAY)
        self.assertEqual(len(rows), 13)
        self.assertTrue(all(r["added_at"] == "2026-12-03" for r in rows))
        self.assertEqual(digest.new_research(DAY + dt.timedelta(days=1), DAY + dt.timedelta(days=7)), [])
        with open(QUEUE, encoding="utf-8") as fh:
            queued = json.load(fh)["items"]
        self.assertEqual({r["id"] for r in queued}, {r["id"] for r in rows})
        self.assertEqual(set(digest.NEW_RESEARCH), set(digest.T))
        self.assertEqual(digest.NEW_RESEARCH["nb"], "Ny forskning")
        self.assertEqual(digest.NEW_RESEARCH["nn"], "Ny forsking")
        for lang, heading in digest.NEW_RESEARCH.items():
            md, tx, html = digest.render([], lang, DAY, DAY, (), (), rows[:1])
            self.assertIn(f"## {heading}", md)
            self.assertIn(heading.upper(), tx)
            self.assertIn(f">{heading}</h2>", html)
            self.assertNotIn("font-weight:bold", html)
            self.assertIn(rows[0]["url"], md)
            self.assertIn(rows[0]["institution"], md)
            if lang in ("nb", "nn"):
                self.assertIsNone(digest.NO_AIKI.search(heading))
                self.assertEqual(_own_norwegian_ai(md, [rows[0]["title"]]), [])

    def test_quoted_paper_title_may_say_ai_our_heading_may_not(self):
        row = {
            "title": "Agentic AI for sensors",
            "authors": ["Ada"],
            "institution": "KTH Royal Institute of Technology",
            "year": 2026,
            "url": "https://doi.org/10.0000/example",
            "added_at": "2026-12-03",
        }
        md, _tx, html = digest.render([], "nb", DAY, DAY, (), (), [row])
        self.assertIn("## Ny forskning", md)
        self.assertIn("Agentic AI for sensors", md)
        self.assertIn("KTH Royal Institute of Technology", html)
        self.assertNotEqual(_own_norwegian_ai(md, []), [])
        self.assertEqual(_own_norwegian_ai(md, [row["title"]]), [])
        md_nn, _, _ = digest.render([], "nn", DAY, DAY, (), (), [row])
        self.assertIn("## Ny forsking", md_nn)
        self.assertEqual(_own_norwegian_ai(md_nn, [row["title"]]), [])


if __name__ == "__main__":
    unittest.main()
