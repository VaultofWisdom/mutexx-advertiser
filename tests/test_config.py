"""
Tests for the configuration file: it holds the product profiles and the keys, so no
crash, lock or damaged file may end with the defaults written over it.
"""

import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from advertiser import core, discovery, products, server  # noqa: E402


class ConfigSurvives(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.home = folder.name
        patch = mock.patch.object(core, "CONFIG_PATH", os.path.join(self.home, "config.json"))
        patch.start()
        self.addCleanup(patch.stop)
        config = core.load_config()
        products.upsert(config, {"name": "Sauber", "url": "https://example.com"})
        core.save_config(config)

    def read(self, name: str = "config.json") -> str:
        with open(os.path.join(self.home, name), encoding="utf-8") as handle:
            return handle.read()

    def test_a_write_that_is_cut_short_keeps_the_old_file(self) -> None:
        before = self.read()
        with mock.patch.object(core.json, "dump", side_effect=OSError("disk full")):
            with self.assertRaises(OSError):
                core.save_config({"products": []})
        self.assertEqual(self.read(), before)

    def test_a_damaged_file_is_set_aside_not_overwritten(self) -> None:
        half = self.read()[:200]
        with open(core.CONFIG_PATH, "w", encoding="utf-8") as handle:
            handle.write(half)
        with mock.patch("builtins.print"):
            core.load_config()
        kept = [name for name in os.listdir(self.home) if ".damaged-" in name]
        self.assertEqual(len(kept), 1)
        self.assertEqual(self.read(kept[0]), half)
        json.loads(self.read())  # and the app has a usable configuration again

    def test_a_locked_file_is_an_error_not_an_empty_configuration(self) -> None:
        before = self.read()
        with mock.patch("builtins.open", side_effect=PermissionError("locked")), \
                mock.patch.object(core.time, "sleep"):
            with self.assertRaises(PermissionError):
                core.load_config()
        self.assertEqual(self.read(), before)


class BothScansAskTheSame(unittest.TestCase):
    def test_the_single_scan_asks_the_aggregators_with_the_strong_terms(self) -> None:
        asked = []

        def fake(_config, keywords, _progress):
            asked.append(list(keywords))
            return []

        with mock.patch.object(server, "_scan_terms",
                               return_value=(["note taking", "free"], {}, ["note taking"])), \
                mock.patch.object(discovery, "scan_aggregators", fake), \
                mock.patch.object(core, "load_config",
                                  return_value=json.loads(json.dumps(core.DEFAULT_CONFIG))), \
                mock.patch.object(core, "load_product", return_value=[]), \
                mock.patch.object(core, "save_product"):
            server._run_scan(["hackernews", "lobsters"], "x")
            server._scan_platforms({}, "x", ["note taking", "free"],
                                   ["hackernews", "lobsters"], [], {}, ["note taking"])
        self.assertEqual(asked, [["note taking"], ["note taking"]])


if __name__ == "__main__":
    unittest.main()
