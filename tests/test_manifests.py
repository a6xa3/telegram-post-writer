"""Проверки манифестов плагина и маркетплейсов (Antigravity, Codex, Claude Code)."""

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
EXPECTED_NAME = "telegram-post-writer"
EXPECTED_VERSION = "1.0.0"
ANTIGRAVITY_ALLOWED_FIELDS = {
    "name",
    "displayName",
    "version",
    "description",
    "author",
    "homepage",
    "repository",
    "logo",
    "suggestedPrompts",
    "disabled",
}


def load_json(rel_path):
    path = ROOT / rel_path
    return json.loads(path.read_text(encoding="utf-8"))


class PluginManifests(unittest.TestCase):
    def test_all_five_manifests_valid_and_consistent(self):
        ag = load_json("plugin.json")
        codex_plugin = load_json(".codex-plugin/plugin.json")
        codex_market = load_json(".agents/plugins/marketplace.json")
        claude_plugin = load_json(".claude-plugin/plugin.json")
        claude_market = load_json(".claude-plugin/marketplace.json")

        for manifest in (ag, codex_plugin, codex_market, claude_plugin, claude_market):
            self.assertEqual(manifest.get("name"), EXPECTED_NAME)

        for plugin_manifest in (ag, codex_plugin, claude_plugin):
            self.assertEqual(plugin_manifest.get("version"), EXPECTED_VERSION)
            self.assertTrue(plugin_manifest.get("description", "").strip())

        self.assertEqual(codex_market["plugins"][0]["name"], EXPECTED_NAME)
        self.assertEqual(codex_market["plugins"][0]["source"]["path"], "./")
        self.assertEqual(claude_market["plugins"][0]["name"], EXPECTED_NAME)
        self.assertEqual(claude_market["plugins"][0]["version"], EXPECTED_VERSION)
        self.assertEqual(claude_market["plugins"][0]["source"], "./")

    def test_antigravity_top_level_fields_only(self):
        ag = load_json("plugin.json")
        unknown = set(ag.keys()) - ANTIGRAVITY_ALLOWED_FIELDS
        self.assertEqual(unknown, set(), f"Недопустимые поля в plugin.json: {unknown}")

    def test_bundled_skills_directory_and_files(self):
        codex_plugin = load_json(".codex-plugin/plugin.json")
        skills_dir = (ROOT / codex_plugin["skills"]).resolve()
        self.assertTrue(skills_dir.is_dir())
        for skill in ("telegram-writer", "humanizer"):
            skill_md = skills_dir / skill / "SKILL.md"
            self.assertTrue(skill_md.is_file(), f"Отсутствует {skill_md}")
            text = skill_md.read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---\n"), f"{skill}: нет YAML frontmatter")
            self.assertIn(f"name: {skill}", text)


if __name__ == "__main__":
    unittest.main()
