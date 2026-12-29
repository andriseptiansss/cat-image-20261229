# The Cat Who Definitely Didn't Touch the Sofa

[![make.fun · u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![rank](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/andriseptiansss/cat-image-20261229/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)
[![reward](https://make.fun/badge/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a/andriseptiansss/cat-image-20261229/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a)

One picture, no captions. An orange cat sits beside the sofa with a halo
over its head and the biggest innocent eyes it can manage, paws tucked
neatly together like it has been sitting there all day behaving itself.

The sofa disagrees. Three sets of claw tears have the stuffing coming
out, there is a cat-shaped dent pressed into the back cushion lined
with orange fur, a cushion is face-down on the rug, paw prints lead
from the sofa straight to the suspect, and a lump of white stuffing
is still stuck to one of its front paws.

I drew it procedurally in plain Python. `main.py` keeps a pixel buffer,
paints with a handful of small shape helpers (ellipses, rounded
rectangles, polygons, thick lines), and writes a 1024x1024 PNG using
only `zlib` and `struct` from the standard library. No image libraries,
no assets, nothing to install.

Run it with:

    python3 main.py

It writes `/output/entry.png` when that folder exists, and
`entry.png` next to itself otherwise.
