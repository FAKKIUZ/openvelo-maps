#!/usr/bin/env bash
# Builds <out>/<folder>/<id>.map and .ovroads for one line of areas.tsv and .ovtowns (town borders), all from the same extract.
# Usage: ./make_area.sh <id> <out-dir>      SPDX-License-Identifier: GPL-3.0-or-later
set -euo pipefail
id=$1 out=$2
line=$(awk -F'\t' -v id="$id" '$1 !~ /^#/ { n = split($1, p, "/"); if (p[n] == id) print }' areas.tsv)
[ -n "$line" ] || { echo "no area '$id' in areas.tsv" >&2; exit 1; }
IFS=$'\t' read -r folder url s w n e <<< "$line"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
mkdir -p "$out/$folder"
osmosis=$OSMOSIS_HOME/bin/osmosis
export JAVACMD_OPTIONS="${JAVACMD_OPTIONS:--Xmx10g}"
echo "::group::download extract"
full=${SRC_DIR:-}/${url##*/}
if [ -n "${SRC_DIR:-}" ] && [ -f "$full" ]; then
  # a region file shared by many areas, fetched once by the workflow: map and roads work on a crop of the box
  time "$osmosis" --rb file="$full" --bounding-box top="$n" left="$w" bottom="$s" right="$e" completeWays=yes --wb file="$work/in.pbf"
else
  curl -fsSL --retry 8 --retry-all-errors --retry-delay 45 --connect-timeout 30 -o "$work/in.pbf" "$url"
  full=$work/in.pbf
fi
ls -l "$full" "$work/in.pbf"
df -h "$work"
echo "::endgroup::"
if [ -z "${TOWNS_ONLY:-}" ]; then
echo "::group::map"
time OUT="$out/$folder" tools/maps/build_map.sh "$work/in.pbf" "$id" "$s" "$w" "$n" "$e"
echo "::endgroup::"
echo "::group::roads"
time "$osmosis" --rb file="$work/in.pbf" --bounding-box top="$n" left="$w" bottom="$s" right="$e" completeWays=yes \
  --tf accept-ways 'highway=*' --tf reject-relations --used-node --wx "$work/roads.osm"
time python3 -B -I tools/gen_roads.py "$work/roads.osm" "$out/$folder/$id.ovroads"
rm "$work/roads.osm"
echo "::endgroup::"
fi
# OSM admin_level of the municipalities, per country (the level that holds the town names differs); unlisted countries get no town file
case $folder in
  europe/united-kingdom/scotland-*|europe/united-kingdom/northern-ireland) level=6;;   # no level 8 there: council areas
  europe/andorra/*) level=7;;   # parishes
  europe/ireland/*) level=8;;   # municipal districts
  europe/italy/*|europe/switzerland/*|europe/austria/*|europe/belgium/*|europe/czech-republic/*|europe/finland/*|europe/france/*|europe/luxembourg/*|europe/slovakia/*|europe/spain/*|europe/portugal/*|europe/netherlands/*|europe/united-kingdom/*|europe/germany/*) level=8;;
  europe/denmark/*|europe/norway/*|europe/sweden/*|europe/poland/*) level=7;;
  europe/turkey/*|asia/malaysia/*|asia/brunei/*|asia/philippines/*|asia/indonesia/*|north-america/mexico/*|oceania/australia/*|oceania/pacific/*) level=6;;
  north-america/canada-west/*|north-america/canada-east/*|north-america/us-*) level=8;;
  central-america/*/carib-trinidad-and-tobago) level=4;;
  central-america/*/ca-costa-rica|central-america/*/ca-el-salvador|central-america/*/ca-honduras|central-america/*/ca-nicaragua|central-america/*/ca-panama|central-america/*/carib-jamaica|central-america/*/carib-dominican-republic|central-america/*/carib-puerto-rico|central-america/*/carib-barbados) level=6;;
  central-america/*/carib-haiti|central-america/*/carib-bahamas|central-america/*/carib-guadeloupe|central-america/*/carib-martinique|central-america/*/carib-curacao) level=8;;
  south-america/argentina/*) level=5;;   # departments
  south-america/venezuela/*|south-america/guianas/sa-guyana-*|south-america/guianas/sa-suriname-*) level=6;;
  south-america/*) level=8;;
  *) level="";;
esac
level="${TOWNS_LEVEL:-$level}"
if [ -n "${TOWNS_ONLY:-}" ]; then
  # Rebuild of the town file only: show which admin_levels hold named boundaries inside the box
  echo "::group::admin levels in the box"
  "$osmosis" --rb file="$work/in.pbf" --bounding-box top="$n" left="$w" bottom="$s" right="$e" \
    --tf accept-relations boundary=administrative --used-way --used-node --wx "$work/levels.osm"
  python3 -B -I -c 'import sys, collections, xml.etree.ElementTree as ET
c = collections.Counter()
for _, el in ET.iterparse(sys.argv[1]):
    if el.tag == "relation":
        t = {x.get("k"): x.get("v") for x in el.findall("tag")}
        if "name" in t: c[t.get("admin_level", "?")] += 1
        el.clear()
print(sorted(c.items()))' "$work/levels.osm"
  rm "$work/levels.osm"
  echo "::endgroup::"
fi
if [ -n "$level" ]; then
  echo "::group::town names"
  admin=${full%-latest.osm.pbf}.admin8.pbf     # the workflow filters a shared region file once
  [ "$level" = 8 ] && [ -f "$admin" ] || admin=$full
  "$osmosis" --rb file="$admin" --tf accept-relations boundary=administrative --tf accept-relations admin_level=$level \
    --used-way --used-node --wx "$work/towns.osm"
  time python3 -B -I tools/ovtowns.py "$work/towns.osm" "$out/$folder/$id.ovtowns" "$s" "$w" "$n" "$e" "$level"
  echo "::endgroup::"
fi
find "$out" -type f -printf '%s  %p\n'
