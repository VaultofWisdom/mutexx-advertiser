"""
Tests for backup and restore, and for deleting what the account holds.

A backup file travels - by mail, through a cloud folder, on a stick - so the first
thing it must not be is a key ring. The second is a way to write outside the data
folder: a product's slug becomes a folder name.

Run:  python -m unittest discover -s tests
"""

from __future__ import annotations

import json
import os
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from advertiser import account, backup, core  # noqa: E402


class TempHome(unittest.TestCase):

    def setUp(self) -> None:
        self.home = tempfile.mkdtemp()
        self._saved = {name: getattr(core, name)
                       for name in ("HOME_DIR", "DATA_DIR", "PRODUCTS_DIR", "CONFIG_PATH")}
        core.HOME_DIR = self.home
        core.DATA_DIR = os.path.join(self.home, "data")
        core.PRODUCTS_DIR = os.path.join(core.DATA_DIR, "products")
        core.CONFIG_PATH = os.path.join(self.home, "config.json")
        os.makedirs(core.DATA_DIR, exist_ok=True)

    def tearDown(self) -> None:
        for name, value in self._saved.items():
            setattr(core, name, value)
        shutil.rmtree(self.home, ignore_errors=True)

    def seeded_config(self) -> dict:
        config = core.load_config()
        config["products"] = [{"slug": "notes", "name": "Notes"}, {"slug": "game", "name": "Game"}]
        config["active_product"] = "game"
        config["anthropic"]["api_key"] = "sk-ant-SECRET"
        config["openai"]["api_key"] = "sk-SECRET"
        config["reddit"]["client_secret"] = "reddit-SECRET"
        config["auto_channels"]["discord_webhooks"] = [{"name": "x", "url": "https://hook/SECRET"}]
        config["safety"]["max_reddit_posts_per_day"] = 2
        core.save_config(config)
        core.save_product("notes", "history", [{"ts": 1, "community_id": "a"}])
        core.save_product("notes", "queue", [{"title": "Q"}])
        return config


class BackupRoundTrip(TempHome):

    def test_a_backup_carries_no_secret(self) -> None:
        text = json.dumps(backup.export(self.seeded_config()))
        self.assertNotIn("SECRET", text)
        self.assertNotIn("hook", text)

    def test_it_carries_products_their_data_and_harmless_settings(self) -> None:
        bundle = backup.export(self.seeded_config())
        self.assertEqual([p["profile"]["slug"] for p in bundle["products"]], ["notes", "game"])
        self.assertEqual(bundle["products"][0]["data"]["history"], [{"ts": 1, "community_id": "a"}])
        self.assertEqual(bundle["settings"]["safety"]["max_reddit_posts_per_day"], 2)

    def test_restore_on_a_fresh_computer(self) -> None:
        bundle = json.loads(json.dumps(backup.export(self.seeded_config())))
        shutil.rmtree(self.home)
        os.makedirs(core.DATA_DIR)
        result = backup.restore(core.load_config(), bundle)
        self.assertEqual(result["added"], 2)
        config = core.load_config()
        self.assertEqual(config["active_product"], "game")
        self.assertEqual(core.load_product("notes", "queue", None), [{"title": "Q"}])
        self.assertEqual(config["safety"]["max_reddit_posts_per_day"], 2)
        self.assertEqual(config["anthropic"]["api_key"], "")

    def test_restore_replaces_same_slug_and_keeps_the_rest(self) -> None:
        config = self.seeded_config()
        bundle = backup.export(config)
        bundle["products"] = [bundle["products"][0]]
        bundle["products"][0]["data"]["queue"] = [{"title": "from the file"}]
        config["products"].append({"slug": "third", "name": "Third"})
        core.save_config(config)
        result = backup.restore(core.load_config(), bundle)
        self.assertEqual((result["added"], result["replaced"]), (0, 1))
        self.assertEqual(core.load_product("notes", "queue", None), [{"title": "from the file"}])
        self.assertIn("third", [p["slug"] for p in core.load_config()["products"]])
        # Keys on this computer survive a restore.
        self.assertEqual(core.load_config()["anthropic"]["api_key"], "sk-ant-SECRET")

    def test_a_slug_cannot_point_outside_the_data_folder(self) -> None:
        bundle = backup.export(self.seeded_config())
        bundle["products"][0]["profile"]["slug"] = "../../evil"
        with self.assertRaises(backup.BackupError) as caught:
            backup.restore(core.load_config(), bundle)
        self.assertEqual(caught.exception.key, "backup.bad_product")

    def test_any_other_json_is_refused(self) -> None:
        for wrong in ({}, {"format": "something"}, [], "text"):
            with self.subTest(wrong=wrong), self.assertRaises(backup.BackupError):
                backup.inspect(wrong)


class DeleteSynced(TempHome):

    def test_rows_and_files_go_and_the_session_ends(self) -> None:
        calls: list[tuple] = []

        def fake_rest(method, path, config, *, body=None, prefer=""):
            calls.append((method, path))
            if method == "GET":
                return [{"key": "a", "blob_path": "u/advertiser/data/x.json"}, {"key": "b"}]
            return []

        def fake_call(method, path, **kwargs):
            calls.append((method, path, kwargs.get("body")))
            return 200, []

        saved = (account._rest, account._call, account._token)
        account._rest, account._call = fake_rest, fake_call
        account._token = lambda config: ("t", {"user": {"id": "u"}})
        account._save_session({"access_token": "a", "refresh_token": "r", "expires_at": 9e9,
                               "user": {"id": "u", "email": "x@example.com"}})
        try:
            result = account.delete_synced({"user_agent": "t"})
        finally:
            account._rest, account._call, account._token = saved
        self.assertEqual(result["deleted"], 2)
        self.assertFalse(result["signed_in"])
        self.assertIn(("DELETE", "/storage/v1/object/mutexx-sync", {"prefixes": ["u/advertiser/data/x.json"]}),
                      calls)
        self.assertTrue(any(c[0] == "DELETE" and c[1].startswith("items?") and "advertiser" in c[1]
                            for c in calls))


if __name__ == "__main__":
    unittest.main()
