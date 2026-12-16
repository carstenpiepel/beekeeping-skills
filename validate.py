"""Validate the two catalogs and every standalone guide before release."""
import json
import re
from datetime import date
from pathlib import Path

import yaml

root = Path(__file__).resolve().parent
plugin = root / "plugins/beekeeping"


def check(ok, message):
    if not ok:
        raise SystemExit(message)


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


for host in (".agents/plugins", ".claude-plugin"):
    catalog = read(root / host / "marketplace.json")
    entry, = catalog["plugins"]
    check(catalog["name"] == "beekeeping-skills" and entry["name"] == "beekeeping", host)
    source = entry["source"]
    if host == ".agents/plugins":
        check(source["source"] == "local", host)
        source = source["path"]
    check(source == "./plugins/beekeeping", host)

manifest = read(plugin / "plugin.json")
version = manifest["version"]
check(re.fullmatch(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)", version), "version")
check(manifest["name"] == "beekeeping", "plugin name")
check(read(plugin / ".claude-plugin/plugin.json") ==
      {k: v for k, v in manifest.items() if k != "$schema"}, "manifest mismatch")
check("MIT License" in (root / "LICENSES/MIT.txt").read_text(), "MIT license")
check("Attribution-ShareAlike" in (root / "LICENSES/CC-BY-SA-4.0.txt").read_text(), "content license")
guides = list((plugin / "skills").iterdir())
check(guides, "empty plugin")
allowed = {plugin / "plugin.json", plugin / ".claude-plugin/plugin.json"}


def validate_guide(folder, expected_version):
    path = folder / "SKILL.md"
    text = path.read_text(encoding="utf-8")
    prefix, header, body = text.split("---\n", 2)
    meta = yaml.safe_load(header)
    check(not prefix and meta["name"] == folder.name and len(folder.name) <= 64
          and re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", folder.name), path)
    check(0 < len(meta["description"].strip()) <= 1024, path)
    check(meta["license"] == "CC-BY-SA-4.0" and "https://creativecommons.org/licenses/by-sa/4.0/" in body, path)
    info = meta["metadata"]
    check(info["version"] == expected_version and info["region"] and info["title"], path)
    check(str(date.fromisoformat(info["sources_checked_on"])) in body, path)
    check(all(isinstance(v, str) for v in info.values()), path)
    claims, sources = body.split("## Sources", 1)
    keys = set(re.findall(r"\[([A-Z0-9]+)\]", claims))
    check(len(keys) >= 2 and all(f"[{key}]: https://" in sources for key in keys), path)
    check("Beekeeping Skills contributors" in body, path)


for folder in guides:
    allowed.add(folder / "SKILL.md")
    validate_guide(folder, version)

treatment = plugin / "skills/varroa-treatment"
check(treatment in guides and plugin / "skills/varroa-monitoring" in guides, "missing guide")
products = treatment / "products.md"
allowed.add(products)
check(products.is_file() and not products.is_symlink(), products)
entry = (treatment / "SKILL.md").read_text()
reference = products.read_text()
check("(products.md)" in entry and "(SKILL.md)" in reference, "broken product links")
for document in (entry, reference):
    check("**Draft" not in document and "**Review copy" not in document, "draft treatment guide")
    check(f"/tree/v{version}/plugins/beekeeping/skills/varroa-treatment" in document,
          "treatment attribution")

for path in plugin.rglob("*"):
    check(not path.is_symlink() and (path.is_dir() or path in allowed), path)
print(f"Validated Beekeeping Skills {version} ({len(guides)} guides)")
