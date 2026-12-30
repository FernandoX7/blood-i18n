"""Regression tests for ci_audit.py and yaml_subset.py (pure-Python fallback + Ruby/PyYAML AST)."""

from __future__ import annotations

import json
import os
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

from ci_audit import audit_workflow_ast, check_ci_and_sync, check_yaml_syntax  # noqa: E402
from yaml_subset import parse_yaml_workflow_fallback  # noqa: E402

GOOD_SHA = "11bd71901bbe5b1630ceea73d27597364c9af683"
SHORT_SHA = "11bd71901bbe5b1630ceea73d27597364c9af68"


def _ruby_parse_batch(texts: list[str]) -> list[object] | None:
    """Parses a batch of YAML documents in a single Ruby subprocess (10x faster than per-case spawns)."""
    ruby = shutil.which("ruby")
    if not ruby:
        return None
    script = (
        'require "yaml"; require "json"; '
        'docs = JSON.parse(STDIN.read).map { |t| YAML.safe_load(t, aliases: true) }; '
        'puts JSON.generate(docs)'
    )
    out = subprocess.check_output([ruby, "-e", script], input=json.dumps(texts), text=True)
    return json.loads(out)


def _audit_batch_both_paths(
    cases: list[tuple[str, str]], rel: str = ".github/workflows/ci.yml"
) -> list[tuple[str, list[str], list[str]]]:
    """Audits every `(label, yaml_text)` via BOTH pure-Python fallback and batched Ruby AST."""
    ruby_docs = _ruby_parse_batch([wf for _, wf in cases])
    results: list[tuple[str, list[str], list[str]]] = []
    for idx, (label, wf) in enumerate(cases):
        py_errs: list[str] = []
        audit_workflow_ast(rel, parse_yaml_workflow_fallback(wf), py_errs)
        ast_errs: list[str] = []
        if ruby_docs is not None:
            audit_workflow_ast(rel, ruby_docs[idx], ast_errs)
        else:
            ast_errs = list(py_errs)
        results.append((label, py_errs, ast_errs))
    return results


