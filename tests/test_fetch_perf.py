#!/usr/bin/env python3
"""Tests for robots.txt disk cache and dead-host short-circuit in fetch.py."""
import os, sys, time, unittest
from unittest import mock
import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import fetch


class FetchPerf(unittest.TestCase):
    def setUp(self):
        fetch._reset_run_memo()
        fetch._robots.clear()
        fetch.robots_cache.clear()
        self._orig_delay = fetch.DELAY
        fetch.DELAY = 0

    def tearDown(self):
        fetch.DELAY = self._orig_delay
        fetch._reset_run_memo()
        fetch._robots.clear()
        fetch.robots_cache.clear()

    def test_robots_disk_cache_skips_network_within_ttl(self):
        base = "https://cached.example"
        fetch.robots_cache[base] = {"fetched": int(time.time()), "lines": ["User-agent: *", "Disallow: /private/"]}
        with mock.patch.object(fetch.requests, "get", side_effect=AssertionError("should not fetch")):
            self.assertTrue(fetch.robots_ok(base + "/rss"))
            self.assertFalse(fetch.robots_ok(base + "/private/feed"))

    def test_dead_host_short_circuits_after_limit(self):
        calls = []
        def fail(url, **kw):
            calls.append(url)
            raise requests.exceptions.ReadTimeout("timed out")
        with mock.patch.object(fetch.requests, "get", side_effect=fail):
            for i in range(fetch.HOST_FAIL_LIMIT):
                with self.assertRaises(requests.exceptions.ReadTimeout):
                    fetch.get(f"https://dead.example/p{i}", conditional=False)
            with self.assertRaises(requests.exceptions.ConnectionError):
                fetch.get("https://dead.example/p99", conditional=False)
        self.assertEqual(len(calls), fetch.HOST_FAIL_LIMIT)


if __name__ == "__main__":
    unittest.main()
