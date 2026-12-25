# Zoo

A zoo building game in the look of the first Zoo Tycoon with its expansions. So far only the art test: an elephant, a tiger and a penguin. `index.html` is all of it: open it in a browser.

    node zoo/test.js [folder]   # browser check, needs playwright; optionally saves screenshots

Animals are 3D bodies built in code when the page opens: `species()` takes a skeleton, rounded limbs and a `paint` function. `Animal.pose()` solves the legs from the feet up, so planted feet never slide.

## Agreed

- Classic angled view, four-step turn, zoom. Real proportions. Sunny colours.
- For an adult player, phone first, Android app later.
- The challenge is limited land, and animals that need the right habitat and neighbours. Unhappy animals drive visitors away. No full bankruptcy.
- First 12 animals: lion, plains zebra, giraffe, African elephant, Sumatran tiger, Bornean orangutan, Malayan tapir, Komodo dragon, polar bear, emperor penguin, giant panda, red panda.
- Every animal walks, stands, eats and sleeps. No fighting, swimming or climbing in the first version.
- The look of the art test is approved, with Classic pixels.
- Land animals first, then sea animals, dinosaurs late.

`plan.md` has the order of work.