class CiWorkflowParityTests(unittest.TestCase):
    def test_valid_block_flow_and_anchored_read_only_workflows(self) -> None:
        valid_cases = [
            (
                "block_standard",
                "permissions:\n  contents: read\njobs:\n  verify:\n    runs-on: ubuntu-latest\n"
                "    timeout-minutes: 15\n    steps:\n"
                f"      - uses: actions/checkout@{GOOD_SHA} # v4\n"
                "        with:\n          persist-credentials: false\n"
                "      - uses: ./local-action\n",
            ),
            (
                "top_level_flow_jobs_single_line",
                "permissions: { contents: read }\n"
                f"jobs: {{ verify: {{ runs-on: ubuntu-latest, timeout-minutes: 10, steps: [{{ uses: actions/checkout@{GOOD_SHA}, with: {{ persist-credentials: false }} }}] }} }}\n",
            ),
            (
                "top_level_flow_jobs_multiline",
                "permissions: { contents: read }\n"
                "jobs: {\n"
                "  verify: {\n"
                "    runs-on: ubuntu-latest,\n"
                "    timeout-minutes: 12,\n"
                "    steps: [\n"
                f"      {{ uses: actions/checkout@{GOOD_SHA}, with: {{ persist-credentials: false }} }}\n"
                "    ]\n"
                "  }\n"
                "}\n",
            ),
            (
                "anchored_read_only_permissions",
                "x-ro: &ro\n  contents: read\npermissions: *ro\n"
                "jobs:\n  verify:\n    runs-on: ubuntu-latest\n    timeout-minutes: 10\n    steps: []\n",
            ),
        ]
        for label, py_errs, ast_errs in _audit_batch_both_paths(valid_cases):
            self.assertEqual(py_errs, [], f"{label} (pure-Python): {py_errs}")
            self.assertEqual(ast_errs, [], f"{label} (Ruby AST): {ast_errs}")

    def test_write_permissions_block_flow_anchored_aliased_and_merged(self) -> None:
        base_job = "jobs:\n  v:\n    runs-on: ubuntu-latest\n    timeout-minutes: 5\n    steps: []\n"
        cases = [
            ("block_top_write", f"permissions:\n  contents: write\n{base_job}"),
            ("scalar_write_all", f"permissions: write-all\n{base_job}"),
            ("flow_top_write", f"permissions: {{ contents: write }}\n{base_job}"),
            ("flow_multiline_write", f"permissions: {{\n  contents: read,\n  packages: write\n}}\n{base_job}"),
            ("job_flow_write", "permissions:\n  contents: read\njobs:\n  v:\n    timeout-minutes: 5\n    permissions: { issues: write }\n    steps: []\n"),
            ("scalar_anchor_alias", f"x-w: &w write\npermissions:\n  contents: *w\n{base_job}"),
            ("write_all_anchor_alias", f"x-wa: &wa write-all\npermissions: *wa\n{base_job}"),
            ("block_map_anchor_alias", f"x-wp: &wp\n  contents: write\npermissions: *wp\n{base_job}"),
            ("flow_map_anchor_job_alias", "x-wp: &wp { contents: write }\npermissions:\n  contents: read\njobs:\n  v:\n    timeout-minutes: 5\n    permissions: *wp\n    steps: []\n"),
            ("merge_key_block", f"x-wp: &wp\n  contents: write\npermissions:\n  <<: *wp\n  actions: read\n{base_job}"),
            ("merge_key_in_flow_jobs", "x-wp: &wp { contents: write }\npermissions: { contents: read }\njobs: { v: { timeout-minutes: 5, permissions: { <<: *wp }, steps: [] } }\n"),
            ("doc_start_inline_flow", "--- { permissions: { contents: write }, jobs: { v: { timeout-minutes: 5, steps: [] } } }\n"),
            ("aliased_key_permissions", "x-k: &k permissions\n*k:\n  contents: write\njobs:\n  v:\n    timeout-minutes: 5\n    steps: []\n"),
            ("explicit_question_key", "permissions:\n  contents: read\n  ? issues\n  : write\njobs:\n  v:\n    timeout-minutes: 5\n    steps: []\n"),
            ("multiline_quoted_write", 'permissions:\n  contents: read\n  issues: "wri\\\n    te"\njobs:\n  v:\n    timeout-minutes: 5\n    steps: []\n'),
            ("flow_multiline_quoted_write", f'permissions: {{\n  contents: read,\n  issues: "wri\\\n    te" # comment\n}}\n{base_job}'),
            ("top_level_anchor_block_map", f"&root\npermissions:\n  contents: write\n{base_job}"),
            ("block_map_unhashable_key", f"x: &m {{ a: 1 }}\npermissions:\n  contents: read\n  *m: write\n{base_job}"),
            ("flow_map_unhashable_key", f"x: &m {{ a: 1 }}\npermissions: {{ contents: read, *m: write }}\n{base_job}"),
        ]
        for label, py_errs, ast_errs in _audit_batch_both_paths(cases):
            self.assertTrue(any("must not grant write permissions" in e for e in py_errs), f"{label} py: {py_errs}")
            self.assertTrue(any("must not grant write permissions" in e for e in ast_errs), f"{label} ast: {ast_errs}")

        # Scoped tag-only release workflow may grant `contents: write`, but never on PR or extra scopes.
        rel_ok = (
            "on:\n  push:\n    tags: ['v*']\n"
            "permissions:\n  contents: write\n"
            "jobs:\n  pub:\n    runs-on: ubuntu-latest\n    timeout-minutes: 10\n    steps: []\n"
        )
        rel_pr_bad = (
            "on:\n  pull_request:\n"
            "permissions:\n  contents: write\n"
            "jobs:\n  pub:\n    runs-on: ubuntu-latest\n    timeout-minutes: 10\n    steps: []\n"
        )
        for label, py_errs, ast_errs in _audit_batch_both_paths([("rel_ok", rel_ok)], ".github/workflows/release.yml"):
            self.assertEqual(py_errs, [], f"{label} py: {py_errs}")
            self.assertEqual(ast_errs, [], f"{label} ast: {ast_errs}")
        for label, py_errs, ast_errs in _audit_batch_both_paths([("rel_pr_bad", rel_pr_bad)], ".github/workflows/release.yml"):
            self.assertTrue(any("must not grant write permissions" in e for e in py_errs), f"{label} py: {py_errs}")
            self.assertTrue(any("must not grant write permissions" in e for e in ast_errs), f"{label} ast: {ast_errs}")

    def test_timeout_minutes_job_vs_step_and_top_level_flow_jobs(self) -> None:
        cases = [
            (
                "block_only_step_timeout",
                "permissions:\n  contents: read\njobs:\n  v:\n    runs-on: ubuntu-latest\n"
                "    steps:\n      - run: echo hi\n        timeout-minutes: 10\n",
            ),
            (
                "block_zero_timeout",
                "permissions:\n  contents: read\njobs:\n  v:\n    timeout-minutes: 0\n    steps: []\n",
            ),
            (
                "block_bool_timeout",
                "permissions:\n  contents: read\njobs:\n  v:\n    timeout-minutes: true\n    steps: []\n",
            ),
            (
                "top_level_flow_jobs_only_step_timeout",
                "permissions: { contents: read }\n"
                "jobs: { v: { runs-on: ubuntu-latest, steps: [{ run: echo hi, timeout-minutes: 10 }] } }\n",
            ),
            (
                "top_level_flow_jobs_multiline_missing_timeout",
                "permissions: { contents: read }\n"
                "jobs: {\n  v: {\n    runs-on: ubuntu-latest,\n    steps: []\n  }\n}\n",
            ),
        ]
        for label, py_errs, ast_errs in _audit_batch_both_paths(cases):
            self.assertTrue(any("timeout-minutes" in e for e in py_errs), f"{label} py: {py_errs}")
            self.assertTrue(any("timeout-minutes" in e for e in ast_errs), f"{label} ast: {ast_errs}")

    def test_per_step_checkout_persist_credentials_sha_and_contents_read(self) -> None:
        bad_checkouts = [
            (
                "second_checkout_missing_persist",
                "permissions:\n  contents: read\njobs:\n  v:\n    timeout-minutes: 10\n    steps:\n"
                f"      - uses: actions/checkout@{GOOD_SHA}\n        with:\n          persist-credentials: false\n"
                f"      - uses: actions/checkout@{GOOD_SHA}\n",
            ),
            (
                "commented_out_persist",
                "permissions:\n  contents: read\njobs:\n  v:\n    timeout-minutes: 10\n    steps:\n"
                f"      - uses: actions/checkout@{GOOD_SHA}\n        with:\n          # persist-credentials: false\n          fetch-depth: 1\n",
            ),
            (
                "flow_jobs_missing_persist",
                "permissions: { contents: read }\n"
                f"jobs: {{ v: {{ timeout-minutes: 10, steps: [{{ uses: actions/checkout@{GOOD_SHA} }}] }} }}\n",
            ),
            (
                "quoted_false_string",
                "permissions:\n  contents: read\njobs:\n  v:\n    timeout-minutes: 10\n    steps:\n"
                f'      - uses: actions/checkout@{GOOD_SHA}\n        with:\n          persist-credentials: "false"\n',
            ),
            (
                "block_scalar_uses_missing_persist",
                "permissions:\n  contents: read\njobs:\n  v:\n    timeout-minutes: 10\n    steps:\n"
                f"      - uses: |-\n          actions/checkout@{GOOD_SHA}\n",
            ),
            (
                "uppercase_actions_checkout",
                "permissions:\n  contents: read\njobs:\n  v:\n    timeout-minutes: 10\n    steps:\n"
                f"      - uses: Actions/Checkout@{GOOD_SHA}\n",
            ),
            (
                "multiline_plain_scalar_uses",
                "permissions:\n  contents: read\njobs:\n  v:\n    timeout-minutes: 10\n    steps:\n"
                "      - uses: actions/checkout@\n          v4\n",
            ),
            (
                "seq_explicit_question_key",
                "permissions:\n  contents: read\njobs:\n  v:\n    timeout-minutes: 10\n    steps:\n"
                "      - ? uses\n        : actions/checkout@v4\n",
            ),
            (
                "seq_inline_anchor_key_then_alias",
                "permissions:\n  contents: read\njobs:\n  v:\n    timeout-minutes: 10\n    steps:\n"
                f"      - &k uses: actions/checkout@{GOOD_SHA}\n        with:\n          persist-credentials: false\n"
                "      - *k: actions/checkout@v4\n",
            ),
            (
                "flow_multiline_quote_with_brace_then_checkout",
                "permissions: { contents: read }\njobs: {\n  v: {\n    timeout-minutes: 10,\n    steps: [\n"
                '      { run: "hi }\n        } bye", uses: actions/checkout@v4 }\n    ]\n  }\n}\n',
            ),
        ]
        for label, py_errs, ast_errs in _audit_batch_both_paths(bad_checkouts):
            self.assertTrue(any("persist-credentials: false" in e for e in py_errs), f"{label} py: {py_errs}")
            self.assertTrue(any("persist-credentials: false" in e for e in ast_errs), f"{label} ast: {ast_errs}")

        sha_cases = [
            (
                label,
                "permissions: { contents: read }\n"
                f"jobs: {{ v: {{ timeout-minutes: 10, steps: [{{ uses: {bad_ref}, with: {{ persist-credentials: false }} }}] }} }}\n",
            )
            for label, bad_ref in (("floating_tag", "actions/checkout@v4"), ("short_sha", f"actions/checkout@{SHORT_SHA}"))
        ]
        for label, py_errs, ast_errs in _audit_batch_both_paths(sha_cases):
            self.assertTrue(any("40-char commit SHA" in e for e in py_errs), f"{label} py: {py_errs}")
            self.assertTrue(any("40-char commit SHA" in e for e in ast_errs), f"{label} ast: {ast_errs}")

        perm_cases = [
            (label, f"{perms}jobs:\n  v:\n    timeout-minutes: 10\n    steps: []\n")
            for label, perms in (("missing_perms", ""), ("read_all_scalar", "permissions: read-all\n"), ("issues_only", "permissions:\n  issues: read\n"))
        ]
        for label, py_errs, ast_errs in _audit_batch_both_paths(perm_cases):
            self.assertTrue(any("contents: read" in e for e in py_errs), f"{label} py: {py_errs}")
            self.assertTrue(any("contents: read" in e for e in ast_errs), f"{label} ast: {ast_errs}")

    def test_check_harness_subprocess_with_ruby_hidden_from_path(self) -> None:
        git_bin = shutil.which("git")
        self.assertIsNotNone(git_bin)
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            no_ruby_bin = tmp / "bin"
            no_ruby_bin.mkdir()
            (no_ruby_bin / "git").symlink_to(git_bin)
            (no_ruby_bin / "python3").symlink_to(sys.executable)
            env = {
                "PATH": str(no_ruby_bin),
                "HOME": os.environ.get("HOME", str(tmp)),
                "PYTHONDONTWRITEBYTECODE": "1",
            }
            # 1) Real repo passes cleanly with ruby hidden from PATH
            res_ok = subprocess.run(
                [sys.executable, "-B", str(SCRIPT_DIR / "check-harness.py")],
                cwd=REPO_ROOT,
                env=env,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(res_ok.returncode, 0, res_ok.stderr + res_ok.stdout)

            # 2) Pure-Python fallback rejects aliased write + top-level flow jobs missing timeout
            wf_root = tmp / "wf_repo"
            (wf_root / ".github" / "workflows").mkdir(parents=True)
            (wf_root / "package.blood").write_text('Package { toolchain: "0.0.28" }\n', encoding="utf-8")
            (wf_root / ".github" / "workflows" / "ci.yml").write_text(
                'env:\n  BLOOD_VERSION: "0.0.28"\n'
                "x-wp: &wp { contents: write }\n"
                "permissions: { contents: read }\n"
                "jobs: { verify: { runs-on: ubuntu-latest, permissions: *wp, steps: [{ run: 'sha256sum -c - && ./scripts/gate.sh' }] } }\n",
                encoding="utf-8",
            )
            errs: list[str] = []
            check_ci_and_sync(errs, wf_root)
            self.assertTrue(any("must not grant write permissions" in e for e in errs), errs)
            self.assertTrue(any("timeout-minutes" in e for e in errs), errs)
            self.assertTrue(any("missing `BLOOD_LINUX_X86_64_SHA256`" in e for e in errs), errs)

            # 3) End-to-end check-harness.py CLI with BOTH ruby and PyYAML blocked fails on fallback
            res_fail = subprocess.run(
                [
                    sys.executable,
                    "-B",
                    "-c",
                    "import pathlib, sys; sys.modules['yaml'] = None; sys.path.insert(0, sys.argv[1]); "
                    "import importlib.util; s = importlib.util.spec_from_file_location('h', sys.argv[2]); "
                    "m = importlib.util.module_from_spec(s); s.loader.exec_module(m); "
                    "raise SystemExit(m.main(pathlib.Path(sys.argv[3])))",
                    str(SCRIPT_DIR),
                    str(SCRIPT_DIR / "check-harness.py"),
                    str(wf_root),
                ],
                env=env,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(res_fail.returncode, 1)
            self.assertIn("skipped external YAML syntax pass", res_fail.stdout)
            self.assertIn("must not grant write permissions", res_fail.stderr)
            self.assertIn("timeout-minutes", res_fail.stderr)

    def test_multi_doc_non_mapping_commented_pkg_and_pyyaml_branch(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / ".github" / "workflows").mkdir(parents=True)
            (root / "workspace.blood").write_text(
                '// toolchain: "0.0.28"\nWorkspace { toolchain: "0.0.27" }\n', encoding="utf-8"
            )
            (root / "package.blood").write_text(
                '// toolchain: "0.0.28"\nPackage { toolchain: "0.0.28" }\n', encoding="utf-8"
            )
            (root / ".github" / "workflows" / "ci.yml").write_text(
                'env:\n  BLOOD_VERSION: "0.0.28"\n  BLOOD_LINUX_X86_64_SHA256: "aaaa"\npermissions:\n  contents: read\n'
                "jobs:\n  v:\n    timeout-minutes: 10\n    steps:\n"
                "      - run: 'sha256sum -c - && ./scripts/gate.sh'\n"
                "---\npermissions:\n  contents: write\n",
                encoding="utf-8",
            )
            (root / ".github" / "workflows" / "release.yml").write_text(
                'on:\n  push:\n    tags: ["v*"]\nenv:\n  BLOOD_VERSION: "0.0.28"\n  BLOOD_LINUX_X86_64_SHA256: "bbbb"\n'
                "permissions:\n  contents: write\njobs:\n  p:\n    timeout-minutes: 10\n    steps: []\n",
                encoding="utf-8",
            )
            (root / ".github" / "workflows" / "bad.yml").write_text("just a string\n", encoding="utf-8")
            (root / "bad_fm.md").write_text("---\nowns:\n  - 123\n---\n", encoding="utf-8")

            errs: list[str] = []
            check_ci_and_sync(errs, root)
            self.assertTrue(any("toolchain mismatch" in e and "ci.yml" in e for e in errs), errs)
            self.assertTrue(any("toolchain mismatch" in e and "release.yml" in e for e in errs), errs)
            self.assertTrue(any("BLOOD_LINUX_X86_64_SHA256" in e for e in errs), errs)
            self.assertTrue(any("release.yml" in e and "sha256sum -c -" in e for e in errs), errs)
            self.assertTrue(any("cldrgen.py --check" in e for e in errs), errs)
            self.assertTrue(any("single YAML document" in e for e in errs), errs)
            self.assertTrue(any("must not grant write permissions" in e for e in errs), errs)
            self.assertTrue(any("bad.yml: workflow must be a YAML mapping" in e for e in errs), errs)

            # Verify Ruby branch also catches multi-doc + non-mapping + non-string frontmatter
            if shutil.which("ruby"):
                rb_errs: list[str] = []
                rb_warns: list[str] = []
                check_yaml_syntax(
                    [".github/workflows/ci.yml", ".github/workflows/bad.yml", "bad_fm.md"],
                    rb_warns,
                    rb_errs,
                    root,
                )
                self.assertTrue(any("single YAML document" in e for e in rb_errs), rb_errs)
                self.assertTrue(any("bad.yml: workflow must be a YAML mapping" in e for e in rb_errs), rb_errs)
                self.assertTrue(any("frontmatter owns[0]" in e for e in rb_errs), rb_errs)

            # Exercise the PyYAML `import yaml` branch with ruby hidden via stubbed yaml module
            pyyaml_probe = (
                "import pathlib, shutil, sys, types\n"
                "shutil.which = lambda _x: None\n"
                "sys.path.insert(0, sys.argv[1])\n"
                "from yaml_subset import parse_yaml_workflow_docs\n"
                "mod = types.ModuleType('yaml')\n"
                "def _safe_load(t):\n"
                "    docs = parse_yaml_workflow_docs(t)\n"
                "    if len(docs) > 1:\n"
                "        raise ValueError('multi-doc')\n"
                "    return docs[0] if docs else None\n"
                "mod.safe_load = _safe_load\n"
                "sys.modules['yaml'] = mod\n"
                "from ci_audit import check_yaml_syntax\n"
                "w, e = [], []\n"
                "check_yaml_syntax(['.github/workflows/ci.yml', '.github/workflows/bad.yml', 'bad_fm.md'], w, e, pathlib.Path(sys.argv[2]))\n"
                "assert not w, w\n"
                "assert any('multi-doc' in x for x in e), e\n"
                "assert any('workflow must be a YAML mapping' in x for x in e), e\n"
                "assert any('frontmatter owns[0]' in x for x in e), e\n"
                "print('pyyaml_ok')\n"
            )
            res = subprocess.run(
                [sys.executable, "-B", "-c", pyyaml_probe, str(SCRIPT_DIR), str(root)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(res.returncode, 0, res.stderr + res.stdout)
            self.assertIn("pyyaml_ok", res.stdout)
