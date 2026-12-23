# Tap Fish

A sea for small children. Tap the water: a random real sea animal splashes in. Tap an animal: it reacts. New species go into the sticker book.

    python art.py            # redraw www/art and www/animals.js from ../cards (needs ../cards/requirements.txt)
    node test.js [folder]    # play it in a phone-sized browser (needs Playwright), optionally saving screenshots
    android/build.sh         # make the APK, see the notes at the top of that file

- `www/`: the whole game. Open `www/index.html` in any browser.
- `art.py`: every species, with its real length, its real colour forms, and the card or drawing it comes from. Only add what exists in nature.
- `draw.py`: whole animals drawn for the game: species without a card, and those whose card hides part of the body.
- `draw_sea.py`: more of them, built from one drawing tool per body type, each with its movement and real length.
- `android/`: a small app that shows `www/` full screen. It asks for no permissions, so it cannot go online.

Rules agreed for the design: no reading needed, no way to lose, no score; at most 5 to 40 animals (the fish button), then the oldest swims away; living animals only; every species has one fixed size, squeezed from its real length (10 times longer shows as twice as long); species not found yet are 15 times more likely; sounds are pops and chimes, no music. The signing key is never committed.
