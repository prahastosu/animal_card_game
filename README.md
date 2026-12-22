# Tree of life cards

One Python script per end group of the tree. Each script holds only that group's drawing.

    pip install -r requirements.txt
    python groups/iguanodontia.py   # one card -> out/iguanodontia.svg and .png (1000 x 1400)
    python groups/_card.py          # every card, plus how many groups are still to draw

- `tree.txt`: names, dates and examples for all 619 cards. Edit text here, not in the scripts.
- `groups/_card.py`: the shared frame, colours and text layout.
- `groups/<group>.py`: SVG art on a 448 x 333 canvas. The file name must match the group name in `tree.txt`.
  Living groups use natural colour; extinct groups stay fossil grey-brown. Every drawing needs surface texture, light and shade, not flat fills.
- `fonts/`: Fira Sans, SIL Open Font License.
