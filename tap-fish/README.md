# Tap Fish

A sea for small children. Tap the water: a random real sea animal that lives there splashes in. Tap an animal: it reacts. New species go into the sticker book. The round picture button goes to another place (coral reef, seaweed farm, kelp forest, deep ocean, icy sea, open ocean, mangrove, highland stream, rainforest river, fish pond); the coral button opens a tray to plant corals, seaweeds and other slow life on the sand; the fish-and-tick button chooses which unlocked animals may come to this place (the dice goes back to any animal).

    python art.py            # redraw www/art and www/animals.js from ../cards (needs ../cards/requirements.txt)
    node test.js [folder]    # play it in a phone-sized browser (needs Playwright), optionally saving screenshots
    android/build.sh         # make the APK, see the notes at the top of that file

- `www/`: the whole game. Open `www/index.html` in any browser.
- `art.py`: every species, with its real length, its real colour forms, and the card or drawing it comes from. Only add what exists in nature.
- `draw.py`: whole animals drawn for the game: species without a card, and those whose card hides part of the body.
- `draw_sea.py`: more of them, built from one drawing tool per body type, each with its movement and real length.
- `draw_more.py`: a third set in the same form, with tools for seals and swimming penguins.
- `draw_fresh.py`: freshwater animals, with tools for trout, catfish, newts, crocodiles, frogs, otters and water insects.
- `decor.py`: corals, seaweeds and other decorations drawn for the game. Living things that stay put or barely move are decorations: they are not in the sticker book or its count.
- `nature.py`: where each species lives, its page in the book, and what it does when tapped.
- `facts.py`: Latin name, region, food and fun fact of every animal, in English and Indonesian, for the sticker pages.
- `android/`: a small app that shows `www/` full screen. It asks for no permissions, so it cannot go online.

Rules agreed for the design: no reading needed, no way to lose, no score; at most 5 to 40 animals (the fish button), then the oldest swims away; living animals only; every species has one fixed size, squeezed from its real length (10 times longer shows as twice as long); each place shows only what lives there; with the tray open a tap on the sand plants or pulls out (at most 24 per place, then the oldest goes), with it closed decorations just react; species not found yet are 15 times more likely; sounds are pops and chimes, no music. The signing key is never committed.
