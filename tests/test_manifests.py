"""Every plugin here can be found by plugin.search and says what the journal does not keep."""

import json
import pathlib

from rook_hub.plugins import read_manifest

PLUGINS = pathlib.Path(__file__).resolve().parent.parent / "plugins"


def test_every_plugin_installs_by_its_folders_name_and_says_what_it_does():
    folders = [folder for folder in sorted(PLUGINS.iterdir()) if (folder / "plugin.json").is_file()]
    assert folders
    for folder in folders:
        manifest = read_manifest(folder)
        assert manifest["name"] == folder.name and manifest["description"].strip()


def test_camera_sound_is_the_one_result_the_journal_does_not_keep():
    """The sound of an answer to a question asked aloud never reaches the journal (Bake, 27 Dec 2026)."""
    listed = {}
    for manifest in PLUGINS.glob("*/plugin.json"):
        listed.update(json.loads(manifest.read_text("utf-8")).get("unkept", {}))
    assert listed == {"cameras.sound": "audio"}
