#!/usr/bin/env python3
"""openvelo: write catalog.json, the list of downloadable maps the device reads. SPDX-License-Identifier: GPL-3.0-or-later

Usage: python3 -B -I tools/maps/catalog.py <maps-dir> <release-tag> <YYYY-MM-DD>
<maps-dir> mirrors openvelo/maps/ on the device. Writes <maps-dir>/catalog.json; downloads and uploads nothing.
Format: docs/architecture/map-distribution.md
"""
import datetime, hashlib, json, pathlib, re, sys

REPO = "https://github.com/FAKKIUZ/openvelo-maps/releases/download"
# countries small enough (under about 300 MB) to be one map: europe/<id>/<id>.map
COUNTRIES = {
    "albania": "Albania", "andorra": "Andorra", "cyprus": "Cipro", "estonia": "Estonia", "kosovo": "Kosovo",
    "latvia": "Lettonia", "liechtenstein": "Liechtenstein", "luxembourg": "Lussemburgo", "malta": "Malta",
    "moldova": "Moldavia", "montenegro": "Montenegro", "north-macedonia": "Macedonia del Nord", "slovenia": "Slovenia",
}
KINDS = ("map", "ovroads", "ovtowns")   # the files of one area, all named after it
REGIONS = {
    "abruzzo": "Abruzzo", "basilicata": "Basilicata", "calabria": "Calabria", "campania": "Campania",
    "emilia-romagna": "Emilia-Romagna", "friuli-venezia-giulia": "Friuli-Venezia Giulia", "lazio": "Lazio",
    "liguria": "Liguria", "lombardia": "Lombardia", "marche": "Marche", "molise": "Molise", "piemonte": "Piemonte",
    "puglia": "Puglia", "sardegna": "Sardegna", "sicilia": "Sicilia", "toscana": "Toscana",
    "trentino-alto-adige": "Trentino-Alto Adige", "umbria": "Umbria", "valle-d-aosta": "Valle d'Aosta", "veneto": "Veneto",
}
SWISS = {"aargau": "Aargau", "appenzell-ausserrhoden": "Appenzell Ausserrhoden", "appenzell-innerrhoden": "Appenzell Innerrhoden", "basel-landschaft": "Basel-Landschaft", "basel-stadt": "Basel-Stadt", "bern": "Bern", "fribourg": "Fribourg", "geneva": "Geneva", "glarus": "Glarus", "grisons": "Graubunden", "jura": "Jura", "lucerne": "Lucerne", "neuchatel": "Neuchatel", "nidwalden": "Nidwalden", "obwalden": "Obwalden", "saint-gallen": "St. Gallen", "schaffhausen": "Schaffhausen", "schwyz": "Schwyz", "solothurn": "Solothurn", "thurgau": "Thurgau", "ticino": "Ticino", "uri": "Uri", "valais": "Valais", "vaud": "Vaud", "zug": "Zug", "zurich": "Zurich"}
# countries published in regions: europe/<country>/<region>/<region>.map
BY_REGION = {"italy": REGIONS, "switzerland": SWISS}


def entry(path):
    if not path.is_file() or path.stat().st_size == 0:
        sys.exit(f"missing or empty: {path}")
    with path.open("rb") as f:
        digest = hashlib.file_digest(f, "sha256").hexdigest()
    return {"name": path.name, "size": path.stat().st_size, "sha256": digest}


def build(root, tag, date):
    if not re.fullmatch(r"[a-z0-9][a-z0-9.-]*", tag):
        sys.exit(f"bad tag: {tag}")
    datetime.date.fromisoformat(date)
    regions = []

    def area(d, name):
        rel = d.relative_to(root).as_posix()
        regions.append({"id": d.name, "name": name, "path": rel,
                        "files": [entry(d / f"{d.name}.{k}") for k in KINDS]})

    europe = root / "europe"
    if not europe.is_dir():
        sys.exit(f"missing folder: {europe}")
    for c in sorted(p for p in europe.iterdir() if p.is_dir()):
        if c.name in COUNTRIES:
            area(c, COUNTRIES[c.name])
        elif c.name in BY_REGION:
            for d in sorted(p for p in c.iterdir() if p.is_dir()):
                if d.name not in BY_REGION[c.name]:
                    sys.exit(f"unknown region folder: {d.name}")
                area(d, BY_REGION[c.name][d.name])
        else:
            sys.exit(f"unknown country folder: {c.name}")
    if not regions:
        sys.exit("no region folders")
    return {"version": 1, "date": date, "base": f"{REPO}/{tag}/",
            "regions": regions}


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    root = pathlib.Path(sys.argv[1])
    text = json.dumps(build(root, sys.argv[2], sys.argv[3]), indent=1) + "\n"
    tmp = root / "catalog.json.part"
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(root / "catalog.json")
    print(root / "catalog.json")
