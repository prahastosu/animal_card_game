# Zoo

A zoo building game in the look of the first Zoo Tycoon with its expansions. Choose the land, lay paths, draw and decorate pens, buy forty-seven kinds of animals from the land, the sea and fresh water, fill five animal houses with thirty-four small kinds, hire workers, build shops, rides and decorations for visitors, reach goals, and earn five stars. Open `index.html` in a browser. `android/build.sh` makes the Android app, see the notes at the top of that file.

    node zoo/rules.test.js      # automatic players: choosing well wins, buying as much as possible or hiring nobody does not
    node zoo/life.test.js [pens, small or tanks] [Kind]   # many minutes of animal life per animal, without a browser
    node zoo/big.test.js        # the whole map, old saves, 300 animals
    node zoo/small.test.js      # the small animals stay inside their glass cases and their feet do not slide
    node zoo/test.js [folder] [phone, desktop, small or sound] [hand, late, shops, houses, zoos, tanks or full]   # plays in a browser, needs playwright; optionally saves screenshots

- `game.js`: all rules, no drawing. Money, needs, visitors, workers, stars, saving. Every price and need is in the tables on top. `Home` is a pen as one kind of animal knows it: where it can walk, how deep the water is, and the way around things.
- `animals.js`: 3D bodies built in code. `species()` takes a skeleton, rounded limbs and a `paint` function. `Animal.pose()` solves the legs from the feet up, so planted feet never slide. Bodies are shared: `cat` (tiger, lion, cheetah, jaguar, snow leopard, and the dog-like `canine`: wolf, arctic fox), `bear` (polar, brown, both pandas), `horse` (zebra, reindeer, moose), `heavy` (tapir, rhino, hippo, bison), `lizard` (komodo dragon, crocodile, tortoise), `wader` (ostrich, flamingo), `ape` (orangutan, gorilla). A kind with a `float` line can swim. `swimmer` (dolphins, orca, manatee, shark, arapaima) and `ray` have a `wave` and no legs: they move as a `Swimmer`, inside a tank only. A new kind goes at the end of both `KINDS` and `MAKERS`, because saved zoos store its number.
- `scene.js`: ground, water, fences, plants, toys, visitors, workers, food, shaders.
- `small.js`: the five animal houses and the bodies of the small animals in them. Their movement is a formula of the time, nothing is simulated; `GROWN` says how much larger than life-like each is drawn. Names, prices and houses are in `SMALL` in `game.js`; saves store the word.
- `sound.js`: background sound made in code, no audio files: wind, birds and insects per terrain, water and visitors near the view.
- `page.js`: camera, fingers, buttons, cards, the loop.

## Agreed

- Classic angled view, four-step turn, zoom. Real proportions. Sunny colours. Classic pixels.
- For an adult player, phone first, Android app later.
- The challenge is limited land, wages, and animals that need the right habitat and neighbours. Unhappy animals and litter drive visitors away. No full bankruptcy. No fighting.
- First 12 animals: lion, plains zebra, giraffe, African elephant, Sumatran tiger, Bornean orangutan, Malayan tapir, Komodo dragon, polar bear, emperor penguin, giant panda, red panda. Then: white rhino, cheetah, gorilla, jaguar, brown bear, grey wolf, snow leopard, reindeer. Then: hippo, ostrich, giant tortoise, crocodile, flamingo, bison, moose, arctic fox. Then: camel, oryx (desert), kangaroo, cassowary, capybara, giant anteater, lynx, walrus.
- Animal houses (Extras, Houses): insects, reptiles, aquarium, birds, small mammals. Six cases each, one kind to a case, bought one by one. No names, young or sickness, only food, which a zookeeper brings. Visitors walk past the cases and pay for what lives there. Hungry houses earn nothing. A wipe with Remove leaves a house with animals alone; its card removes it.
- Buying asks first (how many, total price, warnings) and selling takes two taps. A pen takes no more animals than fit without standing inside each other. Saved animals always come back, whatever the buying rules say.
- Visitors need a path from the gate to a pen; the pen's card can lay it. Remove takes away water (pens, lake, river) or anything else. Happy and sad faces show who likes a change.
- Every animal walks, stands, eats, sleeps and plays. Those that swim well also swim. Orangutan and red panda climb the climbing frame.
- Water is painted tile by tile in any shape. Swimmers need a big enough part, others a small pond. Plants, rocks and toys are placed by hand, or by "Do it for me".
- A tank is painted inside any pen, or drawn whole with Pen, Tank. The pen's card sets how high its water stands: at the ground (the start when there is land: animals walk in over a small beach), half, or behind high glass (the start when all tiles are tank; from land a ramp leads up). So sea lions, giant otters, penguins, polar bears and crocodiles use land and tank. Sea and fresh water kinds do not mix. Where no land lies behind the gate there are steps, a deck and a keeper (or vet) in a diving suit who swims in. Every tank has a filter that wears out in five days; the keeper repairs it. Without one the water turns green, the mood drops and animals fall ill.
- Three goals are shown at a time (`GOALS`). They pay money, have no time limit and cost nothing when left undone. The list of animals shows every kind and what it needs.
- Shops, stalls and rides are in `EXTRAS`. Each visitor has a favourite food, buys one thing from each kind of souvenir shop, and takes a few rides. The player sets the price of each: cheap pleases, dear earns more but one in four walks away.
- Stars are the average of the last 50 reviews. Visitors write one on the way out, only about what they met: litter, unhappy or sick animals, green tanks, no food or bench, dear shops, too few kinds, an escape. Some come for one animal, a ride, souvenirs, an aquarium or babies; if the zoo has none of it, one star less. `REVIEWS` holds the costs and the words. The player can answer a complaint or a wish (`REPLIES`): that is a promise for five days, three at most. Kept, the visitor comes back with six friends and gives more stars; broken, one star less. Words alone change nothing.
- A zookeeper feeds and cleans pens, a cleaner sweeps paths. They find work themselves; a keeper can be tied to pens and animal houses. Own places come first; when every keeper has places of their own, they also look after what is nobody's.
- Every animal has a name, sex, age, food, health, mood and parents; tapping it shows them. A happy male and female have young, never with close family. Young grow up in four days, stay near their mother and draw visitors.
- Hungry animals and dirty pens lead to sickness; a vet cures it. An animal that stays ill too long dies. From 60 days on an animal can also die of old age, one in ten each day. It is told in words, and flowers lie on the spot for a while; no blood, no suffering shown. Starving or very unhappy hunters can break out: visitors run home until a zookeeper, or for money the city, brings the animal back. Nobody gets hurt.
- Visitors get tired and hungry. They rest on benches, buy food (and drop more litter) and, when happy, a gift on the way home. Flowers and lamps near paths help the zoo's good name. Shops cost money every day.
- A new zoo has a size, a terrain (matching pens are cheaper) and maybe a lake or river. More land gets dearer each time, up to $8,000. No hills.
- The map is 88 by 66 tiles; zoos saved on the smaller maps before lie in its middle. `MOST` in `game.js` holds the limits: 300 animals, 150 visitors, 60 workers. Animals out of view move in bigger steps, and the ground is painted in pieces, nearest first, so that a big zoo stays playable.
- Up to eight zoos are saved side by side (money, My zoos). The open one saves by itself; a copy is a point to go back to. A zoo that cannot be read is never written over.
- Background sound, with a button to switch it off. No animal calls yet. Dinosaurs come late.

`plan.md` has the order of work.
