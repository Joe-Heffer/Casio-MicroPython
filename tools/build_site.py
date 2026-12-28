"""Build the documentation site, including the in-browser program runner.

Usage: python tools/build_site.py [--serve]

The pages are the repository's own Markdown files. They are copied into
.site-build/ with the same layout, so relative links keep working, and links
to files that are not part of the site are pointed at GitHub. MkDocs then
writes the site to site/. --serve previews it at http://127.0.0.1:8000/.
"""

import base64
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, ".site-build")
REPO = "https://github.com/Joe-Heffer/Casio-MicroPython"

# MicroPython compiled to WebAssembly, served with the site.
RUNTIME_VERSION = "1.29.0-6"
RUNTIME_URL = (
    "https://registry.npmjs.org/@micropython/micropython-webassembly-pyscript/-/"
    "micropython-webassembly-pyscript-%s.tgz" % RUNTIME_VERSION)
RUNTIME_SHA512 = (
    "kLwGPJFsLY/2aUPmzZxpvauFSmKc0SlJWVvvEttULR0poVQ6W9HV//1fUJyxrGWAxCVDw9aY"
    "qJ0LAog0ZLjYVA==")
RUNTIME_FILES = ("micropython.mjs", "micropython.wasm")


def pages():
    """Return the repository paths that are copied into the site."""
    found = ["README.md", "CONTRIBUTING.md"]
    for folder in ("docs", "programs"):
        for directory, _, names in os.walk(os.path.join(ROOT, folder)):
            for name in names:
                if name.endswith((".md", ".py", ".png")):
                    path = os.path.join(directory, name)
                    found.append(os.path.relpath(path, ROOT).replace(os.sep, "/"))
    return found


def rewrite_links(text, page, included):
    """Point links that leave the site at GitHub."""
    def fix(match):
        target, _, anchor = match.group(1).partition("#")
        if not target or "://" in target:
            return match.group(0)
        path = os.path.normpath(os.path.join(os.path.dirname(page), target))
        path = path.replace(os.sep, "/")
        if os.path.isdir(os.path.join(ROOT, path)):
            path += "/README.md"
            if path in included:
                target = target.rstrip("/") + "/README.md"
        if path not in included:
            path = path.replace("/README.md", "")
            target = "%s/blob/main/%s" % (REPO, path)
        return "](%s%s)" % (target, "#" + anchor if anchor else "")

    return re.sub(r"\]\(([^)\s]+)\)", fix, text)


def runtime():
    """Return the runtime package, downloading it once and checking its hash."""
    cache = os.path.join(ROOT, ".micropython-wasm", RUNTIME_VERSION + ".tgz")
    if not os.path.isfile(cache):
        os.makedirs(os.path.dirname(cache), exist_ok=True)
        with urllib.request.urlopen(RUNTIME_URL, timeout=60) as response:
            data = response.read()
        with open(cache, "wb") as f:
            f.write(data)
    with open(cache, "rb") as f:
        data = f.read()
    if base64.b64encode(hashlib.sha512(data).digest()).decode() != RUNTIME_SHA512:
        os.remove(cache)
        raise SystemExit("MicroPython download does not match its checksum")
    return data


def stage():
    shutil.rmtree(BUILD, ignore_errors=True)
    included = set(pages())
    for page in sorted(included):
        target = os.path.join(BUILD, page)
        os.makedirs(os.path.dirname(target), exist_ok=True)
        if page.endswith(".md"):
            with open(os.path.join(ROOT, page), encoding="utf-8") as f:
                text = rewrite_links(f.read(), page, included)
            with open(target, "w", encoding="utf-8") as f:
                f.write(text)
        else:
            shutil.copy(os.path.join(ROOT, page), target)

    source = os.path.join(ROOT, "site-src")
    shutil.copy(os.path.join(source, "try.md"), BUILD)
    assets = os.path.join(BUILD, "assets")
    shutil.copytree(os.path.join(source, "assets"), assets)
    names = sorted(
        name for name in os.listdir(os.path.join(ROOT, "programs"))
        if os.path.isfile(os.path.join(ROOT, "programs", name, name + ".py")))
    with open(os.path.join(assets, "programs.json"), "w") as f:
        json.dump(names, f)

    os.makedirs(os.path.join(assets, "micropython"))
    with tarfile.open(fileobj=io.BytesIO(runtime())) as package:
        for name in RUNTIME_FILES:
            data = package.extractfile("package/" + name).read()
            with open(os.path.join(assets, "micropython", name), "wb") as f:
                f.write(data)


def main(argv):
    stage()
    command = ["serve"] if "--serve" in argv else ["build", "--strict"]
    return subprocess.call([sys.executable, "-m", "mkdocs"] + command, cwd=ROOT)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
