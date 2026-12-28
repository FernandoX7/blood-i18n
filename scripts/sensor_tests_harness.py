"""Regression tests for yaml_frontmatter.py, markdown_links.py, stale-claims, and check-harness.py."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from markdown_links import check_markdown_links  # noqa: E402
from yaml_frontmatter import parse_yaml_frontmatter  # noqa: E402


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


HARNESS = _load_module("check_harness_mod", SCRIPT_DIR / "check-harness.py")


class YamlFrontmatterDifferentialTests(unittest.TestCase):
    def test_frontmatter_matches_ruby_yaml(self) -> None:
        ruby = shutil.which("ruby")
        cases = [
            (
                "folded_and_literal_chomps",
                "---\n"
                "name: sample-skill\n"
                "folded_clip: >\n  line one\n  line two\n\n  para two\n"
                "folded_strip: >- # header comment\n  alpha\n  beta\n"
                "folded_keep: >+\n  keep me\n\n"
                "lit_clip: |\n  a # not comment\n  b\n"
                "lit_strip: |-\n  x\n  y\n"
                "lit_keep: |+\n  z\n\n"
                "---\n# Body\n",
            ),
            (
                "explicit_indent_and_more_indented",
                "---\n"
                "ind_folded: >2\n    indented start\n  normal\n  next\n"
                "ind_lit: |-2\n    kept spaces\n  base\n"
                "quoted_hash: \"val # inside\" # outside\n"
                "escaped_bs: \"trail \\\\\" # outside\n"
                "single_q: 'it''s # inside' # outside\n"
                "---\n",
            ),
            (
                "nested_metadata_map_and_block",
                "---\n"
                "name: meta-skill\n"
                "description: >-\n  Concise summary\n  across lines.\n"
                "metadata:\n"
                "  owner: qa\n"
                "  note: |-\n    first line\n    second line\n"
                "  tier: core\n"
                "license: MIT\n"
                "---\n",
            ),
            (
                "list_and_zero_indent_list",
                "---\n"
                "name: role-a\n"
                "owns:\n  - a.blood\n  - 'b.blood'\n"
                "reads:\n- c.blood\n"
                "---\n",
            ),
            (
                "quoted_colon_keys_and_dq_escapes",
                "---   \n"
                '"a:b": "line\\r\\x41\\U00000042"\n'
                "metadata:\n"
                '  "c:d": val\n'
                "---\n",
            ),
        ]
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            for label, content in cases:
                p = tmp / f"{label}.md"
                p.write_text(content, encoding="utf-8")
                parsed, err = parse_yaml_frontmatter(p, tmp)
                self.assertIsNone(err, f"{label}: unexpected parse error: {err}")
                if ruby:
                    fm_only = content.split("\n", 1)[1].split("\n---", 1)[0] + "\n"
                    rb_json = subprocess.check_output(
                        [ruby, "-ryaml", "-rjson", "-e", "puts JSON.generate(YAML.safe_load(STDIN.read))"],
                        input=fm_only,
                        text=True,
                    )
                    self.assertEqual(parsed, json.loads(rb_json), f"{label}: mismatch vs ruby -ryaml")

    def test_whitespace_only_skill_description_rejected(self) -> None:
        for desc_yaml in ('description: "   "\n', "description: >-\n     \n"):
            with tempfile.TemporaryDirectory() as td:
                root = Path(td)
                for d in (".agents/roles", ".agents/skills/demo-skill"):
                    (root / d).mkdir(parents=True)
                (root / "AGENTS.md").write_text(
                    "[demo](.agents/skills/demo-skill/SKILL.md)\n", encoding="utf-8"
                )
                (root / ".agents" / "AGENTS.md").write_text(
                    "[demo](skills/demo-skill/SKILL.md)\n", encoding="utf-8"
                )
                (root / ".agents" / "skills" / "demo-skill" / "SKILL.md").write_text(
                    f"---\nname: demo-skill\n{desc_yaml}---\n# Demo\n", encoding="utf-8"
                )
                for rname in sorted(HARNESS.EXPECTED_ROLES):
                    (root / ".agents" / "roles" / f"{rname}.md").write_text(
                        f"---\nname: {rname}\nowns:\n  - AGENTS.md\nreads:\n  - AGENTS.md\n"
                        "forbidden:\n  - nope.blood\nrequired_skills:\n  - demo-skill\n"
                        "gate_commands:\n  - echo ok\nhandoff_contract:\n  - ok\n---\n",
                        encoding="utf-8",
                    )
                repo_files = [
                    "AGENTS.md",
                    ".agents/AGENTS.md",
                    ".agents/skills/demo-skill/SKILL.md",
                ]
                errs: list[str] = []
                links = check_markdown_links(repo_files, errs, root)
                HARNESS.check_roles_skills_and_ownership(repo_files, links, errs, root)
                self.assertTrue(
                    any("`description` must be a non-empty" in e for e in errs),
                    f"expected whitespace description rejection for {desc_yaml!r}, got {errs}",
                )


class VendorStaleClaimsAndLinksTests(unittest.TestCase):
    def test_all_forbidden_vendor_files_and_dirs(self) -> None:
        for fname in sorted(HARNESS.FORBIDDEN_VENDOR_FILES):
            errs: list[str] = []
            HARNESS.check_vendor_agnostic([fname], errs)
            self.assertTrue(errs, f"forbidden vendor file not rejected: {fname}")

        errs = []
        HARNESS.check_vendor_agnostic(["docs/foo.instructions.md", "sub/agents.md", ".agents/skills/x/Skill.md"], errs)
        self.assertEqual(len(errs), 3)

        for vdir in HARNESS.FORBIDDEN_VENDOR_DIRS:
            for sample in (f"{vdir}cfg.md", f"nested/{vdir}cfg.md"):
                errs = []
                HARNESS.check_vendor_agnostic([sample], errs)
                self.assertTrue(errs, f"forbidden vendor dir not rejected: {sample}")

        ok_errs: list[str] = []
        HARNESS.check_vendor_agnostic(["AGENTS.md", ".agents/AGENTS.md", ".agents/skills/a/SKILL.md"], ok_errs)
        self.assertEqual(ok_errs, [])

    def test_stale_claims_nested_paths_links_and_positive_controls(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "docs").mkdir()
            shutil.copy2(REPO_ROOT / "docs" / "stale-claims.txt", root / "docs" / "stale-claims.txt")
            bad_lines = [
                "See CLAUDE.md for setup",
                "Nested [guide](sub/GEMINI.md)",
                "Link [copilot](.github/copilot-instructions.md)",
                "Config in `.cursor/rules.md`",
                "Path foo/.claude/settings.json",
                "Run gemini-cli now",
                "Load blood-i18n-contributor skill",
                'toolchain: "0.0.24"',
                'toolchain: "0.0.25"',
                "Start blood daemon before check",
                "Set BLOOD_DAEMON_SOCK=/tmp/sock",
                "Use std.bytes.Writer for buffers",
            ]
            for idx, line in enumerate(bad_lines):
                rel = f"docs/case_{idx}.md"
                (root / rel).write_text(line + "\n", encoding="utf-8")
                errs: list[str] = []
                HARNESS.check_stale_claims([rel], errs, root)
                self.assertTrue(errs, f"stale claim not caught: {line!r}")

            (root / "docs" / "clean.md").write_text(
                'Use AGENTS.md, .agents/skills/, toolchain: "0.0.26", Vec<u8>, version 10.0.250.\n',
                encoding="utf-8",
            )
            (root / "CHANGELOG.md").write_text("Historical CLAUDE.md, 0.0.25, and std.bytes.Writer entry.\n", encoding="utf-8")
            ok_errs: list[str] = []
            HARNESS.check_stale_claims(["docs/clean.md", "CHANGELOG.md"], ok_errs, root)
            self.assertEqual(ok_errs, [])

    def test_markdown_links_root_escape_nested_badges_and_hygiene(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "assets").mkdir()
            (root / "docs").mkdir()
            (root / "assets" / "mark.svg").write_text("<svg/>\n", encoding="utf-8")
            (root / "README.md").write_text("# Top\n\n## Good Heading\n", encoding="utf-8")
            (root / "docs" / "links.md").write_text(
                "Valid [![mark](../assets/mark.svg)](../README.md#good-heading)\n"
                "Escape [out](../../../outside.md)\n"
                "Abs [abs](/etc/hosts)\n"
                "BadOuter [![mark](../assets/mark.svg)](../missing.md)\n"
                "BadInner [![mark](../assets/missing.svg)](../README.md)\n"
                "EscapeInner [![mark](../../../outside.svg)](../README.md)\n"
                "BadAnchor [a](../README.md#nope)\n"
                "`[ignored](../../../outside.md)`\n"
                "```\n[also_ignored](../missing.md)\n```\n",
                encoding="utf-8",
            )
            errs: list[str] = []
            check_markdown_links(["README.md", "docs/links.md"], errs, root)
            self.assertTrue(any("escapes repository root" in e and "../../../outside.md" in e for e in errs))
            self.assertTrue(any("absolute filesystem link" in e for e in errs))
            self.assertTrue(any("broken relative link `../missing.md`" in e for e in errs))
            self.assertTrue(any("broken relative link `../assets/missing.svg`" in e for e in errs))
            self.assertTrue(any("escapes repository root" in e and "../../../outside.svg" in e for e in errs))
            self.assertTrue(any("broken markdown anchor `#nope`" in e for e in errs))
            self.assertEqual(len(errs), 6)

            # Hygiene checks: em dash, home path, private repo ref
            bad_doc = root / "docs" / "hygiene.md"
            bad_doc.write_text(
                f"em\u2014dash\n{'/' + 'Users/' + 'alice'}\nhttps://github.com/{'FernandoX7'}/{'secret-repo'}\n",
                encoding="utf-8",
            )
            h_errs: list[str] = []
            h_warns: list[str] = []
            HARNESS.check_line_limits_and_hygiene(["docs/hygiene.md"], h_warns, h_errs, root)
            self.assertEqual(len(h_errs), 3)
