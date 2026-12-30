"""Offline regression tests for the public PR tracker."""
import io
import unittest
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

import tracker


class TrackerTests(unittest.TestCase):
    def test_tier_boundaries(self):
        for count, expected in [
            (1, "1 to base"), (2, "14 to bronze"), (15, "1 to bronze"),
            (16, "112 to silver"), (127, "1 to silver"),
            (128, "896 to gold"), (1024, "gold threshold reached"),
        ]:
            with self.subTest(count=count):
                self.assertEqual(tracker.progress(count), expected)

    @patch("tracker.urlopen")
    def test_search_scope(self, fetch):
        fetch.return_value = io.BytesIO(b'{"incomplete_results":false,"total_count":17}')
        self.assertEqual(tracker.merged("example-user"), 17)
        url = urlsplit(fetch.call_args.args[0].full_url)
        self.assertEqual(url.netloc, "api.github.com")
        self.assertEqual(parse_qs(url.query)["q"], ["is:pr is:merged author:example-user"])

    @patch("tracker.urlopen")
    def test_partial_results_are_rejected(self, fetch):
        fetch.return_value = io.BytesIO(b'{"incomplete_results":true,"total_count":2}')
        with self.assertRaisesRegex(ValueError, "Incomplete"):
            tracker.merged("example")

    @patch("tracker.urlopen")
    def test_invalid_login_never_sent(self, fetch):
        with self.assertRaises(ValueError):
            tracker.merged("example is:open")
        fetch.assert_not_called()
