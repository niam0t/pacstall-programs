#!/usr/bin/env python3
"""Track package versions against upstream releases and update README.md."""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
START = "<!-- package-tracker:start -->"
END = "<!-- package-tracker:end -->"
AGENT = "pacstall-package-tracker/1.0"


@dataclass(frozen=True)
class Package:
    name: str
    version: str
    sources: tuple[str, ...]
    homepage: str | None


@dataclass(frozen=True)
class Release:
    version: str
    url: str


@dataclass(frozen=True)
class Result:
    package: str
    current: str
    status: str
    latest: str | None = None
    url: str | None = None


def parse_srcinfo(path: Path) -> dict[str, list[str]]:
    values: dict[str, list[str]] = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values.setdefault(key.strip(), []).append(value.strip())
    return values


def load_packages(directory: Path) -> list[Package]:
    packages = []
    for path in sorted(directory.glob("*/.SRCINFO")):
        info = parse_srcinfo(path)
        if not info.get("pkgver"):
            continue
        sources = tuple(
            value for key, values in info.items()
            if key == "source" or key.startswith("source_")
            for value in values
        )
        packages.append(Package(
            path.parent.name,
            info["pkgver"][0],
            sources,
            next(iter(info.get("url", [])), None),
        ))
    return packages


def github_repo(raw_url: str) -> str | None:
    url = raw_url.strip()
    if "::" in url:
        url = url.rsplit("::", 1)[1]
    try:
        parsed = urlsplit(url.strip().strip("\"'"))
    except ValueError:
        return None
    host = (parsed.hostname or "").lower()
    parts = [part for part in parsed.path.split("/") if part]
    if host == "api.github.com" and len(parts) >= 3 and parts[0] == "repos":
        owner, repo = parts[1:3]
    elif host == "raw.githubusercontent.com" and len(parts) >= 2:
        owner, repo = parts[:2]
    elif host in {"github.com", "www.github.com"} and len(parts) >= 2:
        owner, repo = parts[:2]
    else:
        return None
    repo = repo.removesuffix(".git")
    return f"{owner}/{repo}" if owner and repo else None


def detect_repo(package: Package) -> str | None:
    repos = {repo for source in package.sources if (repo := github_repo(source))}
    if len(repos) == 1:
        return next(iter(repos))
    if len(repos) > 1:
        return None
    return github_repo(package.homepage or "")


def fetch_json(url: str, token: str | None, cache: dict[str, Any]) -> Any:
    if url in cache:
        return cache[url]
    headers = {"Accept": "application/vnd.github+json", "User-Agent": AGENT}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    try:
        with urlopen(Request(url, headers=headers), timeout=25) as response:
            data = json.loads(response.read().decode("utf-8"))
    except HTTPError as error:
        if error.code in {404, 451}:
            # Missing or legally unavailable upstreams cannot be version-checked.
            cache[url] = None
            return None
        raise RuntimeError(f"HTTP {error.code}: {url}") from error
    except (URLError, TimeoutError, json.JSONDecodeError) as error:
        raise RuntimeError(f"Could not retrieve {url}: {error}") from error
    cache[url] = data
    return data


def json_path(data: Any, path: str) -> Any:
    value = data
    for part in path.split("."):
        value = value[int(part)] if isinstance(value, list) else value[part]
    return value


def normalise_version(value: str, override: dict[str, Any]) -> str:
    pattern = override.get("version_regex")
    if pattern:
        match = re.search(pattern, value)
        if not match:
            raise ValueError(f"version_regex did not match {value!r}")
        value = match.groupdict().get("version") or (
            match.group(1) if match.lastindex else match.group(0)
        )
    for prefix in override.get("tag_prefixes", ["v"]):
        if prefix and value.startswith(prefix):
            value = value[len(prefix):]
            break
    if not value:
        raise ValueError("upstream version is empty")
    return value


