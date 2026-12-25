# Zoo

A zoo building game in the look of the first Zoo Tycoon with its expansions. So far only the art test: twelve land animals in their pens. `index.html` is all of it: open it in a browser.

    node zoo/test.js [folder]   # browser check, needs playwright; optionally saves screenshots

Animals are 3D bodies built in code when the page opens: `species()` takes a skeleton, rounded limbs and a `paint` function. `Animal.pose()` solves the legs from the feet up, so planted feet never slide. The lion shares the tiger's body (`cat`), the panda and red panda the polar bear's (`bear`). A kind with a `float` line swims when its pen has a pool: it wades in, floats and paddles.

## Agreed

- Classic angled view, four-step turn, zoom. Real proportions. Sunny colours.
- For an adult player, phone first, Android app later.
- The challenge is limited land, and animals that need the right habitat and neighbours. Unhappy animals drive visitors away. No full bankruptcy.
- First 12 animals: lion, plains zebra, giraffe, African elephant, Sumatran tiger, Bornean orangutan, Malayan tapir, Komodo dragon, polar bear, emperor penguin, giant panda, red panda.
- Every animal walks, stands, eats and sleeps. Those that swim well also swim: elephant, tiger, tapir, Komodo dragon, polar bear, penguin. No fighting or climbing in the first version.
- The look of the art test is approved, with Classic pixels.
- Land animals first, then sea animals, dinosaurs late.

`plan.md` has the order of work.
