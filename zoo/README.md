# Zoo

A zoo building game in the look of the first Zoo Tycoon with its expansions. First pilot: lay paths, draw pens on four kinds of ground, buy twelve kinds of land animals, and earn five stars. Open `index.html` in a browser.

    node zoo/rules.test.js      # automatic players: choosing well wins, buying as much as possible does not
    node zoo/life.test.js       # an hour of animal life per kind, without a browser
    node zoo/test.js [folder] [phone, desktop or small]   # plays in a browser, needs playwright; optionally saves screenshots

- `game.js`: all rules, no drawing. Money, needs, visitors, stars, saving. Every price and need is in the tables on top.
- `animals.js`: 3D bodies built in code. `species()` takes a skeleton, rounded limbs and a `paint` function. `Animal.pose()` solves the legs from the feet up, so planted feet never slide. The lion shares the tiger's body (`cat`), the panda and red panda the polar bear's (`bear`). A kind with a `float` line swims when its pen has a big enough pool.
- `scene.js`: ground, fences, plants, visitors, food, shaders.
- `page.js`: camera, fingers, buttons, cards, the loop.

## Agreed

- Classic angled view, four-step turn, zoom. Real proportions. Sunny colours.
- For an adult player, phone first, Android app later.
- The challenge is limited land, and animals that need the right habitat and neighbours. Unhappy animals drive visitors away. No full bankruptcy.
- First 12 animals: lion, plains zebra, giraffe, African elephant, Sumatran tiger, Bornean orangutan, Malayan tapir, Komodo dragon, polar bear, emperor penguin, giant panda, red panda.
- Every animal walks, stands, eats and sleeps. Those that swim well also swim: elephant, tiger, tapir, Komodo dragon, polar bear, penguin. No fighting or climbing in the first version.
- The look is approved, with Classic pixels.
- Skipped for the pilot: climbing and sound.
- Land animals first, then sea animals, dinosaurs late.

`plan.md` has the order of work.