def get_release(
    provider: str, override: dict[str, Any], repository: str | None,
    token: str | None, cache: dict[str, Any],
) -> Release | None:
    if provider in {"github-release", "github-tags"}:
        repository = override.get("repository") or repository
        if not repository or "/" not in repository:
            raise ValueError("GitHub provider requires owner/repo")
        api = override.get("api_base", "https://api.github.com").rstrip("/")
        if provider == "github-release":
            endpoint = override.get("endpoint") or f"{api}/repos/{repository}/releases/latest"
            data = fetch_json(endpoint, token, cache)
            if not data:
                return None
            raw = data.get("tag_name")
            link = data.get("html_url") or (
                f"https://github.com/{repository}/releases/tag/{quote(str(raw), safe='._-')}"
            )
        else:
            endpoint = override.get("endpoint") or f"{api}/repos/{repository}/tags?per_page=1"
            data = fetch_json(endpoint, token, cache)
            if not data:
                return None
            raw = data[0].get("name") if isinstance(data, list) else None
            link = f"https://github.com/{repository}/tags"
    elif provider == "json":
        endpoint = override.get("endpoint")
        version_path = override.get("version_path")
        if not endpoint or not version_path:
            raise ValueError("json provider requires endpoint and version_path")
        data = fetch_json(endpoint, token, cache)
        if data is None:
            return None
        raw = json_path(data, version_path)
        url_path = override.get("release_url_path")
        link = str(json_path(data, url_path)) if url_path else endpoint
    else:
        raise ValueError(f"unsupported provider: {provider}")
    if raw is None or not str(raw).strip():
        return None
    return Release(normalise_version(str(raw).strip(), override), str(link))


def compare_versions(left: str, right: str) -> int:
    def validate(version: str) -> None:
        result = subprocess.run(
            ["dpkg", "--validate-version", version],
            check=False, capture_output=True, text=True,
        )
        if result.returncode != 0:
            raise ValueError(
                f"unsupported version format {version!r}; configure version_regex for this package"
            )

    def less(a: str, b: str) -> bool:
        result = subprocess.run(
            ["dpkg", "--compare-versions", a, "lt", b],
            check=False, capture_output=True, text=True,
        )
        if result.returncode not in (0, 1) or result.stderr.strip():
            raise ValueError(result.stderr.strip() or f"invalid versions: {a}, {b}")
        return result.returncode == 0

    try:
        validate(left)
        validate(right)
        if less(left, right):
            return -1
        if less(right, left):
            return 1
        return 0
    except FileNotFoundError as error:
        raise RuntimeError("dpkg is required for Debian version comparison") from error


def scan_package(
    package: Package, config: dict[str, Any], token: str | None,
    cache: dict[str, Any],
) -> Result:
    override = config.get("packages", {}).get(package.name, {})
    if override.get("ignore") or override.get("enabled") is False:
        return Result(package.name, package.version, "ignored")
    suffixes = config.get("exclude_suffixes", ["-git"])
    if any(package.name.endswith(s) for s in suffixes) and not override.get("include_git"):
        return Result(package.name, package.version, "ignored")

    repository = override.get("repository") or detect_repo(package)
    provider = override.get("provider", "auto")
    if provider == "auto":
        provider = "github-release" if repository else ""
    if not provider:
        return Result(package.name, package.version, "untracked")

    release = get_release(provider, override, repository, token, cache)
    if release is None:
        return Result(package.name, package.version, "untracked")
    try:
        order = compare_versions(package.version, release.version)
    except ValueError:
        # A release tag that cannot be normalized is not reliable version data.
        return Result(package.name, package.version, "untracked")
    status = "outdated" if order < 0 else "ahead" if order > 0 else "up_to_date"
    return Result(package.name, package.version, status, release.version, release.url)


