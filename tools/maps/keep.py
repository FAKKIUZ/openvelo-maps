#!/usr/bin/env python3
"""List the files of published regions that this build did not make, so the new release keeps them.
SPDX-License-Identifier: GPL-3.0-or-later

Usage: keep.py <catalog.json of the latest release> <maps-dir>           prints "<folder> <name>" per file to fetch
       keep.py <catalog.json of the latest release> <maps-dir> --check   verifies the fetched files
"""
import hashlib, json, pathlib, re, sys

catalog, root = json.load(open(sys.argv[1], encoding="utf-8")), pathlib.Path(sys.argv[2])
check = sys.argv[3:] == ["--check"]
for region in catalog["regions"]:
    folder = region["path"]
    if not re.fullmatch(r"[a-z0-9-]+(/[a-z0-9-]+){1,2}", folder):
        sys.exit(f"bad path: {folder}")
    for f in region["files"]:
        if not re.fullmatch(r"[a-z0-9-]+\.(map|ovroads|ovtowns)", f["name"]):
            sys.exit(f"bad name: {f['name']}")
        path = root / folder / f["name"]
        if check:
            with path.open("rb") as h:
                got = hashlib.file_digest(h, "sha256").hexdigest()
            # a region rebuilt by this run has new bytes; only untouched ones must match
            if (root / folder / ".kept").exists() and got != f["sha256"]:
                sys.exit(f"sha256 differs: {path}")
        elif not path.exists():
            print(folder, f["name"])
