# Tap Fish

A sea for small children. Tap the water: a random real sea animal splashes in. Tap an animal: it reacts. New species go into the sticker book.

    python art.py            # redraw www/art and www/animals.js from ../cards (needs ../cards/requirements.txt)
    node test.js [folder]    # play it in a phone-sized browser (needs Playwright), optionally saving screenshots
    android/build.sh         # make the APK, see the notes at the top of that file

- `www/`: the whole game. Open `www/index.html` in any browser.
- `art.py`: which card becomes which species. Add species and colour forms here, only ones that exist in nature.
- `android/`: a small app that shows `www/` full screen. It asks for no permissions, so it cannot go online.

Rules agreed for the design: no reading needed, no way to lose, no score; at most 5 to 40 animals (the fish button), then the oldest swims away; extinct animals are the rare finds, about 1 tap in 15; species not found yet are 5 times more likely; sounds are pops and chimes, no music. The signing key is never committed.
