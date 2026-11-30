import json
from pathlib import Path
import tomllib
import unittest


ROOT = Path(__file__).resolve().parents[1]


class ExtensionContractTests(unittest.TestCase):
    def setUp(self):
        self.manifest = json.loads((ROOT / "gemini-extension.json").read_text())
        self.contract = json.loads((ROOT / "tests/service-contract.json").read_text())

    def test_only_one_service_and_sensitive_native_setting(self):
        self.assertEqual(self.manifest["name"], self.contract["extension"])
        self.assertNotIn("hooks", self.manifest)
        setting, = self.manifest["settings"]
        self.assertIs(setting["sensitive"], True)
        self.assertEqual(setting["envVar"], self.contract["env_var"])
        server, = self.manifest["mcpServers"].values()
        self.assertEqual(server, {
            "httpUrl": self.contract["endpoint"],
            "headers": {"Authorization": "Bearer ${" + setting["envVar"] + "}"},
            "includeTools": list(self.contract["tool_parameters"]),
        })
        self.assertTrue((ROOT / self.manifest["contextFileName"]).is_file())
        self.assertTrue((ROOT / "skills" / self.contract["slug"] / "SKILL.md").is_file())

    def test_commands_use_reference_tool_or_original_task(self):
        slug = self.contract["slug"]
        check = tomllib.loads((ROOT / "commands" / f"{slug}-check.toml").read_text())
        self.assertIn(self.contract["reference"], check["prompt"])
        self.assertNotIn("!{", check["prompt"])
        lookup = self.contract["lookup"]
        if lookup:
            task = tomllib.loads((ROOT / "commands" / f"{slug}-task.toml").read_text())
            self.assertIn(lookup, task["prompt"])
            self.assertIn("task_id", self.contract["tool_parameters"][lookup])
            self.assertIn("{{args}}", task["prompt"])
            self.assertNotIn("!{", task["prompt"])
