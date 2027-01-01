# openvelo-maps

Offline maps for [OpenVelo](https://github.com/FAKKIUZ/openvelo), an open source firmware for the GEOID CC700 Pro bike computer.

**Jump to:** [Download a map](#download-a-map) · [Install](#install) · [Update or remove](#update-or-remove) · [Build on your PC](#build-on-your-pc)

## Download a map

Pick your country, then your region.

<!-- countries:start -->
### Asia

| Country | Regions | Updated |
|---|---:|---|
| [Brunei](countries/asia/brunei.md) | 1 | 2026-12-21 |
| [Indonesia](countries/asia/indonesia.md) | 47 | 2026-12-21 |
| [Malaysia](countries/asia/malaysia.md) | 3 | 2026-12-20 |
| [Philippines](countries/asia/philippines.md) | 18 | 2026-12-21 |

### Central America

| Country | Regions | Updated |
|---|---:|---|
| [Caribbean](countries/central-america/caribbean.md) | 10 | 2026-12-29 |
| [Mainland](countries/central-america/mainland.md) | 5 | 2026-12-29 |

### Europe

| Country | Regions | Updated |
|---|---:|---|
| [Andorra](countries/europe/andorra.md) | 1 | 2027-01-01 |
| [Austria](countries/europe/austria.md) | 1 | 2026-12-18 |
| [Belgium](countries/europe/belgium.md) | 1 | 2026-12-18 |
| [Czech Republic](countries/europe/czech-republic.md) | 1 | 2026-12-18 |
| [Denmark](countries/europe/denmark.md) | 1 | 2026-12-17 |
| [Finland](countries/europe/finland.md) | 5 | 2026-12-19 |
| [France](countries/europe/france.md) | 22 | 2026-12-21 |
| [Germany](countries/europe/germany.md) | 12 | 2026-12-21 |
| [Ireland](countries/europe/ireland.md) | 1 | 2026-12-21 |
| [Italy](countries/europe/italy.md) | 20 | 2026-12-16 |
| [Luxembourg](countries/europe/luxembourg.md) | 1 | 2026-12-17 |
| [Netherlands](countries/europe/netherlands.md) | 1 | 2026-12-18 |
| [Norway](countries/europe/norway.md) | 7 | 2026-12-19 |
| [Poland](countries/europe/poland.md) | 16 | 2026-12-21 |
| [Portugal](countries/europe/portugal.md) | 1 | 2026-12-18 |
| [Slovakia](countries/europe/slovakia.md) | 1 | 2026-12-17 |
| [Spain](countries/europe/spain.md) | 16 | 2026-12-19 |
| [Sweden](countries/europe/sweden.md) | 6 | 2026-12-19 |
| [Switzerland](countries/europe/switzerland.md) | 1 | 2026-12-16 |
| [Turkey](countries/europe/turkey.md) | 5 | 2026-12-19 |
| [United Kingdom](countries/europe/united-kingdom.md) | 7 | 2026-12-20 |

### North America

| Country | Regions | Updated |
|---|---:|---|
| [Canada East](countries/north-america/canada-east.md) | 23 | 2026-12-23 |
| [Canada West](countries/north-america/canada-west.md) | 36 | 2026-12-25 |
| [Mexico](countries/north-america/mexico.md) | 37 | 2026-12-22 |
| [Us Midwest](countries/north-america/us-midwest.md) | 16 | 2026-12-27 |
| [Us Northeast](countries/north-america/us-northeast.md) | 7 | 2026-12-26 |
| [Us South](countries/north-america/us-south.md) | 24 | 2026-12-27 |
| [Us West](countries/north-america/us-west.md) | 25 | 2026-12-27 |

### Oceania

| Country | Regions | Updated |
|---|---:|---|
| [Australia](countries/oceania/australia.md) | 55 | 2026-12-27 |
| [Pacific](countries/oceania/pacific.md) | 17 | 2026-12-27 |

### South America

| Country | Regions | Updated |
|---|---:|---|
| [Argentina](countries/south-america/argentina.md) | 37 | 2026-12-30 |
| [Brazil North](countries/south-america/brazil-north.md) | 50 | 2026-12-30 |
| [Brazil South](countries/south-america/brazil-south.md) | 17 | 2026-12-30 |
| [Chile](countries/south-america/chile.md) | 20 | 2026-12-30 |
| [Guianas](countries/south-america/guianas.md) | 4 | 2026-12-30 |
| [Paraguay](countries/south-america/paraguay.md) | 4 | 2026-12-30 |
| [Venezuela](countries/south-america/venezuela.md) | 9 | 2026-12-30 |

<!-- countries:end -->

More countries will be added. Missing yours? You can [build it on your PC](#build-on-your-pc).

### What is in a map

Included: roads, cycleways, water, railways, place names, and points useful on a ride (such as drinking water, food, shops, bike shops, toilets, pharmacies, stations).

Left out to keep the files small: buildings, land use, sidewalks.

## Install

### Over USB

1. On the device, turn on the USB disk (`Disco USB` in the Italian interface) and connect it to your computer.
2. Create the folder of the region under `openvelo/maps/`, for example `openvelo/maps/europe/italy/toscana/`.
3. Copy the three files of the region into it.
4. **Eject the disk from the computer before unplugging the cable.** Pulling the cable can corrupt a map.
5. Restart the device.

The layout for two regions:

```
openvelo/
  maps/
    europe/
      italy/
        lombardia/
          lombardia.map
          lombardia.ovroads
          lombardia.ovtowns
        toscana/
          toscana.map
          toscana.ovroads
          toscana.ovtowns
```

### Over Wi-Fi, from the device

`Settings > Map > Manage maps` downloads a region without a computer and checks every file against its SHA-256.

The screen has been used on the device over a real Wi-Fi network; if it fails for you, use USB.

## Update or remove

- **Update over USB:** replace the three files with the new ones, eject, restart.
- **Update over Wi-Fi:** download the region again. The new files are installed at the next restart.
- **Remove:** delete the region folder over USB, or use `Manage maps`. A map removed from the device is deleted at the next restart.

Known limit: guidance back to the route uses one roads file at a time, so it cannot compute a way that crosses from one region into another.

## Build on your PC

Maps in this repository are added and published by the maintainer. If you need a region that is not here, you can build it yourself and copy it to your device over USB.

You need Bash, curl, Python 3, a JVM, [Osmosis](https://github.com/openstreetmap/osmosis) 0.49.2 and the `mapsforge-map-writer` 0.25.0 plugin ([the workflow file](.github/workflows/build.yml) shows where both come from).

1. Add a line for your region to your copy of [`areas.tsv`](areas.tsv), tab separated:

   ```
   folder	extract-url	south	west	north	east
   ```

   - `folder`: path under `openvelo/maps/`, for example `europe/austria/tirol`. The last part is the region id.
   - `extract-url`: an `.osm.pbf` that contains the whole region, for example from [download.openstreetmap.fr](https://download.openstreetmap.fr/extracts/).
   - `south west north east`: bounding box in decimal degrees.

2. Run the script with the region id:

   ```sh
   export OSMOSIS_HOME=/path/to/osmosis
   ./make_area.sh tirol out
   ```

3. Copy the folder from `out/` to `openvelo/maps/` on the device, as described in [Install](#install).

Large regions need a lot of memory: the script gives Java 10 GB unless you set `JAVACMD_OPTIONS`. Town files are produced only for the countries listed in the town names step of `make_area.sh`, which also holds the OSM `admin_level` of the municipalities for each country; add your country there. Firmware builds older than December 2026 do not load a `.ovtowns` larger than 2 MB.

## License

Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), available under the [Open Database License](https://opendatacommons.org/licenses/odbl/). Scripts: see [LICENSE](LICENSE).
