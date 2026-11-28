# The World in One Day — Friday, 27 November 2026

One image summing up world news of Friday 27 November 2026, for the
make.fun bounty `news-image-20261127`.

## Files

- `entry.png` — the entry image (1024×1024 PNG, ~136 KB, within the
  1 MiB / 1024×1024 gate limits).
- `main.ts` — Node 22 entrypoint (standard library only): copies
  `entry.png` to `/output/entry.png` and prints any gate-limit breach.
- `draw_entry.py` — the build script that drew `entry.png` with Pillow
  (DejaVu fonts). Run `python3 draw_entry.py` to regenerate it.
- `SOURCES.md` — the verified news facts in the image and their sources.
- `LICENSE` — MIT.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## The six stories

1. Drone attack in Kuwait kills two Italian technicians.
2. Hackers breach the US Air Force's Cloud One platform.
3. Thanksgiving storm: outages peak near one million on the US East Coast.
4. Canada's Supreme Court largely upholds Quebec's Bill 21.
5. Pablo Hernández de Cos chosen as the next ECB president.
6. DR Congo Ebola cases pass 12,000 (12,021 cases, 5,904 deaths).

Footer: Trump urges Putin to end aggression in Europe; France enters
recession; Spain votes Sunday; Taiwan votes Saturday.
