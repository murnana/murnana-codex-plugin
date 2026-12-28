#!/usr/bin/env python3
"""Validate the Codex plugin catalog and PR version policy."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path, PurePosixPath
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
MARKETPLACE = ROOT / ".agents/plugins/marketplace.json"
PLUGIN_DIR = ROOT / "plugins"
README = ROOT / "README.md"
DOCS_DIR = ROOT / "docs/plugins"
SEMVER = re.compile(r"^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$")
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
CLAUDE_ONLY_SKILL_FIELDS = {"allowed-tools", "disable-model-invocation", "hooks", "model", "when_to_use"}


class Checks:
    """プラグイン検証で見つかったエラーを集約する。"""

    def __init__(self) -> None:
        self.errors: list[str] = []

    def error(self, path: Path | str, message: str) -> None:
        """対象の場所と理由をエラー一覧に追加する。

        Args:
            path: エラーが見つかったファイルまたは項目。
            message: エラーの内容。
        """
        self.errors.append(f"{path}: {message}")

    def json_file(self, path: Path) -> dict[str, Any] | None:
        """JSON ファイルを読み込み、オブジェクトを返す。

        Args:
            path: 読み込む JSON ファイル。

        Returns:
            JSON オブジェクト。読み込みまたは形式の検証に失敗した場合は None。
        """
        try:
            value = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            self.error(path.relative_to(ROOT), f"invalid JSON ({exc})")
            return None
        if not isinstance(value, dict):
            self.error(path.relative_to(ROOT), "top-level JSON value must be an object")
            return None
        return value

    def catalog(self) -> tuple[dict[str, Any] | None, dict[str, Path]]:
        """マーケットプレイス定義とローカルプラグインの参照先を検証する。

        Returns:
            マーケットプレイス定義と、名前をキーにしたローカルパッケージのパス。
            定義を読み込めない場合、マーケットプレイス定義は None。
        """
        marketplace = self.json_file(MARKETPLACE)
        if marketplace is None:
            return None, {}
        if not isinstance(marketplace.get("name"), str) or not marketplace["name"].strip():
            self.error(".agents/plugins/marketplace.json", "name must be a non-empty string")
        plugins = marketplace.get("plugins")
        if not isinstance(plugins, list):
            self.error(".agents/plugins/marketplace.json", "plugins must be an array")
            return marketplace, {}

        catalog_names: set[str] = set()
        local_packages: dict[str, Path] = {}
        for index, entry in enumerate(plugins):
            where = f".agents/plugins/marketplace.json:plugins[{index}]"
            if not isinstance(entry, dict):
                self.error(where, "entry must be an object")
                continue
            name = entry.get("name")
            if not isinstance(name, str) or not SLUG.fullmatch(name):
                self.error(where, "name must be a lowercase kebab-case plugin name")
                continue
            if name in catalog_names:
                self.error(where, f"duplicate plugin name '{name}'")
            catalog_names.add(name)

            source = entry.get("source")
            if not isinstance(source, dict):
                self.error(where, "source must be an object")
                continue
            source_type = source.get("source")
            if source_type == "local":
                raw_path = source.get("path")
                if not isinstance(raw_path, str) or not raw_path.startswith("./"):
                    self.error(where, "local source.path must start with './'")
                    continue
                relative = PurePosixPath(raw_path[2:])
                if not relative.parts or ".." in relative.parts or relative.is_absolute():
                    self.error(where, "local source.path must stay inside the repository")
                    continue
                package_dir = ROOT.joinpath(*relative.parts).resolve()
                if ROOT.resolve() not in package_dir.parents:
                    self.error(where, "local source.path resolves outside the repository")
                    continue
                if not package_dir.is_dir():
                    self.error(where, f"local package directory does not exist: {raw_path}")
                else:
                    local_packages[name] = package_dir
            elif source_type == "git-subdir":
                if not isinstance(source.get("url"), str) or not source["url"].strip():
                    self.error(where, "git-subdir source requires a non-empty url")
                if not isinstance(source.get("path"), str) or not source["path"].strip():
                    self.error(where, "git-subdir source requires a non-empty path")
            elif source_type == "url":
                if not isinstance(source.get("url"), str) or not source["url"].strip():
                    self.error(where, "url source requires a non-empty url")
            else:
                self.error(where, f"unsupported source type '{source_type}'")

            policy = entry.get("policy")
            if not isinstance(policy, dict):
                self.error(where, "policy must be an object")
            else:
                if policy.get("installation") not in ("AVAILABLE", "INSTALLED_BY_DEFAULT", "NOT_AVAILABLE"):
                    self.error(where, "policy.installation has an unsupported value")
                if policy.get("authentication") not in ("ON_INSTALL", "ON_USE"):
                    self.error(where, "policy.authentication has an unsupported value")
            if not isinstance(entry.get("category"), str) or not entry["category"].strip():
                self.error(where, "category must be a non-empty string")
            interface = entry.get("interface")
            if not isinstance(interface, dict) or not isinstance(interface.get("displayName"), str) or not interface["displayName"].strip():
                self.error(where, "interface.displayName must be a non-empty string")

        return marketplace, local_packages

    def package(self, name: str, package_dir: Path) -> str | None:
        """プラグイン定義と配下のスキルを検証する。

        Args:
            name: マーケットプレイスに登録されたプラグイン名。
            package_dir: プラグインのディレクトリー。

        Returns:
            有効な形式のバージョン文字列。定義を読み込めない場合は None。
        """
        manifest_path = package_dir / "plugin.json"
        manifest = self.json_file(manifest_path)
        if manifest is None:
            return None
        if manifest.get("name") != name:
            self.error(manifest_path.relative_to(ROOT), f"name must match marketplace entry '{name}'")
        version = manifest.get("version")
        if not isinstance(version, str) or not SEMVER.fullmatch(version):
            self.error(manifest_path.relative_to(ROOT), f"version must be MAJOR.MINOR.PATCH without a 'v' prefix (got {version!r})")

        skill_dirs = sorted((package_dir / "skills").glob("*/"))
        skill_files = [skill_dir / "SKILL.md" for skill_dir in skill_dirs if (skill_dir / "SKILL.md").is_file()]
        if not skill_files:
            self.error(package_dir.relative_to(ROOT), "package must contain at least one skills/<name>/SKILL.md")
        seen_skill_names: set[str] = set()
        for skill_path in skill_files:
            self.skill(skill_path, seen_skill_names)
        return version if isinstance(version, str) else None

    def skill(self, path: Path, seen_names: set[str]) -> None:
        """スキルの frontmatter と本文を検証する。

        Args:
            path: 検証する SKILL.md のパス。
            seen_names: 同じプラグイン内で既に確認したスキル名。
        """
        relative = path.relative_to(ROOT)
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            self.error(relative, f"cannot read skill ({exc})")
            return
        match = re.match(r"\A---\s*\n(.*?)\n---\s*\n(.*)\Z", text, re.DOTALL)
        if not match:
            self.error(relative, "must start with YAML frontmatter")
            return
        frontmatter, body = match.groups()
        fields = set(re.findall(r"(?m)^([A-Za-z0-9_-]+):", frontmatter))
        for field in sorted(fields & CLAUDE_ONLY_SKILL_FIELDS):
            self.error(relative, f"frontmatter field '{field}' is Claude Code-specific; use Codex skill instructions instead")
        name_match = re.search(r"(?m)^name:\s*['\"]?([^\s'\"#]+)", frontmatter)
        description_match = re.search(r"(?m)^description:\s*(\S.*)$", frontmatter)
        if not name_match:
            self.error(relative, "frontmatter requires a non-empty name")
        else:
            skill_name = name_match.group(1)
            if not SLUG.fullmatch(skill_name):
                self.error(relative, f"skill name '{skill_name}' must be lowercase kebab-case")
            if skill_name in seen_names:
                self.error(relative, f"duplicate skill name '{skill_name}' within plugin")
            seen_names.add(skill_name)
        if not description_match:
            self.error(relative, "frontmatter requires a non-empty description")
        if not body.strip():
            self.error(relative, "skill instructions must not be empty")

    def readme(self, expected_names: set[str]) -> None:
        """README のプラグイン一覧をマーケットプレイスと照合する。

        Args:
            expected_names: 一覧に含まれるべきローカルプラグイン名。
        """
        try:
            text = README.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            self.error("README.md", f"cannot read README ({exc})")
            return
        listed = set(re.findall(r"(?m)^\| `([a-z0-9]+(?:-[a-z0-9]+)*)` \|", text))
        if listed != expected_names:
            missing = sorted(expected_names - listed)
            stale = sorted(listed - expected_names)
            self.error("README.md", f"plugin table mismatch (missing={missing}, stale={stale})")

    def documentation(self, local_packages: dict[str, Path]) -> None:
        """Check that every marketplace plugin and skill has a documentation page."""
        documented_plugins = {path.name for path in DOCS_DIR.glob("*/")}
        expected_plugins = set(local_packages)
        if documented_plugins != expected_plugins:
            missing = sorted(expected_plugins - documented_plugins)
            stale = sorted(documented_plugins - expected_plugins)
            self.error("docs/plugins", f"plugin documentation mismatch (missing={missing}, stale={stale})")

        for name, package_dir in sorted(local_packages.items()):
            plugin_docs = DOCS_DIR / name
            if not (plugin_docs / "README.md").is_file():
                self.error(plugin_docs / "README.md", "plugin overview is missing")
            for skill_dir in sorted((package_dir / "skills").glob("*/")):
                if not (skill_dir / "SKILL.md").is_file():
                    continue
                skill_path = plugin_docs / f"{skill_dir.name}.md"
                if not skill_path.is_file():
                    self.error(skill_path, "skill documentation page is missing")

    def version_policy(self, local_packages: dict[str, Path], base_ref: str, head_ref: str) -> None:
        """PR の向き先に応じて変更プラグインの版数ルールを確認する。

        Args:
            local_packages: 名前をキーにしたローカルプラグインのパス。
            base_ref: PR のベースブランチ名。
            head_ref: PR のヘッドブランチ名。
        """
        if base_ref not in {"main", "develop"}:
            return
        result = subprocess.run(
            ["git", "diff", "--name-only", f"origin/{base_ref}...HEAD", "--", "plugins/"],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
        if result.returncode:
            self.error("git", f"could not compare with origin/{base_ref}: {result.stderr.strip()}")
            return
        changed_names = {
            PurePosixPath(line).parts[1]
            for line in result.stdout.splitlines()
            if len(PurePosixPath(line).parts) > 1 and PurePosixPath(line).parts[0] == "plugins"
        }
        if base_ref == "develop" and head_ref == "main":
            return
        for name in sorted(changed_names & local_packages.keys()):
            manifest_path = f"plugins/{name}/plugin.json"
            base_manifest = subprocess.run(
                ["git", "show", f"origin/{base_ref}:{manifest_path}"],
                cwd=ROOT,
                check=False,
                capture_output=True,
                text=True,
            )
            if base_manifest.returncode:
                # 新規プラグインは既存版数との比較を行わない: 初回のパッケージ定義で初期版数を設定するため。
                continue
            try:
                old_version = json.loads(base_manifest.stdout).get("version", "")
            except json.JSONDecodeError:
                self.error(manifest_path, f"base version in origin/{base_ref} is invalid JSON")
                continue
            current_manifest = self.json_file(ROOT / manifest_path)
            if current_manifest is None:
                continue
            current_version = current_manifest.get("version", "")
            if not isinstance(old_version, str) or not SEMVER.fullmatch(old_version):
                self.error(manifest_path, f"base version in origin/{base_ref} is not MAJOR.MINOR.PATCH")
                continue
            if not isinstance(current_version, str) or not SEMVER.fullmatch(current_version):
                continue  # 現在版数の形式検証は繰り返さない: 前段のパッケージ検証が不正値を報告するため。
            old = tuple(map(int, old_version.split(".")))
            current = tuple(map(int, current_version.split(".")))
            if base_ref == "main" and current <= old:
                self.error(manifest_path, f"changed plugin must raise its version for a PR into main ({old_version} -> {current_version})")
            elif base_ref == "develop" and current != old:
                self.error(manifest_path, f"do not change plugin versions in a PR into develop ({old_version} -> {current_version}); bump versions in the release PR into main")


def main() -> int:
    """カタログ、プラグイン、README、版数ルールを検証する。

    Returns:
        検証成功時は 0、エラー時は 1、不正な引数のときは 2。
    """
    checks = Checks()
    marketplace, local_packages = checks.catalog()
    if marketplace is not None:
        directories = {path.name for path in PLUGIN_DIR.glob("*/") if (path / "plugin.json").is_file()}
        catalog_names = set(local_packages)
        for name in sorted(directories - catalog_names):
            checks.error(f"plugins/{name}/plugin.json", "local plugin package is not listed in the marketplace")
        for name in sorted(catalog_names - directories):
            checks.error(".agents/plugins/marketplace.json", f"local entry '{name}' has no plugins/{name}/plugin.json")
        for name, path in sorted(local_packages.items()):
            if (path / "plugin.json").is_file():
                checks.package(name, path)
        checks.readme(catalog_names)
        checks.documentation(local_packages)
        base_ref = ""
        head_ref = ""
        if len(sys.argv) == 3:
            base_ref, head_ref = sys.argv[1:]
            checks.version_policy(local_packages, base_ref, head_ref)
        elif len(sys.argv) != 1:
            print("usage: check_plugins.py [BASE_REF HEAD_REF]", file=sys.stderr)
            return 2

    if checks.errors:
        for error in checks.errors:
            print(f"::error::{error}")
        return 1
    print("Plugin catalog, manifests, skills, README, and version policy are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
