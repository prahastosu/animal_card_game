# Tap Safari

The land sister of [Tap Fish](../tap-fish/README.md), for small children. Tap the land: a random real animal that lives there comes. Tap an animal: it reacts, and most have a voice. New species go into the sticker book. The round picture button goes to another place (savanna, river, rainforest, desert, Australian bush, northern forest, mountains, grassland, Arctic, Antarctica, seashore, garden, night, cave, farm, city); the plant button opens a tray to plant trees, flowers and rocks; the paw-and-tick button chooses which unlocked animals may come.

    python art.py            # redraw www/art and www/animals.js (needs ../cards/requirements.txt)
    node test.js [folder]    # play it in phone-sized browsers (needs Playwright), optionally saving screenshots
    python web.py            # out/web: the same game in few files, to publish as an artifact
    android/build.sh         # make the APK, see the notes at the top of that file

- `www/`: the whole game. Open `www/index.html` in any browser.
- `species.py`: one line per animal: drawing, movement, real length, places, tap reaction, voice, and its story in English and Indonesian. `SEASIDE` lists the shore animals taken from Tap Fish with their picture and story. Decorations are at the end. Only add what exists in nature; the farm and the city also have the animals that people keep, with their breeds as forms of one species.
- `draw.py`, `draw_more.py`, `draw_small.py`, `draw_night.py`, `draw_home.py`: animals and scenery drawn for the game, with one tool per body type (cat, dog, bear, hoofed animal, bird, owl, snake, lizard, small furry animal, monkey, beetle, bat, soaring bird, moth, frog, tortoise, spider, cricket, dragonfly, cow, horse, sheep, pig, pet dog, pet cat, bee). The rest comes from the cards, cut out by `../cards/groups/_cut.py`.
- `android/`: a small app that shows `www/` full screen. It asks for no permissions, so it cannot go online.

The rules agreed for Tap Fish hold here too. Different: the game starts with at most 10 animals, because land animals share the ground; the garden is seen from close by (`zoom`), so that insects are big enough to tap. The signing key is never committed.
