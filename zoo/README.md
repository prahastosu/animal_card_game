# Zoo

A zoo building game in the look of the first Zoo Tycoon with its expansions. Choose the land, lay paths, draw and decorate pens, buy twenty-eight kinds of land animals, hire workers, build benches and shops for visitors, and earn five stars. Open `index.html` in a browser. `android/build.sh` makes the Android app, see the notes at the top of that file.

    node zoo/rules.test.js      # automatic players: choosing well wins, buying as much as possible or hiring nobody does not
    node zoo/life.test.js       # half an hour of animal life per animal, without a browser
    node zoo/test.js [folder] [phone, desktop, small or sound] [hand or full]   # plays in a browser, needs playwright; optionally saves screenshots

- `game.js`: all rules, no drawing. Money, needs, visitors, workers, stars, saving. Every price and need is in the tables on top. `Home` is a pen as one kind of animal knows it: where it can walk, how deep the water is, and the way around things.
- `animals.js`: 3D bodies built in code. `species()` takes a skeleton, rounded limbs and a `paint` function. `Animal.pose()` solves the legs from the feet up, so planted feet never slide. Bodies are shared: `cat` (tiger, lion, cheetah, jaguar, snow leopard, and the dog-like `canine`: wolf, arctic fox), `bear` (polar, brown, both pandas), `horse` (zebra, reindeer, moose), `heavy` (tapir, rhino, hippo, bison), `lizard` (komodo dragon, crocodile, tortoise), `wader` (ostrich, flamingo), `ape` (orangutan, gorilla). A kind with a `float` line can swim. A new kind goes at the end of both `KINDS` and `MAKERS`, because saved zoos store its number.
- `scene.js`: ground, water, fences, plants, toys, visitors, workers, food, shaders.
- `sound.js`: background sound made in code, no audio files: wind, birds and insects per terrain, water and visitors near the view.
- `page.js`: camera, fingers, buttons, cards, the loop.

## Agreed

- Classic angled view, four-step turn, zoom. Real proportions. Sunny colours. Classic pixels.
- For an adult player, phone first, Android app later.
- The challenge is limited land, wages, and animals that need the right habitat and neighbours. Unhappy animals and litter drive visitors away. No full bankruptcy. No fighting.
- First 12 animals: lion, plains zebra, giraffe, African elephant, Sumatran tiger, Bornean orangutan, Malayan tapir, Komodo dragon, polar bear, emperor penguin, giant panda, red panda. Then: white rhino, cheetah, gorilla, jaguar, brown bear, grey wolf, snow leopard, reindeer. Then: hippo, ostrich, giant tortoise, crocodile, flamingo, bison, moose, arctic fox.
- Buying asks first (how many, total price, warnings) and selling takes two taps. A pen takes no more animals than fit without standing inside each other. Saved animals always come back, whatever the buying rules say.
- Visitors need a path from the gate to a pen; the pen's card can lay it. Remove takes away water (pens, lake, river) or anything else. Happy and sad faces show who likes a change.
- Every animal walks, stands, eats, sleeps and plays. Those that swim well also swim. Orangutan and red panda climb the climbing frame.
- Water is painted tile by tile in any shape. Swimmers need a big enough part, others a small pond. Plants, rocks and toys are placed by hand, or by "Do it for me".
- A zookeeper feeds and cleans pens, a cleaner sweeps paths. They find work themselves; a keeper can be tied to pens.
- Every animal has a name, sex, age, food, health, mood and parents; tapping it shows them. A happy male and female have young, never with close family. Young grow up in four days, stay near their mother and draw visitors.
- Hungry animals and dirty pens lead to sickness; a vet cures it. An animal that stays ill too long is taken away by the animal rescue; nothing dies on screen. Starving or very unhappy hunters can break out: visitors run home until a zookeeper, or for money the city, brings the animal back. Nobody gets hurt.
- Visitors get tired and hungry. They rest on benches, buy food (and drop more litter) and, when happy, a gift on the way home. Flowers and lamps near paths help the zoo's good name. Shops cost money every day.
- A new zoo has a size, a terrain (matching pens are cheaper) and maybe a lake or river. More land gets dearer each time. No hills.
- Background sound, with a button to switch it off. No animal calls yet. Land animals first, then sea animals, dinosaurs late.

`plan.md` has the order of work.
