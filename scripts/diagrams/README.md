# Guide diagrams: how they are drawn

This is the house style for the labelled drawings on the guides, and the recipe for making more. Rob
approved the look on 29/12/2026: **keep every new drawing the same as these.** They are our own work,
drawn in code, with no stock art and no AI-generated pictures.

Each drawing has one source file here. Its folder and file name match the finished SVG:

    scripts/diagrams/parts-of-a-door/ledged-and-braced-door-labelled-diagram.py
    public/images/guides/parts-of-a-door/ledged-and-braced-door-labelled-diagram.svg

Never edit an SVG by hand. Change its source file and build it again.

## Commands

    python3 scripts/diagrams/build.py --check             rebuild everything and compare it with the live files
    python3 scripts/diagrams/build.py floor               build every drawing with "floor" in its path
    python3 scripts/diagrams/build.py floor --preview     the same, plus PNGs at desktop and phone width

Needs Python 3 with `numpy` and `fonttools`, and `npm install` done (the lettering font comes from
`node_modules`). `--preview` also needs `playwright`. None of this runs on Cloudflare. Only the
finished SVGs are published.

Changed `svgd.py`? Run `--check`. Every drawing must still say "same as live".

## The look

| Thing | Rule |
|---|---|
| Canvas | 1800 wide. Height to suit, usually 1100 to 2250. No empty bands left at the edges. |
| Background | Cream `#fbf7ee`, always. |
| Outlines | Dark brown `#3a2818`, 2.4 to 2.8 thick, rounded joins. Thinner (1.4 to 2) for grain and board joints. Never black. |
| Colours | Flat fills from `PAL` in `svgd.py`. No gradients, shadows or textures. In 3D, `solid` and `box` shade each face for you. |
| Lettering | Source Serif 4 semibold, the site body font, turned into outlines so it looks the same everywhere. |
| Labels | Size 56, near-black `#1a1814`. Never under 52. On a phone, 56 comes out at about 11px. Short notes and figures inside a drawing can go down to 46. |
| Panel headings | Size 64 to 72. Brown `#7e5630` or near-black. |
| Leader lines | One straight brown line with a cream edge, ending in a brown dot **on** the part. |
| Red `#a63a22` | Only for what is wrong: rubbing, movement, a loose fixing. |
| Wording | The word the guide uses, one to four words, sentence case, no full stop. Same spelling as the table beside it. |

## Which kind of drawing

- **Cutaway in 3D**: the main drawing at the top of a guide. Every part labelled, about 14 to 16 labels.
  Layers step back so each one can be seen. Example: `parts-of-a-wooden-floor-labelled-diagram`.
- **Slice through**: what is hidden behind or underneath. Example: `door-lining-architrave-section-diagram`.
- **Side by side**: good against bad, or one type against another. Two or three panels, each with a heading.
  Example: `door-sticking-dropped-swollen-gap-diagram`.
- **Zones**: where you can and cannot do something, with a colour key. Example:
  `where-to-notch-and-drill-floor-joists-diagram`.

A guide has one main cutaway and about four or five smaller drawings, each next to the words it explains.

## Drawing a new one

```python
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1200,'One plain sentence saying what the drawing shows')

# Flat drawing: x goes right, y goes down
s.rect(300,470,200,430,PAL['joist'],'joist')                 # x, y, width, height, colour, part name
s.poly([(60,380),(900,380),(900,470),(60,470)],PAL['oak'],'board')
s.label('Joist',620,1050,(420,800),'joist')                  # words, x, y, point it touches, part name

# 3D drawing: x runs across, y runs away from you, z goes up, all in metres
# s.cam(-32,27,425,(1250,1000))                              # turn, tilt, scale, where 0,0,0 lands
# s.box((0,0,0),(.055,2.3,.18),PAL['joist'],'joist')         # near corner, far corner, colour, name
# s.label('Joist',1300,1150,V(0,.3,.09),'joist')

# Shapes with notches, such as a tenon, a dovetail or a moulding: draw the outline once and push it through
# s.ext([(0,0),(.3,0),(.3,.1),(0,.1)],lambda u,v,w:V(u,w,v),0,.05,PAL['oak'],'rail')   # outline, where it goes, from, to
# s.cyl(V(0,0,0),V(.1,0,0),.01,PAL['oak'],'dowel')           # round peg or dowel: one end, other end, radius

s.finish(out(__file__))
```

- **Things drawn later sit on top.** In 3D, draw the far things first. With the turn at -32 you are looking
  from the front left, so draw from right to left and back to front. Get it wrong and a noggin
  appears in front of the joist that should hide it.
- **Every label is checked.** `finish` prints `MISS` if a dot is not on its named part, `OVERLAP` if two
  labels clash, and `EDGE` if one runs off the canvas. Do not publish until it prints `ok`.
- **Keep leader lines from crossing** each other or running through another label. The check does not catch that, so look.
- Use a fixed `random.seed` for speckles, so the file comes out the same every time.

## Before it goes on the site

1. `build.py <name> --preview`, then look at **both** PNGs. Can you read every label at phone width?
2. Is it right? The parts must sit where a joiner would put them. Check any figure against an official source,
   and link the source in the guide.
3. File size about 40 to 120 KB. SVGs are the one exception to the WebP rule.
4. File name: kebab-case, says what it shows, ends in `-diagram`.
5. On the page, use the `<figure>` markup from `src/pages/guides/parts-of-a-wooden-floor.astro`. Set `width` and
   `height` to the canvas size, write alt text that names the parts, and add a short caption. Do not use an SVG as
   the `ogImage`. That has to be a real photo.

## Not made with this tool

The drawings on the roof and staircase guides came before it and are WebP pictures with no source file here.
