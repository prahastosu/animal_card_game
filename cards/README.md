# Tree of life cards

Run the commands below from this `cards/` folder.

One Python script per group of the tree, end groups and parent groups. Each script holds only that group's drawing.

    pip install -r requirements.txt
    python groups/iguanodontia.py   # one card -> out/iguanodontia.svg and .png (1000 x 1400)
    python groups/_card.py          # every card, plus how many groups are still to draw
    python strips.py                # pack out/*.png into out/cards/ for the Tree of life page

- `tree.txt`: names, dates and text for all 888 groups (619 end groups, 269 parent groups). Edit text here, not in the scripts.
- `groups/_card.py`: the shared frame, colours and text layout.
- `groups/_theropod.py`, `_dinosaur.py`, `_bird.py`, `_reptile.py`, `_pterosaur.py`, `_mammal.py`, `_feather.py`, `_fish.py`, `_bug.py`, `_soft.py`, `_plant.py`, `_germ.py`: shared drawing tools (legs, claws, paws, horns, feathers, wings, sails, flippers, fur colours, leaves, petals, fruit, microbe walls and whips).
- `groups/<group>.py`: SVG art on a 448 x 333 canvas. The file name must match the group name in `tree.txt`.
  Living groups use natural colour; extinct groups stay fossil grey-brown. Detail level: match `agaricomycetes.py`. Smooth shapes, one shadow, one highlight, a few bold marks, at most a plain ground strip. No fur strokes, skin texture or scenery.
- `fonts/`: Fira Sans, SIL Open Font License.
- `strips.py`: ten cards per image, in the page's own order. Run `_card.py` first.
- `old_page/`: the Tree of life page and its pictures as they were before the new cards. Publish these files again to go back.
- `groups/_group.py`: scenes for parent groups. `member()` cuts a finished animal out of its own card, so end groups must be drawn first; `BACK` lists which pieces of each card are backdrop.

## Koi pond (game)

`koi/index.html` is a separate game in one file: open it in a browser.

    node koi/test.js          # browser check, needs playwright
    koi/android/build.sh      # Android app -> koi/android/out/koi-pond.apk (setup notes are in the script)
