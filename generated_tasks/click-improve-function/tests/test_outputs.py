
import configparser
import importlib.util
from pathlib import Path


SOURCE_FILE = Path("/app/examples/aliases/aliases.py")

spec = importlib.util.spec_from_file_location("click_aliases", SOURCE_FILE)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

Config = module.Config


def create_config_file(tmp_path, filename, content):
    config_file = tmp_path / filename
    config_file.write_text(content, encoding="utf-8")
    return str(config_file)


def test_new_config_replaces_old_aliases(tmp_path):
    config = Config()

    first_file = create_config_file(
        tmp_path,
        "first.ini",
        "[aliases]\npush=push_cmd\ndeploy=deploy_cmd\n",
    )

    second_file = create_config_file(
        tmp_path,
        "second.ini",
        "[aliases]\npush=release_cmd\n",
    )

    config.read_config(first_file)
    config.read_config(second_file)

    assert config.aliases == {"push": "release_cmd"}


def test_missing_aliases_section_clears_old_aliases(tmp_path):
    config = Config()

    first_file = create_config_file(
        tmp_path,
        "first.ini",
        "[aliases]\npush=push_cmd\ndeploy=deploy_cmd\n",
    )

    second_file = create_config_file(
        tmp_path,
        "second.ini",
        "[settings]\nmode=production\n",
    )

    config.read_config(first_file)
    config.read_config(second_file)

    assert config.aliases == {}
