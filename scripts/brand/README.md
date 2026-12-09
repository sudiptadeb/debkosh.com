# Project icons

The icon family for the debkosh projects: one tile, one idea per project, drawn with the
weight of Space Grotesk 700 (outlined from `public/fonts/space-grotesk-var.woff2`). White on
an ink tile or ink on white; sky blue (#0EA5E9) marks the one living part of each mark.

| Project | Icon | Wordmark idea |
|---|---|---|
| debkosh | deb under the kosh lid | a lid across d, b, k, h |
| memd | the m hanging from the comb | the comb holds the letters and the d |
| amarit | a drop of amrit in a restart loop | the dot on the i restarts |
| termulaa | prompt chevron and block cursor | a block cursor after the name |
| deskrig | screenshot corners and a pointer | the dot on the i is a pointer |
| keykosh | the k is a key | the first k carries the key's bow |
| synckosh | two linked rings | the o becomes the two rings |
| gulal | a heap of colour as the top of the g | the g's bowl holds the heap |
| etchosts | the slash and the file's lines | etc/hosts with a sky slash |
| project-b | leaf window: a stem, a sky top pane with two dots, a leaf-shaped page | plain name |
| dlauncher | home: a roof over a 2x2 grid of app tiles, the door tile in sky | plain name |

## Export

```sh
python3 -m pip install fonttools brotli
python3 scripts/brand/export.py <out dir>      # SVGs: icon, icon-light, wordmark(-dark), lockup(-dark)
node scripts/brand/render.mjs <out dir>        # PNGs: icon-512, -180, -64, -32
```

Where the exports live: this site's `public/brand/` and `public/favicon.svg`, and
`docs/brand/` in each project's repo, where the README heads with the lockup. Android
launcher icons in termulaa and etchosts redraw the same paths as vector drawables.
