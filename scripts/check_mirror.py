"""Compare the structure of the PL and EN Git checkouts without translating prose."""

import argparse
import ast
import csv
import json
import re
import subprocess
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET

if __package__:
    from .validate import LINK, outside_code
else:
    from validate import LINK, outside_code


def inventory(root):
    paths = subprocess.check_output(
        ["git", "-C", str(root), "ls-files", "-z", "--cached", "--others", "--exclude-standard"]
    )
    return {p.decode("utf-8") for p in paths.split(b"\0") if p}


def markdown(text, language=None):
    sources = re.findall(r"(?:marketplace add|--marketplace) Grzejszczyk/dev-flow-(\w+)", text)
    if language and any(src != language for src in sources):
        raise ValueError(f"installation command targets the wrong edition ({language} expected)")
    body = outside_code(text)
    headings = re.findall(r"^(#{1,6})\s+(.+)$", text, re.MULTILINE)
    links = []
    for raw in LINK.findall(body):
        link = urlsplit(raw)
        path = link.path
        if link.netloc == "github.com" and path.endswith(("/issues/new", "/releases")):
            if language and not path.startswith(f"/Grzejszczyk/dev-flow-{language}/"):
                raise ValueError(f"link targets the wrong edition: {path}")
            path = re.sub(r"/dev-flow-(en|pl)/", "/dev-flow-*/", path)
        links.append((link.netloc, path, link.query, bool(link.fragment)))
    steps = re.findall(r"^(\d+)\. ", body, re.MULTILINE)
    return [level for level, _ in headings], Counter(links), steps, len(sources)


def catalog(pack):
    return (
        pack["skill"],
        {key: len(items) for key, items in pack["triggers"].items()},
        [(item["id"], item["fixture"], len(item["expected"]),
          len(item["forbidden"]), len(item["evidence"])) for item in pack["cases"]],
    )


def manifest(data, language):
    if "plugins" in data:
        data.pop("description", None)
        for plugin in data["plugins"]:
            plugin.pop("description", None)
    else:
        interface = data["extensions"]["com.openai"]["interface"]
        source = f"https://github.com/Grzejszczyk/dev-flow-{language}"
        if data.pop("repository") != source or interface.pop("websiteURL") != source:
            raise ValueError(f"expected source {source}")
        data.pop("description")
        interface.pop("shortDescription")
        interface.pop("longDescription")
    return data


def comparison_key(root, name, language):
    path = root / name
    if path.is_symlink() or not path.resolve().is_relative_to(root.resolve()):
        raise ValueError("unexpected link outside the checkout")
    if name.endswith(".md"):
        return markdown(path.read_text(encoding="utf-8"), language)
    if name.startswith("evals/cases/") and name.endswith(".json"):
        return catalog(json.loads(path.read_text(encoding="utf-8")))
    if name in {"plugin.json", ".claude-plugin/marketplace.json"}:
        return manifest(json.loads(path.read_text(encoding="utf-8")), language)
    if name in {"scripts/validate_evals.py", "tests/test_evals.py", "tests/test_validate.py"}:
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                node.value = ""
        return ast.dump(tree)
    if name.endswith(".yaml"):
        return re.findall(r"^\s*([\w-]+):", path.read_text(encoding="utf-8"), re.MULTILINE)
    if name == "assets/social-preview.png":
        data = path.read_bytes()
        if not data.startswith(b"\x89PNG\r\n\x1a\n") or len(data) >= 1_000_000:
            raise ValueError("expected a PNG under 1 MB")
        return data[16:24]  # Image width and height in IHDR.
    if name == "assets/social-preview.svg":
        image = ET.parse(path)
        # Allow localized text and its font size to differ.
        return [(node.tag, {k: v for k, v in node.attrib.items() if k != "font-size"})
                for node in image.iter()]
    if name == "evals/fixtures/record-editor/records.json":
        records = json.loads(path.read_text(encoding="utf-8"))
        return {key: set(record) for key, record in records.items()}
    if name == "evals/fixtures/record-editor/updates.csv":
        with path.open(encoding="utf-8", newline="") as stream:
            rows = csv.reader(stream)
            return next(rows, []), [(row[:1], len(row)) for row in rows]
    if name.startswith("evals/fixtures/") and name.endswith((".html", ".mjs")):
        text = path.read_text(encoding="utf-8")
        text = re.sub(r'lang="(?:pl|en)"|value="[^"$]*"', "", text)
        text = re.sub(r'>([^<$\n]+)<', '><', text)
        text = re.sub(r"(?<=test\(')[^']+|(?<=, ')[^']+(?='\);)", "", text)
        return re.sub(r"(?<=assert\.match\(page, /)[^/]+(?=/\);)", "", text)
    return path.read_bytes().replace(b"\r\n", b"\n")


def compare(pl, en):
    errors = []
    left, right = inventory(pl), inventory(en)
    for name in sorted(left ^ right):
        errors.append(f"{name}: missing in {'EN' if name in left else 'PL'}")
    for name in sorted(left & right):
        try:
            a = comparison_key(pl, name, "pl")
            b = comparison_key(en, name, "en")
            if a != b:
                errors.append(f"{name}: editions differ")
        except (OSError, KeyError, TypeError, ValueError, SyntaxError, AttributeError) as exc:
            errors.append(f"{name}: {exc}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pl", type=Path)
    parser.add_argument("en", type=Path)
    args = parser.parse_args()
    roots = [args.pl.resolve(), args.en.resolve()]
    if roots[0] == roots[1] or any(not (p / "plugin.json").is_file() for p in roots):
        parser.error("Provide two different plugin repository roots, PL first.")
    errors = compare(*roots)
    for error in errors:
        print(f"ERROR: {error}")
    if not errors:
        print("Mirror structure checked. Review translated content and behavior separately.")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
