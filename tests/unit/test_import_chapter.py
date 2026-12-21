"""Exercise the local import pipeline without downloading any assets."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from tools.importers import import_chapter as importer


def test_one_parse_per_source_keeps_original_names_for_prefab_overrides():
    with TemporaryDirectory() as temp:
        root = Path(temp)
        source = root / "scripts"
        source.mkdir()
        (source / "-1-1.txt").write_text("test", encoding="utf-8")
        document = {"beats": [{"cast": [{"name": "ST AR-15"}]}]}
        scene = {"events": [{"t": "show", "char": importer.slug("ST AR-15")}]}
        with patch.multiple(importer, ROOT=root, AVGTXT=source), \
             patch.object(importer.sys, "argv", ["import_chapter", "-1-*"]), \
             patch.object(importer, "load_profiles", return_value={}), \
             patch.object(importer, "parse_script", return_value=document) as parse, \
             patch.object(importer, "to_ir", return_value=scene), \
             patch.object(importer, "find_prefab_bundles", return_value={"ar15": "bundle"}) as find, \
             patch.object(importer, "download") as download:
            importer.main()
        parse.assert_called_once_with("test", "neg__1-1")
        assert list(find.call_args.args[0]) == ["ST AR-15"]
        download.assert_called_once_with(["bundle"])
        assert json.loads((root / "assets/scenes/neg__1-1.ir.json").read_text()) == scene
        assert json.loads((root / "assets/source_index.json").read_text()) == {"neg__1-1": "-1-1.txt"}


if __name__ == "__main__":
    from tests.support import run_module_tests
    run_module_tests(globals())
