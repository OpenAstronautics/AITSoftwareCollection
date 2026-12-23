#!/usr/bin/env python3
"""Validate the OpenAstronautics AIT Software Collection registry and local Markdown links."""
from __future__ import annotations

import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
ORG = "OpenAstronautics"
STATES = {
    "OBSERVED", "HISTORICAL", "PLANNED", "CANDIDATE",
    "NOT_APPLICABLE", "PASS", "PARTIAL", "HOLD", "FAIL", "NOT_RUN",
}
REQUIRED_APP_KEYS = {
    "id", "name", "repo", "visibility", "license", "level", "exception",
    "stack", "target_os", "web_status", "desktop_status", "release_status",
    "version", "observed_ref", "release_url", "qualification_status", "checked_at",
}
EXPECTED_APPS = {"ait-pulse", "ait-toolbox"}
EXPECTED_PACKAGES = {"@ait/ait-ui", "@ait/ait-sdk", "ait-sdk-host"}


def validate() -> None:
    index = json.loads((ROOT / "registry/applications.json").read_text(encoding="utf-8"))
    assert index["schema_version"] == 2 and index["standards_version"] == "0.3.0"
    assert index["organization"] == ORG

    seen: set[str] = set()
    for product in index["applications"]:
        assert REQUIRED_APP_KEYS <= product.keys(), f"Missing keys in {product.get('id')}"
        app_id = product["id"]
        assert re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", app_id) and app_id not in seen, app_id
        assert all(product[k] for k in ("name", "stack", "target_os", "license", "version")), app_id
        seen.add(app_id)
        assert product["level"] in {"L1", "L2", "L3"}, app_id
        assert product["visibility"] == "public", app_id
        assert product["license"] == "Apache-2.0", app_id
        expected_repo = f"https://github.com/{ORG}/{app_id}"
        assert product["repo"] == expected_repo, (app_id, product["repo"])
        for k in ("web_status", "desktop_status", "release_status", "qualification_status"):
            assert product[k] in STATES, (app_id, k)
        assert date.fromisoformat(product["checked_at"])
        if product["release_status"] != "PLANNED":
            assert product["observed_ref"] and re.fullmatch(r"[a-f0-9]{40}", product["observed_ref"]), app_id
            if product["release_url"]:
                url = urlsplit(product["release_url"])
                assert url.scheme == "https" and url.netloc == "github.com" and url.path.startswith(f"/{ORG}/{app_id}/"), app_id
    assert seen == EXPECTED_APPS, f"Expected exact apps {EXPECTED_APPS}, got {seen}"

    packages = json.loads((ROOT / "registry/shared-foundation.json").read_text(encoding="utf-8"))
    assert packages["schema_version"] == 2
    assert packages["standards_version"] == index["standards_version"]
    assert packages["organization"] == ORG

    locked: set[str] = set()
    for pkg in packages["packages"]:
        name = pkg["name"]
        assert name in EXPECTED_PACKAGES and name not in locked, name
        locked.add(name)
        assert pkg["license"] == "Apache-2.0", name
        assert re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+(?:-[0-9A-Za-z.-]+)?", pkg["version"]), name
        expected_repo = f"https://github.com/{ORG}/{'ait-ui' if name == '@ait/ait-ui' else 'ait-sdk'}"
        assert pkg["repository"] == expected_repo, (name, pkg["repository"])
        assert pkg["status"] in {"PLANNED", "CANDIDATE", "PASS", "HOLD"}, name
        if pkg["status"] != "PLANNED":
            assert pkg["source_commit"] and re.fullmatch(r"[a-f0-9]{40}", pkg["source_commit"]), name
            assert pkg["sha256"] and re.fullmatch(r"[a-f0-9]{64}", pkg["sha256"]), name
            assert pkg["release_url"] and pkg["release_url"].startswith(expected_repo + "/releases/"), name
    assert locked == EXPECTED_PACKAGES, f"Expected exact packages {EXPECTED_PACKAGES}, got {locked}"

    for doc in sorted(ROOT.rglob("*.md")):
        if ".git" in doc.parts:
            continue
        text = doc.read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^)\s]+)\)", text):
            url = urlsplit(target)
            if not url.scheme and url.path:
                resolved = (doc.parent / unquote(url.path)).resolve()
                assert resolved.is_relative_to(ROOT) and resolved.is_file(), (doc, target)
    print(f"Validated {len(seen)} applications, {len(locked)} shared packages, and all local Markdown links.")


if __name__ == "__main__":
    validate()