def render_report(results: list[Result]) -> str:
    outdated = sorted((r for r in results if r.status == "outdated"), key=lambda r: r.package)
    checked = sum(r.status in {"outdated", "up_to_date", "ahead"} for r in results)
    current = sum(r.status == "up_to_date" for r in results)
    ahead = sum(r.status == "ahead" for r in results)
    untracked = sum(r.status == "untracked" for r in results)
    ignored = sum(r.status == "ignored" for r in results)
    lines = [
        f"_Last checked: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}_",
        "",
        f"**Coverage:** {checked} checked · {len(outdated)} outdated · {current} up to date · {ahead} ahead · {untracked} untracked · {ignored} ignored.",
        "",
    ]
    if outdated:
        lines += [
            "| Package | Packaged version | Latest upstream | Release |",
            "|:--------|-----------------:|----------------:|:--------|",
        ]
        for item in outdated:
            package_link = f"[{item.package}](packages/{item.package})"
            release_link = f"[release]({item.url})" if item.url else "—"
            lines.append(
                f"| {package_link} | {item.current} | {item.latest} | {release_link} |"
            )
    else:
        lines.append("_No outdated packages were detected among packages with a supported upstream release source._")
    if untracked:
        lines += [
            "",
            f"_{untracked} packages do not currently have a supported automatic release source. Add an override in .github/package-tracker.json to track them._",
        ]
    return "\n".join(lines)


def update_readme(content: str, report: str) -> str:
    if content.count(START) != 1 or content.count(END) != 1:
        raise ValueError("README.md must contain exactly one package-tracker marker pair")
    start = content.index(START) + len(START)
    end = content.index(END)
    if end < start:
        raise ValueError("README.md package-tracker markers are out of order")
    return content[:start] + "\n\n" + report + "\n" + content[end:]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=ROOT / ".github/package-tracker.json")
    parser.add_argument("--packages-dir", type=Path, default=ROOT / "packages")
    parser.add_argument("--readme", type=Path, default=ROOT / "README.md")
    parser.add_argument("--update-readme", action="store_true")
    parser.add_argument(
        "--workers",
        type=int,
        default=8,
        help="number of concurrent upstream checks (default: 8)",
    )
    args = parser.parse_args()
    try:
        config = json.loads(args.config.read_text(encoding="utf-8"))
        if config.get("schema_version") != 1 or not isinstance(config.get("packages", {}), dict):
            raise ValueError("invalid package-tracker configuration")
        for name, override in config.get("packages", {}).items():
            provider = override.get("provider", "auto")
            if provider not in {"auto", "github-release", "github-tags", "json"}:
                raise ValueError(f"unsupported provider {provider!r} for {name}")
        packages = load_packages(args.packages_dir)
        if not packages:
            raise RuntimeError(f"no .SRCINFO files found under {args.packages_dir}")
        token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
        cache: dict[str, Any] = {}
        results: list[Result] = []
        errors = []
        with ThreadPoolExecutor(max_workers=max(1, args.workers)) as executor:
            futures = {
                executor.submit(scan_package, package, config, token, cache): package
                for package in packages
            }
            for completed, future in enumerate(as_completed(futures), start=1):
                package = futures[future]
                try:
                    result = future.result()
                    results.append(result)
                    if completed % 10 == 0 or completed == len(packages):
                        print(
                            f"Checked {completed}/{len(packages)} packages",
                            file=sys.stderr,
                        )
                except (RuntimeError, ValueError, KeyError, IndexError) as error:
                    errors.append((package.name, str(error)))
        if errors:
            for name, error in errors:
                print(f"ERROR {name}: {error}", file=sys.stderr)
            print("Report update aborted; the existing README section was preserved.", file=sys.stderr)
            return 1
        report = render_report(results)
        print(report)
        if args.update_readme:
            before = args.readme.read_text(encoding="utf-8")
            after = update_readme(before, report)
            if after != before:
                args.readme.write_text(after, encoding="utf-8")
                print(f"Updated {args.readme}")
            else:
                print(f"{args.readme} is already up to date")
    except (OSError, json.JSONDecodeError, RuntimeError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
