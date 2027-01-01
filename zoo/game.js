/* The rules of the zoo, without any drawing, so that node can play it too (see rules.test.js). One tile is 2 metres. */
'use strict';
const TILE = 2, [COLS, ROWS] = globalThis.WORLD || [88, 66], WEST = -COLS, NORTH = -ROWS, GATE = [COLS / 2 - 1, ROWS - 1], DAY = 60, MOST = { animals: 300, staff: 60, guests: 150, pens: 200, extras: 1500 }; // WORLD: tests may ask for the smaller map of before. // the biggest zoo in tiles; the gate; seconds in a day
const SIZES = { small: ['Small', 10, 20, 15], medium: ['Medium', 14, 28, 21], large: ['Large', 18, 36, 27] }; // name, columns west of the middle, columns, rows
const LANDS = { savanna: ['Savanna', 6], jungle: ['Jungle', 7], forest: ['Forest', 6], snow: ['Snow', 9], desert: ['Desert', 5] }; // name, price a tile
/** What a tile of each kind of pen costs here, times its normal price. */
const TERRAINS = { grass: ['Grassland', { savanna: .75, forest: .75, jungle: 1.5, snow: 1.5, desert: 1.5 }], desert: ['Desert', { savanna: .75, forest: 1.5, jungle: 2, snow: 2.5, desert: .5 }], jungle: ['Jungle', { jungle: .5, forest: .75, savanna: 1.5, snow: 2.5, desert: 2 }], snow: ['Snow', { snow: .5, forest: 1, savanna: 2, jungle: 2.5, desert: 2.5 }] };
const WATERS = { none: 'None', lake: 'Lake', river: 'River' }, SOILS = [null, ['Water', 15], ['Sand', 4], ['Mud', 4], ['Tank', 40]]; // ground inside a pen: name, price
const PRICE = { path: 5, bridge: 30, ticket: 10, grant: 60, land: 1500, fill: 10 };
const JOBS = { keeper: ['Zookeeper', 45], cleaner: ['Cleaner', 30], vet: ['Vet', 40] }; // name, wage a day
/** r: how much of the middle is solid, in metres. 0 can be walked through. Shelters take 2 by 2 tiles. */
const THINGS = {
  acacia: { name: 'Acacia', price: 35, land: 'savanna', r: .3 }, thorn: { name: 'Thorn bush', price: 20, land: 'savanna', r: .5 }, tallgrass: { name: 'Tall grass', price: 10, land: 'savanna', r: 0 },
  palm: { name: 'Palm', price: 35, land: 'jungle', r: .25 }, fig: { name: 'Fig tree', price: 40, land: 'jungle', r: .4 }, fern: { name: 'Fern', price: 10, land: 'jungle', r: 0 },
  oak: { name: 'Oak', price: 35, land: 'forest', r: .35 }, bamboo: { name: 'Bamboo', price: 25, land: 'forest', r: .7 }, berry: { name: 'Berry bush', price: 15, land: 'forest', r: .5 },
  pine: { name: 'Snowy pine', price: 35, land: 'snow', r: .35 }, sapling: { name: 'Small pine', price: 20, land: 'snow', r: .25 }, heather: { name: 'Heather', price: 10, land: 'snow', r: 0 },
  cactus: { name: 'Cactus', price: 30, land: 'desert', r: .35 }, agave: { name: 'Agave', price: 20, land: 'desert', r: .45 }, dunegrass: { name: 'Dune grass', price: 10, land: 'desert', r: 0 },
  rock: { name: 'Rock', price: 20, r: .7 }, log: { name: 'Log', price: 15, r: .6 }, shelter: { name: 'Shelter', price: 180, r: 1.7, size: 2 },
  ball: { name: 'Ball', price: 40, r: 0, toy: true }, tyre: { name: 'Tyre swing', price: 120, r: .8, toy: true }, scratch: { name: 'Scratching log', price: 70, r: .35, toy: true }, frame: { name: 'Climbing frame', price: 250, r: .95, toy: true }, ice: { name: 'Ice block', price: 60, r: .5, toy: true },
  // these stand in a tank; green ones count as its plants
  coral: { name: 'Coral rock', price: 60, tank: true, green: true, r: .7 }, weed: { name: 'Water plants', price: 25, tank: true, green: true, r: 0 }, hoop: { name: 'Hoop', price: 90, tank: true, r: 0, toy: true }, bubbles: { name: 'Bubble stone', price: 60, tank: true, r: 0, toy: true },
};
/** For the visitors, on free ground. group: what it is for. Things without `free` must touch a path. cost: what it costs a day; sale: what one visitor pays; pull: how much a ride draws people. near: tiles from which a decoration is seen. */
const EXTRAS = {
  bench: { name: 'Bench', price: 40, group: 'rest', paved: true }, bin: { name: 'Bin', price: 30, group: 'rest', paved: true },
  food: { name: 'Ice cream', price: 500, group: 'food', size: 2, paved: true, cost: 40, sale: 9 }, burger: { name: 'Burger bar', price: 750, group: 'food', size: 2, paved: true, cost: 60, sale: 14 }, drinks: { name: 'Drinks', price: 280, group: 'food', paved: true, cost: 18, sale: 5 }, popcorn: { name: 'Popcorn', price: 320, group: 'food', paved: true, cost: 20, sale: 6 },
  gift: { name: 'Toy shop', price: 800, group: 'gift', size: 2, paved: true, cost: 60, sale: 18 }, balloons: { name: 'Balloons', price: 260, group: 'gift', paved: true, cost: 18, sale: 7 }, photo: { name: 'Photo spot', price: 420, group: 'gift', paved: true, cost: 22, sale: 11 },
  play: { name: 'Playground', price: 900, group: 'ride', size: 2, paved: true, cost: 25, sale: 0, pull: 2 }, carousel: { name: 'Carousel', price: 2400, group: 'ride', size: 3, paved: true, cost: 110, sale: 11, pull: 4 }, wheel: { name: 'Ferris wheel', price: 3800, group: 'ride', size: 3, paved: true, cost: 170, sale: 16, pull: 6 },
  insects: { name: 'Insect house', price: 900, group: 'hall', size: 4, paved: true, cost: 25 }, reptiles: { name: 'Reptile house', price: 1200, group: 'hall', size: 4, paved: true, cost: 35 }, fishes: { name: 'Aquarium', price: 1600, group: 'hall', size: 4, paved: true, cost: 45 }, birds: { name: 'Bird house', price: 1400, group: 'hall', size: 4, paved: true, cost: 35 }, mammals: { name: 'Small mammal house', price: 1500, group: 'hall', size: 4, paved: true, cost: 40 },
  flowers: { name: 'Flowers', price: 30, group: 'pretty', free: true, near: 2 }, lamp: { name: 'Lamp', price: 50, group: 'pretty', near: 2 }, hedge: { name: 'Hedge', price: 15, group: 'pretty', free: true, near: 1 }, shade: { name: 'Shade tree', price: 45, group: 'pretty', free: true, near: 2 }, flags: { name: 'Flags', price: 35, group: 'pretty', free: true, near: 2 }, statue: { name: 'Lion statue', price: 350, group: 'pretty', free: true, near: 4 }, fountain: { name: 'Fountain', price: 600, group: 'pretty', size: 2, free: true, near: 5 },
};
const GROUPS = { hall: 'Houses', rest: 'Comfort', food: 'Food', gift: 'Gifts', ride: 'Rides', pretty: 'Pretty' };
/** What the player can ask for in a shop: name, times the normal price, part of the visitors who still buy. */
const FEES = [['Cheap', .6, 1], ['Normal', 1, 1], ['Dear', 1.6, .75]];
/** space: tiles for each animal. herd: fewest and most that feel at home. room: metres it needs to the fence. wide: half its width. swim: the pond it wants, in tiles.
 *  trees: smallest and largest part of the tiles with plants. den: wants a shelter. New kinds go at the end: saved zoos count on the order. */
const KINDS = [
  { name: 'Elephant', price: 1500, land: 'savanna', space: 30, herd: [2, 5], swim: [4, 3], appeal: 10, room: 3, wide: .8, prey: false, with: 'grazers', trees: [.03, .25], toys: ['ball', 'tyre'] },
  { name: 'Giraffe', price: 900, land: 'savanna', space: 24, herd: [2, 6], appeal: 8, room: 2.4, wide: .5, prey: true, with: 'grazers', trees: [.05, .3], toys: ['tyre'] },
  { name: 'Zebra', price: 300, land: 'savanna', space: 12, herd: [3, 10], appeal: 4, room: 1.8, wide: .35, prey: true, with: 'grazers', trees: [0, .15], toys: ['ball', 'scratch'] },
  { name: 'Lion', price: 900, land: 'savanna', space: 18, herd: [2, 5], appeal: 9, room: 2.1, wide: .3, hunter: true, trees: [.03, .2], toys: ['ball', 'scratch'], den: true },
  { name: 'Tiger', price: 1000, land: 'jungle', space: 24, herd: [1, 1], swim: [3, 2], appeal: 9, room: 1.8, wide: .3, hunter: true, trees: [.12, .5], toys: ['ball', 'scratch'], den: true },
  { name: 'Tapir', price: 350, land: 'jungle', space: 12, herd: [1, 3], swim: [3, 2], appeal: 4, room: 1.5, wide: .35, prey: true, with: 'forest', trees: [.1, .5], toys: ['ball', 'scratch'] },
  { name: 'Komodo dragon', price: 500, land: 'jungle', space: 14, herd: [1, 3], swim: [3, 2], appeal: 5, room: 1.9, wide: .35, hunter: true, trees: [.03, .3], toys: ['ice', 'scratch'], den: true },
  { name: 'Orangutan', price: 900, land: 'jungle', space: 14, herd: [2, 5], appeal: 8, room: 1.2, wide: .35, with: 'forest', trees: [.12, .5], toys: ['frame'], climbs: true },
  { name: 'Polar bear', price: 1200, land: 'snow', space: 28, herd: [1, 2], swim: [3, 3], appeal: 9, room: 1.9, wide: .45, hunter: true, trees: [0, .1], toys: ['ice', 'ball'], den: true },
  { name: 'Penguin', price: 250, land: 'snow', space: 5, herd: [5, 14], swim: [4, 2], appeal: 5, room: .9, wide: .2, prey: true, trees: [0, .06], toys: ['ice', 'ball'] },
  { name: 'Panda', price: 1600, land: 'forest', space: 18, herd: [1, 2], appeal: 10, room: 1.5, wide: .35, with: 'bamboo', trees: [.12, .5], toys: ['tyre', 'ball'], den: true },
  { name: 'Red panda', price: 400, land: 'forest', space: 9, herd: [1, 3], appeal: 5, room: 1.4, wide: .2, with: 'bamboo', trees: [.12, .5], toys: ['frame'], climbs: true },
  { name: 'White rhino', price: 1300, land: 'savanna', space: 26, herd: [1, 4], appeal: 9, room: 2.4, wide: .7, with: 'grazers', trees: [0, .15], toys: ['ball', 'scratch'], mud: true },
  { name: 'Cheetah', price: 800, land: 'savanna', space: 22, herd: [1, 3], appeal: 8, room: 1.9, wide: .25, hunter: true, trees: [0, .12], toys: ['ball'], den: true },
  { name: 'Gorilla', price: 1400, land: 'jungle', space: 18, herd: [2, 6], appeal: 10, room: 1.5, wide: .45, with: 'apes', trees: [.12, .5], toys: ['tyre', 'ball'] },
  { name: 'Jaguar', price: 950, land: 'jungle', space: 20, herd: [1, 2], swim: [3, 2], appeal: 8, room: 1.8, wide: .3, hunter: true, trees: [.12, .5], toys: ['scratch', 'ball'], den: true },
  { name: 'Brown bear', price: 850, land: 'forest', space: 22, herd: [1, 3], swim: [3, 3], appeal: 8, room: 1.8, wide: .45, hunter: true, trees: [.08, .4], toys: ['tyre', 'ball'], den: true },
  { name: 'Grey wolf', price: 600, land: 'forest', space: 12, herd: [3, 8], appeal: 6, room: 1.7, wide: .25, hunter: true, trees: [.1, .4], toys: ['ball'], den: true },
  { name: 'Snow leopard', price: 1100, land: 'snow', space: 18, herd: [1, 2], appeal: 9, room: 1.8, wide: .3, hunter: true, trees: [.04, .3], toys: ['scratch', 'ball'], den: true },
  { name: 'Reindeer', price: 350, land: 'snow', space: 12, herd: [3, 10], appeal: 4, room: 1.8, wide: .35, prey: true, trees: [.03, .25], toys: ['scratch', 'ball'] },
  { name: 'Hippopotamus', price: 1200, land: 'savanna', space: 24, herd: [2, 6], swim: [4, 3], appeal: 9, room: 2.3, wide: .7, trees: [0, .15], toys: ['ball'], mud: true },
  { name: 'Ostrich', price: 350, land: 'savanna', space: 12, herd: [2, 8], appeal: 4, room: 1.4, wide: .35, prey: true, with: 'grazers', trees: [0, .15], toys: ['ball'] },
  { name: 'Giant tortoise', price: 450, land: 'savanna', space: 8, herd: [2, 6], appeal: 5, room: 1.3, wide: .45, with: 'grazers', trees: [.03, .25], toys: ['ball'] },
  { name: 'Crocodile', price: 800, land: 'jungle', space: 16, herd: [2, 5], swim: [4, 3], appeal: 8, room: 2.4, wide: .5, hunter: true, trees: [.03, .3], toys: ['ice'] },
  { name: 'Flamingo', price: 180, land: 'jungle', space: 5, herd: [6, 16], appeal: 4, room: .8, wide: .2, prey: true, with: 'forest', trees: [.03, .3], toys: ['ball'] },
  { name: 'Bison', price: 700, land: 'forest', space: 20, herd: [2, 7], appeal: 6, room: 2.2, wide: .6, with: 'browsers', trees: [0, .2], toys: ['scratch', 'ball'] },
  { name: 'Moose', price: 650, land: 'forest', space: 20, herd: [1, 4], appeal: 6, room: 2.2, wide: .45, prey: true, with: 'browsers', trees: [.08, .4], toys: ['scratch', 'ball'] },
  { name: 'Arctic fox', price: 300, land: 'snow', space: 8, herd: [2, 5], appeal: 4, room: 1.1, wide: .2, hunter: true, trees: [.03, .25], toys: ['ball', 'ice'], den: true },
  // water: lives in a tank only. dives: walks on land and swims in a tank over a ramp
  { name: 'Dolphin', price: 1400, land: 'sea', water: true, space: 9, herd: [2, 6], appeal: 10, room: 1.2, wide: .3, with: 'reef', trees: [0, .25], toys: ['hoop'] },
  { name: 'Sea lion', price: 600, land: 'sea', dives: true, space: 8, herd: [2, 7], swim: [3, 3], appeal: 7, room: 1.5, wide: .3, trees: [0, .3], toys: ['ball'] },
  { name: 'Sea turtle', price: 500, land: 'sea', water: true, space: 5, herd: [1, 5], appeal: 6, room: .9, wide: .5, with: 'reef', trees: [.08, .4], toys: ['bubbles'] },
  { name: 'Orca', price: 3200, land: 'sea', water: true, space: 20, herd: [1, 4], appeal: 13, room: 2.4, wide: .8, trees: [0, .15], toys: ['hoop'] },
  { name: 'Reef shark', price: 900, land: 'sea', water: true, space: 6, herd: [1, 5], appeal: 8, room: 1, wide: .25, with: 'reef', trees: [.08, .4], toys: ['bubbles'] },
  { name: 'Manta ray', price: 1500, land: 'sea', water: true, space: 12, herd: [1, 4], appeal: 9, room: 1.7, wide: 1.4, with: 'reef', trees: [0, .3], toys: ['bubbles'] },
  { name: 'River dolphin', price: 1200, land: 'fresh', water: true, space: 9, herd: [2, 5], appeal: 9, room: 1.2, wide: .3, with: 'river', trees: [.05, .35], toys: ['hoop'] },
  { name: 'Giant otter', price: 550, land: 'fresh', dives: true, space: 6, herd: [2, 7], swim: [3, 3], appeal: 6, room: 1.1, wide: .2, trees: [.05, .4], toys: ['ball', 'scratch'], den: true },
  { name: 'Arapaima', price: 400, land: 'fresh', water: true, space: 5, herd: [1, 6], appeal: 5, room: 1.1, wide: .2, with: 'river', trees: [.08, .45], toys: ['bubbles'] },
  { name: 'Manatee', price: 1100, land: 'fresh', water: true, space: 10, herd: [1, 4], appeal: 8, room: 1.5, wide: .5, with: 'river', trees: [.08, .45], toys: ['bubbles'] },
  { name: 'River stingray', price: 350, land: 'fresh', water: true, space: 3, herd: [1, 6], appeal: 4, room: .8, wide: .4, with: 'river', trees: [.05, .4], toys: ['bubbles'] },
  { name: 'Camel', price: 550, land: 'desert', space: 18, herd: [2, 6], appeal: 6, room: 2.2, wide: .45, with: 'sands', trees: [0, .15], toys: ['ball', 'scratch'] },
  { name: 'Oryx', price: 450, land: 'desert', space: 14, herd: [3, 9], appeal: 5, room: 1.8, wide: .35, prey: true, with: 'sands', trees: [0, .15], toys: ['scratch', 'ball'] },
  { name: 'Kangaroo', price: 500, land: 'savanna', space: 14, herd: [3, 9], appeal: 7, room: 1.5, wide: .3, prey: true, trees: [.03, .25], toys: ['ball'] },
  { name: 'Cassowary', price: 600, land: 'jungle', space: 14, herd: [1, 2], appeal: 6, room: 1.3, wide: .3, trees: [.12, .5], toys: ['ball'] },
  { name: 'Capybara', price: 250, land: 'jungle', space: 7, herd: [3, 10], swim: [3, 3], appeal: 5, room: 1.1, wide: .25, prey: true, with: 'forest', trees: [.03, .3], toys: ['ball'] },
  { name: 'Giant anteater', price: 700, land: 'savanna', space: 16, herd: [1, 2], appeal: 7, room: 1.8, wide: .3, trees: [.05, .3], toys: ['scratch'], den: true },
  { name: 'Lynx', price: 650, land: 'forest', space: 14, herd: [1, 2], appeal: 7, room: 1.4, wide: .25, hunter: true, trees: [.1, .4], toys: ['scratch', 'ball'], den: true },
  { name: 'Walrus', price: 1200, land: 'sea', dives: true, space: 13, herd: [2, 6], swim: [3, 3], appeal: 9, room: 2.2, glass: 1.8, wide: .55, trees: [0, .2], toys: ['ball'] },
];
/** Small animals. They live behind glass in a building, one kind to a case: no names, young or illness, only food. */
const SMALL = {
  butterfly: { name: 'Butterfly', hall: 'insects', price: 90, appeal: 2.5 }, beetle: { name: 'Rhinoceros beetle', hall: 'insects', price: 80, appeal: 2 }, mantis: { name: 'Praying mantis', hall: 'insects', price: 80, appeal: 1.5 }, ants: { name: 'Leafcutter ant', hall: 'insects', price: 60, appeal: 1.5 }, tarantula: { name: 'Tarantula', hall: 'insects', price: 120, appeal: 2 }, scorpion: { name: 'Scorpion', hall: 'insects', price: 110, appeal: 2 },
  cobra: { name: 'King cobra', hall: 'reptiles', price: 260, appeal: 3 }, python: { name: 'Green tree python', hall: 'reptiles', price: 220, appeal: 2.5 }, chameleon: { name: 'Chameleon', hall: 'reptiles', price: 180, appeal: 2.5 }, iguana: { name: 'Iguana', hall: 'reptiles', price: 150, appeal: 2 }, gecko: { name: 'Leopard gecko', hall: 'reptiles', price: 90, appeal: 1.5 }, monitor: { name: 'Green tree monitor', hall: 'reptiles', price: 240, appeal: 2.5 },
  clownfish: { name: 'Clownfish', hall: 'fishes', price: 90, appeal: 2.5 }, tang: { name: 'Blue tang', hall: 'fishes', price: 100, appeal: 2 }, lionfish: { name: 'Lionfish', hall: 'fishes', price: 160, appeal: 2.5 }, seahorse: { name: 'Seahorse', hall: 'fishes', price: 140, appeal: 2.5 }, moray: { name: 'Moray eel', hall: 'fishes', price: 180, appeal: 2 }, jellyfish: { name: 'Jellyfish', hall: 'fishes', price: 130, appeal: 2.5 },
  macaw: { name: 'Scarlet macaw', hall: 'birds', price: 300, appeal: 3 }, toucan: { name: 'Toucan', hall: 'birds', price: 260, appeal: 3 }, hornbill: { name: 'Hornbill', hall: 'birds', price: 320, appeal: 2.5 }, paradise: { name: 'Bird of paradise', hall: 'birds', price: 420, appeal: 3.5 }, owl: { name: 'Eagle owl', hall: 'birds', price: 260, appeal: 2.5 }, peacock: { name: 'Peacock', hall: 'birds', price: 220, appeal: 3 },
  tarsier: { name: 'Tarsier', hall: 'mammals', price: 350, appeal: 3 }, loris: { name: 'Slow loris', hall: 'mammals', price: 320, appeal: 2.5 }, marmoset: { name: 'Marmoset', hall: 'mammals', price: 240, appeal: 2.5 }, glider: { name: 'Sugar glider', hall: 'mammals', price: 200, appeal: 2.5 }, hedgehog: { name: 'Hedgehog', hall: 'mammals', price: 120, appeal: 2 }, bat: { name: 'Fruit bat', hall: 'mammals', price: 180, appeal: 2 }, meerkat: { name: 'Meerkat', hall: 'mammals', price: 220, appeal: 3 }, fennec: { name: 'Fennec fox', hall: 'mammals', price: 300, appeal: 3.5 }, lemur: { name: 'Ring-tailed lemur', hall: 'mammals', price: 320, appeal: 3.5 }, koala: { name: 'Koala', hall: 'mammals', price: 480, appeal: 4.5 },
}, CASES = 6;
/** Any animal: big ones have a number, small ones a word. */
const being = k => KINDS[k] || SMALL[k];
for (const n of ['Penguin', 'Polar bear', 'Crocodile']) KINDS.find(k => k.name === n).dives = true;
/** Where kinds live that need no land of their own. PLACES: every heading in the list of animals. */
const SEAS = { sea: ['Sea'], fresh: ['Fresh water'] }, PLACES = { ...LANDS, ...SEAS }, TANK = 4, HEIGHTS = [['Ground level', 0], ['Half', .8], ['High glass', 1.6]], DEPTH = 3; // how high above the ground the water of a tank can stand, and how deep it is
const ADULT = 4, NAMES = { f: 'Nala Luna Zuri Tara Bella Maya Coco Kira Daisy Sari Putri Ayu Gita Wulan Melati Ruby Olive Hazel Juno Willow Intan Dewi Rosie Lola'.split(' '), m: 'Simba Raja Kiko Milo Oscar Leo Rocky Bruno Max Rio Jaka Dewa Bima Tono Bintang Pip Hugo Finn Otis Koda Budi Surya Teddy Ziggy'.split(' ') }; // days until grown up
const OLD = 60; // days: from here on an animal can die of old age, one in ten each day
const HUMAN = { room: .5, wide: .3, trees: [0, 1], toys: [] }, DIVER = { ...HUMAN, water: true }, DECK = .2; // the deck behind the gate of a tank lies this high above the water
/** Goals, three at a time, in this order: id, title, how many, reward, count, how to. Nothing is lost by leaving one undone. */
const all_ = z => z.pens.flatMap(p => p.animals), named = n => KINDS.findIndex(k => k.name === n), grown = (z, kind) => all_(z).filter(a => a.kind === kind && a.parents.length && a.age >= ADULT).length;
const GOALS = [
  ['crowd1', 'Twenty visitors at once', 20, 250, z => z.guests.length, 'More kinds and happy animals draw more people'],
  ['baby1', 'A first baby', 1, 300, z => z.born, 'Keep a male and a female together, happy and fed'],
  ['pretty', 'A pretty zoo', 6, 250, z => z.extras.filter(e => EXTRAS[e.type].group === 'pretty').length, 'Place six decorations: Extras, then Pretty'],
  ['happy4', 'Four kinds feel at home', 4, 400, z => [...z.shown.values()].filter(m => m >= 85).length, 'On show with a mood of 85 or more'],
  ['vet3', 'The vet cures three animals', 3, 300, z => z.cured, 'Hire a vet: tap your money'],
  ['shops', 'Sell $300 in one day', 300, 500, z => z.soldYesterday, 'Shops of different kinds sell more to the same visitor'],
  ['lions', 'Raise three lion cubs', 3, 900, z => grown(z, named('Lion')), 'They must be born here and grow up'],
  ['calm', 'Five days without a sick animal', 5, 600, z => z.calm, 'With five animals or more. Clean pens and full bellies'],
  ['rescue', 'Save a rescue animal', 1, 700, z => all_(z).filter(a => a.saved && !a.sick && a.health > .9).length, 'Take in a weak animal and bring it back to full health'],
  ['lands', 'Four kinds of land', 4, 600, z => new Set(z.pens.filter(p => p.animals.length).map(p => p.land)).size, 'Animals in four different kinds of pen'],
  ['rides', 'A day out', 3, 800, z => new Set(z.extras.filter(e => EXTRAS[e.type].group === 'ride').map(e => e.type)).size, 'Build a playground, a carousel and a Ferris wheel'],
  ['mixed', 'Good neighbours', 1, 600, z => z.pens.filter(p => Object.keys(p.moods || {}).length > 1 && Object.values(p.moods).every(m => m >= 80)).length, 'Two kinds happy in one pen, such as zebra and giraffe'],
  ['crowd2', 'Sixty visitors at once', 60, 1000, z => z.guests.length, 'Rides, babies and rare animals draw a crowd'],
  ['family', 'Three generations', 1, 1200, z => all_(z).filter(a => a.parents.some(q => z.find(q[0])?.parents.some(o => z.find(o[0])))).length, 'A grandchild with its parent and grandparent in the zoo'],
  ['rich', 'Earn $1,500 in one day', 1500, 1000, z => Math.max(0, z.yesterday), 'Tap your money to see what a day brings'],
  ['kinds20', 'Twenty kinds on show', 20, 3000, z => z.shown.size, 'The Animals list shows which are missing'],
  ['house', 'A full house', CASES, 800, z => Math.max(0, ...z.extras.map(e => z.lives(e).length)), 'Extras, then Houses. Fill all six cases of one'],
  ['houses', 'Small wonders', 5, 4000, z => new Set(z.extras.filter(e => z.lives(e).length).map(e => e.type)).size, 'Animals in five different animal houses'],
  ['star5', 'Five stars', 5, 2000, z => z.stars, 'Tap your money and read the reviews: they say what is missing'],
];
const FOODS = Object.keys(EXTRAS).filter(t => EXTRAS[t].group === 'food');
/** What a review can say: a short name for the player, what it costs in stars, and the words. $ is an animal or a shop. The first ones are good. */
const REVIEWS = {
  best: ['', 0, ['Everything was perfect!', 'The best zoo I know', 'We come back next week!']], got: ['', 0, ['I came for the $, and it was wonderful!', 'The $ made my day']],
  kept: ['', 0, ['I came back, and they really did it!', 'They read my review and kept their word!']], broken: ['Broken promises', 1, ['They promised me to change this. Nothing happened', 'Nice words, but they did not keep them']],
  fled: ['An animal broke out', 4, ['The $ broke out! We had to run', 'Dangerous! The $ was on the path']], none: ['No animals to see', 3, ['There were no animals to see']],
  sad: ['Unhappy animals', 2, ['The $ looks so unhappy', 'Poor $! This made me cry']], ill: ['Sick animals', .5, ['I saw a sick $. Where is the vet?']], meh: ['Animals miss something', 1, ['The $ could have a nicer home']],
  dirty: ['Rubbish on the paths', 1, ['This zoo is dirty', 'Rubbish everywhere. I do not like it']], dung: ['Dirty pens', 1, ['The pen of the $ smells']], murk: ['Dirty tank water', 1.5, ['The tank is green. Poor $!']],
  few: ['Too few kinds', 1, ['Nice, but there are only a few animals', 'We had seen everything very soon']], food: ['Nothing to eat', 1, ['I got hungry and found nothing to eat']], rest: ['Nowhere to sit', .5, ['My feet hurt. More benches, please']], dear: ['Dear shops', .5, ['The $ is too expensive']],
  wish: ['', 1, ['Good zoo, but I wanted to see the $', 'Many animals, but where is the $?']], tank: ['An aquarium', 1, ['Nice zoo, but it has no aquarium']], ride: ['A ride', 1, ['My children wanted a ride']], gift: ['Souvenirs', 1, ['I could not buy a souvenir']], baby: ['Baby animals', 1, ['I hoped to see a baby animal']],
}, WISHES = ['wish', 'tank', 'ride', 'gift', 'baby'], LAST = 50; // the stars of a zoo are the average of this many reviews
/** What the player can answer to a review, and what has to be done for it. $ as above, # a number of kinds. */
const REPLIES = {
  wish: ['Oh yes! We will bring the $ to our zoo', 'Show the $ where visitors can reach it'], tank: ['Good idea! We will build an aquarium', 'Show water animals or fish'], ride: ['Oh yes! We will get a ride', 'Build a ride beside a path'], gift: ['Oh yes! We will open a souvenir shop', 'Build a souvenir shop beside a path'], baby: ['We hope so too! Please come back soon', 'Have a young animal on show'],
  none: ['Sorry! The animals are on their way', 'Show an animal that visitors can reach'], few: ['More animals are coming, we promise', 'Show # kinds, small ones count half'], dirty: ['So sorry! We will clean up', 'A day without rubbish on the paths'], dung: ['So sorry! We will clean the pens', 'A day with clean pens'], murk: ['So sorry! We will clean the water', 'A day with clear tanks'],
  sad: ['You are right. We will take better care', 'A day without unhappy animals'], ill: ['Our vet will look after them', 'A day without sick animals'], meh: ['Thank you! We will improve their home', 'A day when the animals miss nothing'], food: ['Sorry! There will be food', 'A day when nobody goes hungry'], rest: ['Of course! We will put up benches', 'A day when nobody misses a bench'], dear: ['Sorry! We will look at our prices', 'A day without dear shops'],
}, PROMISES = 3, WORD = 5; // open promises at once, and days to keep one
const SIDES = [[1, 0], [-1, 0], [0, 1], [0, -1]], limit = (v, a, b) => v < a ? a : v > b ? b : v;
const boxOf = p => [WEST + p.x0 * TILE, NORTH + p.z0 * TILE, WEST + (p.x1 + 1) * TILE, NORTH + (p.z1 + 1) * TILE], middle = (x, z) => [WEST + (x + .5) * TILE, NORTH + (z + .5) * TILE];
const sizeOf = t => THINGS[t.type].size || 1, centre = t => { const s = sizeOf(t); return [WEST + (t.x + s / 2) * TILE, NORTH + (t.z + s / 2) * TILE]; };

/** Where one kind can stand, walk and swim in one pen: a grid of one metre, in metres on the map. */
class Home {
  constructor(zoo, p, k) {
    const [x0, z0, x1, z1] = this.box = boxOf(p), W = this.W = x1 - x0, H = this.H = z1 - z0, m = k.room, inTank = (x, z) => zoo.soil[z * COLS + x] === TANK; this.ramp = zoo.rampOf(p); this.level = zoo.levelOf(p); this.roam = [x0 + m, z0 + m, x1 - m, z1 - m]; this.swims = !!k.swim; const tank = [], bank = []; for (let z = p.z0 - 1; z <= p.z1 + 1; z++) for (let x = p.x0 - 1; x <= p.x1 + 1; x++) (x >= p.x0 && z >= p.z0 && x <= p.x1 && z <= p.z1 && inTank(x, z) ? tank : bank).push([x, z]); this.tank = new Set(tank.map(([x, z]) => (z - p.z0) * 99 + x - p.x0));
    const shut = k.water ? bank : tank, gap = k.water ? m : Math.max(.5, m * .8), away = (list, x, z) => { let d = 9; for (const [a, b] of list) d = Math.min(d, Math.hypot(Math.max(WEST + a * TILE - x, 0, x - WEST - a * TILE - TILE), Math.max(NORTH + b * TILE - z, 0, z - NORTH - b * TILE - TILE))); return d; };
    const wet = []; for (let z = p.z0; z <= p.z1; z++) for (let x = p.x0; x <= p.x1; x++) if (zoo.soil[z * COLS + x] === 1) wet.push([x, z]);
    const cols = this.cols = p.x1 - p.x0 + 2, rows = p.z1 - p.z0 + 2; this.corner = new Uint8Array(cols * rows); // 1 where four water tiles meet: deep water
    for (let z = 1; z < rows - 1; z++) for (let x = 1; x < cols - 1; x++) if ([0, 1].every(a => [0, 1].every(b => zoo.soil[(p.z0 + z - a) * COLS + p.x0 + x - b] === 1))) this.corner[z * cols + x] = 1;
    const shore = (x, z) => away(wet, x, z);
    const free = new Uint8Array(W * H), solid = this.solid = p.things.filter(t => THINGS[t.type].r && !THINGS[t.type].tank === !k.water).map(t => [...centre(t), THINGS[t.type].r + k.wide]), far = new Float32Array(W * H);
    for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) { const x = x0 + i + .5, z = z0 + j + .5, r = this.roam; far[j * W + i] = wet.length && !k.water ? shore(x, z) : 9; if (x >= r[0] && x <= r[2] && z >= r[1] && z <= r[3] && (this.swims || far[j * W + i] > .2) && (!tank.length && !k.water || away(shut, x, z) >= gap) && !(this.ramp && !k.water && away([this.ramp.tile], x, z) < .3) && !solid.some(([a, b, d]) => Math.hypot(a - x, b - z) < Math.max(d, .75))) free[j * W + i] = 1; }
    // keep the largest connected part only
    let best = []; const seen = new Uint8Array(W * H); for (let s = 0; s < W * H; s++) if (free[s] && !seen[s]) { const q = [s]; seen[s] = 1; for (let h = 0; h < q.length; h++) { const x = q[h] % W, z = q[h] / W | 0; for (const [a, b] of SIDES) { const i = (z + b) * W + x + a; if (x + a >= 0 && x + a < W && z + b >= 0 && z + b < H && free[i] && !seen[i]) { seen[i] = 1; q.push(i); } } } if (q.length > best.length) best = q; }
    this.free = new Uint8Array(W * H); for (const i of best) this.free[i] = 1; this.cells = best; this.dry = best.filter(i => far[i] > Math.min(.9, k.room * .4)); this.isDry = new Set(this.dry);
    // the largest pond that this kind can swim to
    let pond = []; const at = i => [x0 + (i % cols) * TILE, z0 + (i / cols | 0) * TILE], done = new Set(); if (this.swims) for (let s = 0; s < this.corner.length; s++) if (this.corner[s] && !done.has(s) && this.can(...at(s))) { const q = [s]; done.add(s); for (let h = 0; h < q.length; h++) for (const [a, b] of SIDES) { const i = q[h] + b * cols + a; if (this.corner[i] && !done.has(i) && this.can(...at(i))) { done.add(i); q.push(i); } } if (q.length > pond.length) pond = q; }
    this.deep = pond.map(at); this.canSwim = !!k.swim && pond.length >= (k.swim[0] - 1) * (k.swim[1] - 1);
    // a tank it can climb into: a grid of its own, reached over the ramp
    this.pool = k.dives && this.ramp && tank.length >= k.swim[0] * k.swim[1] ? new Home(zoo, p, { ...k, water: true, dives: false, room: Math.min(k.room, k.glass || 1.3), toys: [] }) : null; if (this.pool && !this.pool.cells.length) this.pool = null;
    if (this.pool) { this.canSwim = true; this.deep = this.pool.cells.map(i => this.pool.spotOf(i)); } else if (SEAS[k.land]) this.canSwim = false;
    this.toys = p.things.filter(t => k.toys.includes(t.type) && (k.water || t.type === 'ball' || this.beside(t, .4 + k.wide, 0)));
  }
  index(x, z) { const i = Math.floor(x - this.box[0]), j = Math.floor(z - this.box[1]); return i < 0 || j < 0 || i >= this.W || j >= this.H ? -1 : j * this.W + i; }
  can(x, z) { const i = this.index(x, z); return i >= 0 && !!this.free[i] || [[-.01, -.01], [-.01, .01], [.01, -.01]].some(([a, b]) => { const q = this.index(x + a, z + b); return q >= 0 && this.free[q]; }); }
  spotOf(i) { return [this.box[0] + i % this.W + .5, this.box[1] + (i / this.W | 0) + .5]; }
  /** 'tank', 'ramp' or 'land'. */
  zone(x, z) { const a = Math.floor((x - this.box[0]) / TILE), b = Math.floor((z - this.box[1]) / TILE), r = this.ramp; return a >= 0 && b >= 0 && this.tank.has(b * 99 + a) ? 'tank' : r && Math.floor((x - WEST) / TILE) === r.tile[0] && Math.floor((z - NORTH) / TILE) === r.tile[1] ? 'ramp' : 'land'; }
  /** Metres above the ground, for who climbs into a tank. */
  height(x, z) { if (!this.pool || !this.level) return 0; const q = this.zone(x, z), r = this.ramp; return q === 'tank' ? this.level : q === 'ramp' ? this.level * limit(((x - r.foot[0]) * r.dir[0] + (z - r.foot[1]) * r.dir[1]) / TILE, 0, 1) : 0; }
  /** 0 on land, 1 in the deep part of a pond, or a step away from the ramp in a tank. */
  depth(x, z) {
    if (this.pool && this.zone(x, z) === 'tank') { const r = this.ramp, t = limit(Math.hypot(x - r.top[0], z - r.top[1]) / 1.2, 0, 1); return t * t * (3 - 2 * t); }
    const u = (x - this.box[0]) / TILE, v = (z - this.box[1]) / TILE, i = Math.floor(u), j = Math.floor(v), c = this.cols, g = this.corner; if (i < 0 || j < 0 || i > c - 2 || (j + 1) * c + i + 1 >= g.length) return 0; const a = u - i, b = v - j, d = (g[j * c + i] * (1 - a) + g[j * c + i + 1] * a) * (1 - b) + (g[j * c + c + i] * (1 - a) + g[j * c + c + i + 1] * a) * b, t = limit((d - .1) / .65, 0, 1); return t * t * (3 - 2 * t); }
  spot(random = Math.random) { const l = this.dry.length ? this.dry : this.cells; return l.length ? this.spotOf(l[random() * l.length | 0]) : [(this.box[0] + this.box[2]) / 2, (this.box[1] + this.box[3]) / 2]; }
  /** The closest place to stand on dry ground. */
  near(x, z) { const i = this.index(x, z); if (this.isDry.has(i)) return [x, z]; let best = null, d = 1e9; for (const c of this.dry.length ? this.dry : this.cells) { const s = this.spotOf(c), e = Math.hypot(s[0] - x, s[1] - z); if (e < d) { d = e; best = s; } } return best || [x, z]; }
  clear(a, b) {
    const d = Math.hypot(b[0] - a[0], b[1] - a[1]), ux = (b[0] - a[0]) / (d || 1), uz = (b[1] - a[1]) / (d || 1); for (const [x, z, r] of this.solid) { const t = limit((x - a[0]) * ux + (z - a[1]) * uz, 0, d); if (t > .1 && Math.hypot(a[0] + ux * t - x, a[1] + uz * t - z) < r * .95) return false; }
    const n = Math.ceil(d / .3); for (let i = 1; i < n; i++) if (!this.can(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n)) return false; return true; }
  /** The way from a to b, over the ramp when one of them is in the tank. */
  way(a, b) {
    if (!this.pool) return this.route(a, b); const r = this.ramp, from = this.zone(...a), to = this.zone(...b); if (from === to && from !== 'ramp') return (to === 'tank' ? this.pool : this).route(a, b);
    return to === 'tank' ? [...(from === 'land' ? this.route(a, r.foot) : []), r.top, ...this.pool.route(r.top, b)] : [...(from === 'tank' ? this.pool.route(a, r.top) : []), r.foot, ...this.route(r.foot, b)];
  }
  /** The way from a to b around everything, as a few straight lines. */
  route(a, b) {
    if (this.clear(a, b)) return [b]; const W = this.W, snap = p => { const i = this.index(...p); if (this.free[i]) return i; let best = -1, d = 1e9; for (const c of this.cells) { const s = this.spotOf(c), e = Math.hypot(s[0] - p[0], s[1] - p[1]); if (e < d) { d = e; best = c; } } return best; };
    const s = snap(a), t = snap(b); if (s < 0) return [b]; const from = new Int32Array(this.free.length).fill(-1), q = [t]; from[t] = t;
    for (let h = 0; h < q.length && from[s] < 0; h++) { const x = q[h] % W, z = q[h] / W | 0; for (const [c, d] of [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [-1, 1], [1, -1], [-1, -1]]) { const i = (z + d) * W + x + c; if (x + c < 0 || x + c >= W || !this.free[i] || from[i] >= 0 || c && d && !(this.free[z * W + x + c] && this.free[(z + d) * W + x])) continue; from[i] = q[h]; q.push(i); } }
    if (from[s] < 0) return [b]; const all = [this.spotOf(s)]; for (let i = s; i !== t; i = from[i]) all.push(this.spotOf(from[i])); all.push(b);
    const out = []; let here = a; for (let i = 0; i < all.length;) { let j = all.length - 1; while (j > i && !this.clear(here, all[j])) j--; out.push(all[j]); here = all[j]; i = j + 1; } return out;
  }
  /** The way to a dry place `gap` metres from the solid part of a thing: a spot to walk to, then the last step. Or null. */
  beside(t, gap, turn = Math.random() * 8) { const [x, z] = centre(t), r = THINGS[t.type].r + gap, far = Math.max(r, 1.5); for (let i = 0; i < 16; i++) { const a = (turn + i) * Math.PI / 8, p = [x + Math.cos(a) * far, z + Math.sin(a) * far]; if (this.isDry.has(this.index(...p))) return [p, [x + Math.cos(a) * r, z + Math.sin(a) * r]]; } return null; }
}

class Zoo {
  constructor(random = Math.random, { size = 'medium', terrain = 'grass', water = 'none', flip = false } = {}) {
    const [, left, w, h] = SIZES[size], x0 = COLS / 2 - left, n = COLS * ROWS, ox = COLS / 2 - 22, oz = ROWS - 33; // the lakes and rivers were drawn on a map of 44 by 33
    Object.assign(this, { random, terrain, water, flip, area: { x0, z0: ROWS - h, x1: x0 + w - 1, z1: ROWS - 1 }, bought: 0, path: new Uint8Array(n), soil: new Uint8Array(n), wild: new Uint8Array(n), dried: [], litter: new Uint8Array(n), dirt: 0, extras: [], built: new Uint8Array(n), ways: {}, pretty: 0, housed: new Set(), sold: 0, soldYesterday: 0, pens: [], guests: [], staff: [], money: 4200, day: 1, clock: 0, fame: .5, hungry: false, stars: 0, today: 0, yesterday: 0, news: [], nextGuest: 2, feelIn: 1, ids: 1, born: 0, cured: 0, calm: 0, lost: [], reviews: [], promises: [], friends: 0, base: 0, goals: [], crowd: false, fresh: false });
    for (let z = 0; z < ROWS; z++) for (let x = 0; x < COLS; x++) if (water === 'lake' ? Math.hypot((x - ox - (flip ? 27 : 15)) / 3, (z - oz - 22) / 2.3) < 1 : water === 'river' && z < ROWS - 1 && Math.abs(x - ox + .5 - (flip ? 28 : 15) - Math.round(1.6 * Math.sin((z - oz) * .4))) < 1) this.wild[z * COLS + x] = 1;
    this.path[GATE[1] * COLS + GATE[0]] = 1; this.changed();
  }
  say(text) { if (this.news.at(-1) !== text) this.news.push(text); }
  pay(n) { this.money -= n; this.today -= n; }

  /* ----- building. Every method gives back '' when done, or the reason why not. ----- */
  inside(x, z) { const a = this.area; return x >= a.x0 && z >= a.z0 && x <= a.x1 && z <= a.z1; }
  penAt(x, z) { return this.pens.find(p => x >= p.x0 && x <= p.x1 && z >= p.z0 && z <= p.z1); }
  hasPath(x, z) { return x >= 0 && x < COLS && z >= 0 && z < ROWS && !!this.path[z * COLS + x]; }
  layPath(x, z) {
    if (!this.inside(x, z) || this.path[z * COLS + x]) return 'There is a path already'; if (this.penAt(x, z)) return 'A pen is in the way'; if (this.built[z * COLS + x]) return `${EXTRAS[this.extraAt(x, z).type].name} in the way`;
    const cost = this.wild[z * COLS + x] ? PRICE.bridge : PRICE.path; if (this.money < cost) return 'Not enough money'; this.money -= cost; this.path[z * COLS + x] = 1; this.changed(); return '';
  }
  liftPath(x, z) { if (!this.hasPath(x, z)) return 'No path here'; if (x === GATE[0] && z === GATE[1]) return 'The gate has to stay'; const i = z * COLS + x; this.path[i] = 0; this.dirt -= this.litter[i]; this.litter[i] = 0; this.money += this.wild[i] ? PRICE.bridge : PRICE.path; this.changed(); return ''; }
  /** Fill up a tile of the lake or river, or take the water out of a pen (money back). A bridge becomes a plain path. */
  drain(x, z) {
    const i = z * COLS + x, p = this.penAt(x, z); if (p && this.soil[i] === 1) return this.clear(x, z); if (!this.inside(x, z) || !this.wild[i]) return 'No water here';
    const cost = PRICE.fill - (this.path[i] ? PRICE.bridge - PRICE.path : 0); if (this.money < cost) return 'Not enough money'; this.money -= cost; this.wild[i] = 0; this.dried.push(i); this.changed(); return '';
  }
  /** Whatever is on this tile, one thing at a time. */
  remove(x, z) { return this.penAt(x, z) ? this.clear(x, z) : this.extraAt(x, z) ? this.dropExtra(x, z) : this.hasPath(x, z) ? this.liftPath(x, z) : this.drain(x, z); }
  /** The shortest free way from the gate's paths to a pen, over water only when there is no other: { tiles, cost } or null. */
  link(p) {
    const beside = (x, z) => x >= p.x0 && x <= p.x1 && (z === p.z0 - 1 || z === p.z1 + 1) || z >= p.z0 && z <= p.z1 && (x === p.x0 - 1 || x === p.x1 + 1);
    for (const wet of [false, true]) { const from = new Map(), q = []; this.toGate.forEach((d, i) => { if (d >= 0) { from.set(i, -1); q.push(i); } });
      for (const i of q) { const x = i % COLS, z = i / COLS | 0; if (beside(x, z)) { const tiles = []; for (let j = i; j >= 0; j = from.get(j)) if (!this.path[j]) tiles.push(j); return { tiles, cost: tiles.reduce((n, j) => n + (this.wild[j] ? PRICE.bridge : PRICE.path), 0) }; }
        for (const [a, b] of SIDES) { const u = x + a, v = z + b, j = v * COLS + u; if (this.inside(u, v) && !from.has(j) && !this.built[j] && !this.penAt(u, v) && (wet || !this.wild[j] || this.path[j])) { from.set(j, i); q.push(j); } } } }
    return null;
  }
  connect(p) { const l = this.link(p); if (!l) return 'No free way from the gate to this pen'; if (this.money < l.cost) return 'Not enough money'; this.money -= l.cost; for (const i of l.tiles) this.path[i] = 1; this.changed(); return ''; }
  /** 'tank' is no ground of its own: a pen on the cheapest ground here, all of it painted as tank. */
  get cheapest() { return Object.keys(LANDS).reduce((a, b) => this.tilePrice(b) < this.tilePrice(a) ? b : a); }
  tilePrice(land) { return land === 'tank' ? this.tilePrice(this.cheapest) + SOILS[TANK][1] : LANDS[land][1] * TERRAINS[this.terrain][1][land]; }
  penCost(x0, z0, x1, z1, land) { return Math.round((x1 - x0 + 1) * (z1 - z0 + 1) * this.tilePrice(land)); }
  isTank(p) { return this.tiles(p).every(t => this.soil[t[2]] === TANK); }
  /** Making a pen bigger; one that is all tank stays all tank. */
  growCost(p, x0, z0, x1, z1) { const n = (x1 - x0 + 1) * (z1 - z0 + 1) - (p.x1 - p.x0 + 1) * (p.z1 - p.z0 + 1); return this.penCost(x0, z0, x1, z1, p.land) - this.penCost(p.x0, p.z0, p.x1, p.z1, p.land) + (this.isTank(p) ? n * SOILS[TANK][1] : 0); }
  /** `grown` is the pen being made bigger, if any: its own tiles are free and already paid. */
  penProblem(x0, z0, x1, z1, land, grown) {
    if (!this.inside(x0, z0) || !this.inside(x1, z1)) return 'Outside the zoo'; if (x1 - x0 < 2 || z1 - z0 < 2) return 'Make it at least 3 by 3';
    for (let z = z0; z <= z1; z++) for (let x = x0; x <= x1; x++) if (this.hasPath(x, z) || this.wild[z * COLS + x] || this.built[z * COLS + x] || (this.penAt(x, z) || grown) !== grown) return 'Something is in the way';
    return this.money < (grown ? this.growCost(grown, x0, z0, x1, z1) : this.penCost(x0, z0, x1, z1, land)) ? 'Not enough money' : '';
  }
  static stretch(p, x, z) { return [Math.min(p.x0, x), Math.min(p.z0, z), Math.max(p.x1, x), Math.max(p.z1, z)]; }
  growPen(p, x, z) {
    const [x0, z0, x1, z1] = Zoo.stretch(p, x, z), no = this.penProblem(x0, z0, x1, z1, p.land, p); if (no) return no;
    const tank = this.isTank(p); this.money -= this.growCost(p, x0, z0, x1, z1); Object.assign(p, { x0, z0, x1, z1 }); if (tank) for (const t of this.tiles(p)) this.soil[t[2]] = TANK; this.changed(p); return '';
  }
  addPen(x0, z0, x1, z1, land) { const no = this.penProblem(x0, z0, x1, z1, land); if (no) return no; this.money -= this.penCost(x0, z0, x1, z1, land); this.pens.push({ id: this.ids++, x0, z0, x1, z1, land: land === 'tank' ? this.cheapest : land, things: [], animals: [], food: 1, dung: [], nextDung: 40, keeper: 0, filter: 1 }); if (land === 'tank') for (const t of this.tiles(this.pens.at(-1))) this.soil[t[2]] = TANK; this.changed(); return ''; }
  extraAt(x, z) { return this.extras.find(e => { const s = EXTRAS[e.type].size || 1; return x >= e.x && z >= e.z && x < e.x + s && z < e.z + s; }); }
  /** The path tiles beside an extra, each with the side it lies on. */
  doors(type, x, z) { const s = EXTRAS[type].size || 1, l = []; for (let i = 0; i < s; i++) SIDES.forEach(([a, b], side) => { const tx = a ? (a > 0 ? x + s : x - 1) : x + i, tz = b ? (b > 0 ? z + s : z - 1) : z + i; if (this.hasPath(tx, tz)) l.push([tz * COLS + tx, side]); }); return l; }
  /** Put something for visitors so that it covers the tile; shops try all four ways to do so. `loading`: a path may have been removed later. */
  addExtra(type, x, z, loading) {
    const e = EXTRAS[type], s = e.size || 1; let no = 'Something is in the way'; if (this.money < e.price) return 'Not enough money';
    for (const [a, b] of s > 1 && !loading ? Array.from({ length: s * s }, (_, i) => [-(i % s), -(i / s | 0)]) : [[0, 0]]) {
      let free = true; for (let i = 0; i < s * s; i++) { const u = x + a + i % s, v = z + b + (i / s | 0), t = v * COLS + u; if (!this.inside(u, v) || this.path[t] || this.wild[t] || this.built[t] || this.penAt(u, v)) free = false; }
      if (!free) continue; if (!loading && !e.free && !this.doors(type, x + a, z + b).length) { no = 'Place it right beside a path'; continue; }
      this.money -= e.price; this.extras.push({ type, x: x + a, z: z + b, side: 0, fee: 1, sold: 0, before: 0, ...(e.group === 'hall' && { cases: Array(CASES).fill(null), food: 1 }) }); this.changed(); return '';
    }
    return no;
  }
  /** The small animals in a building. */
  lives(e) { return e.cases ? e.cases.filter(Boolean) : []; }
  houseProblem(e, i, k) { return !Object.hasOwn(SMALL, k) || SMALL[k].hall !== e.type ? 'It cannot live here' : e.cases[i] !== null ? 'Something lives in this case' : e.cases.includes(k) ? 'It lives here already' : this.money < SMALL[k].price ? 'Not enough money' : ''; }
  house(e, i, k) { const no = this.houseProblem(e, i, k); if (no) return no; this.money -= SMALL[k].price; e.cases[i] = k; this.changed(); return ''; }
  unhouse(e, i) { this.money += SMALL[e.cases[i]].price / 2; e.cases[i] = null; this.changed(); return ''; }
  worthOf(e) { return EXTRAS[e.type].price + this.lives(e).reduce((n, k) => n + SMALL[k].price / 2, 0); }
  /** Everything built gives its full price back. A finger that wipes over an animal house leaves it alone: `sure` comes from its card. */
  dropExtra(x, z, sure) { const e = this.extraAt(x, z); if (!e) return 'Nothing to remove here'; if (!sure && this.lives(e).length) return 'Animals live there: tap the building to remove it'; this.extras.splice(this.extras.indexOf(e), 1); this.money += this.worthOf(e); this.changed(); return ''; }
  tiles(p) { const l = []; for (let z = p.z0; z <= p.z1; z++) for (let x = p.x0; x <= p.x1; x++) l.push([x, z, z * COLS + x]); return l; }
  /** What you get back: buildings in full, so that moving things costs nothing; animals at half price. */
  worth(p) { return this.penCost(p.x0, p.z0, p.x1, p.z1, p.land) + this.tiles(p).reduce((n, t) => n + (SOILS[this.soil[t[2]]]?.[1] || 0), 0) + p.things.reduce((n, t) => n + THINGS[t.type].price, 0) + p.animals.reduce((n, a) => n + this.price(a), 0); }
  removePen(p) { this.money += this.worth(p); for (const t of this.tiles(p)) this.soil[t[2]] = 0; this.pens.splice(this.pens.indexOf(p), 1); this.changed(); }
  /** How high the water of a pen's tank stands: as the player chose, or else at ground level where there is land to walk in from, and behind high glass where all is water. */
  levelOf(p) { return HEIGHTS[p.tall ?? (this.isTank(p) ? 2 : 0)][1]; }
  /** The one ramp into a pen's tank, or the beach when the water is at ground level: a tile of land between the tank and more land, as near to the middle as can be. foot and top: where it begins and ends, in metres. */
  rampOf(p) {
    const at = (x, z) => x < p.x0 || z < p.z0 || x > p.x1 || z > p.z1 ? -1 : this.soil[z * COLS + x], land = (x, z) => { const s = at(x, z); return s >= 0 && s !== 1 && s !== TANK && !this.thingAt(p, x, z); }, cx = (p.x0 + p.x1) / 2, cz = (p.z0 + p.z1) / 2; let best = null, low = 1e9;
    for (const [x, z] of this.tiles(p)) if (land(x, z)) for (const [a, b] of SIDES) if (at(x + a, z + b) === TANK && at(x + 2 * a, z + 2 * b) === TANK && land(x - a, z - b)) { const d = Math.hypot(x - cx, z - cz) + (this.hasPath(x + b, z + a) || this.hasPath(x - b, z - a) ? 5 : 0); if (d < low - 1e-9) { const m = middle(x, z); low = d; best = { tile: [x, z], dir: [a, b], foot: [m[0] - a, m[1] - b], top: [m[0] + a, m[1] + b] }; } }
    return best;
  }
  /** Tiles that count for a kind: the tank for who lives in it, dry land for others, both for who uses both. */
  tilesFor(p, k) { const all = this.tiles(p), n = all.filter(t => this.soil[t[2]] === TANK).length; return k.water ? n : k.dives ? all.length : all.length - n; }
  used(p, k) { return p.animals.reduce((n, a) => n + (!KINDS[a.kind].water === !k.water ? this.space(a) : 0), 0); }
  thingAt(p, x, z) { return p.things.find(t => x >= t.x && z >= t.z && x < t.x + sizeOf(t) && z < t.z + sizeOf(t)); }
  /** Why the tank cannot go from this tile, or spread to it, or ''. */
  keeps(p, i, soil) {
    if (this.soil[i] !== TANK && soil !== TANK || !p.animals.length) return ''; const was = p.homes, old = this.soil[i], room = new Map([...new Set(p.animals.map(a => a.kind))].map(k => [k, this.home(p, k).cells.length])); this.soil[i] = soil; p.homes = null; const k = [...room.keys()].find(k => this.home(p, k).cells.length < Math.min(8, room.get(k))); this.soil[i] = old; p.homes = was;
    return k === undefined ? '' : `The ${KINDS[k].name.toLowerCase()} needs this ${KINDS[k].water ? 'part of the tank' : 'land to stand on'}`;
  }
  /** Paint one tile of a pen: 1 water, 2 sand, 3 mud, 4 tank. */
  paint(x, z, soil) { const p = this.penAt(x, z), i = z * COLS + x; if (!p) return 'Only inside a pen'; if (this.soil[i] === soil) return 'same'; if (this.thingAt(p, x, z)) return 'Something stands there'; const no = this.keeps(p, i, soil); if (no) return no; const cost = SOILS[soil][1] - (SOILS[this.soil[i]]?.[1] || 0); if (this.money < cost) return 'Not enough money'; this.money -= cost; this.soil[i] = soil; this.changed(p); return ''; }
  place(type, x, z) {
    const T = THINGS[type], s = T.size || 1, p = this.penAt(x, z); if (!p) return 'Only inside a pen'; if (x + s - 1 > p.x1 || z + s - 1 > p.z1) return 'It does not fit here';
    for (let a = 0; a < s; a++) for (let b = 0; b < s; b++) if (this.thingAt(p, x + a, z + b) || this.soil[(z + b) * COLS + x + a] === 1) return 'Something is there already'; else if ((this.soil[(z + b) * COLS + x + a] === TANK) !== !!T.tank) return T.tank ? 'This belongs in a tank' : 'This does not go into a tank';
    if (this.money < T.price) return 'Not enough money'; this.money -= T.price; p.things.push({ type, x, z }); this.changed(p); return '';
  }
  /** Take one thing away, or else the painted ground under it. */
  clear(x, z) { const p = this.penAt(x, z), i = z * COLS + x; if (!p) return 'Only inside a pen'; const t = this.thingAt(p, x, z); if (t) { p.things.splice(p.things.indexOf(t), 1); this.money += THINGS[t.type].price; } else if (this.soil[i]) { const no = this.keeps(p, i, 0); if (no) return no; this.money += SOILS[this.soil[i]][1]; this.soil[i] = 0; } else return 'Nothing to remove'; this.changed(p); return ''; }
  home(p, kind) { const h = p.homes ||= new Map(); if (!h.has(kind)) h.set(kind, new Home(this, p, kind === -2 ? DIVER : kind < 0 ? HUMAN : KINDS[kind])); return h.get(kind); }
  /** An animal of its own: food and health from 0 to 1, age and the rest in days. parents: [[id, name] of mother, of father]. */
  add(kind, p, o = {}) {
    const same = p.animals.filter(a => a.kind === kind), taken = new Set(this.pens.flatMap(q => q.animals.map(a => a.name))), sex = o.sex || (same.filter(a => a.sex === 'f').length > same.length / 2 ? 'm' : 'f'), free = NAMES[sex].filter(n => !taken.has(n)), l = free.length ? free : NAMES[sex];
    const a = { kind, id: this.ids++, name: l[this.random() * l.length | 0], sex, age: ADULT + 1 + Math.floor(this.random() * 4), food: 1, health: 1, sick: false, parents: [], due: 0, rest: 1, eating: false, loose: null, ...o }; p.animals.push(a); return a;
  }
  penOf(a) { return this.pens.find(p => p.animals.includes(a)); }
  find(id) { for (const p of this.pens) for (const a of p.animals) if (a.id === id) return a; }
  /** Tiles an animal uses; a baby needs half. */
  space(a) { return KINDS[a.kind].space * (a.age < ADULT ? .5 : 1); }
  price(a) { return Math.round(KINDS[a.kind].price * (a.age < ADULT ? .25 : .5) * (a.sick ? .5 : 1)); }
  /** The mood of one animal: that of its kind here, less when it is hungry or sick itself. */
  moodOf(a) { return Math.round(limit((this.penOf(a)?.moods?.[a.kind] ?? 0) - (a.food < .3 ? 30 * (1 - a.food / .3) : 0) - (a.sick ? 25 : 0), 0, 100)); }
  /** One word on what is the matter, or ''. */
  trouble(a) { return a.loose ? 'has escaped' : a.sick ? 'is sick' : a.food < .3 ? 'is hungry' : a.due ? 'expects a baby' : ''; }
  get runaways() { return this.pens.flatMap(p => p.animals.filter(a => a.loose)); }
  /** Eating, getting sick or well, growing up, having young, breaking out. Chances are per day. */
  live(p, dt) {
    const day = dt / DAY, foul = p.dung.length > 5, chance = c => this.random() < c * day;
    for (const a of [...p.animals]) {
      const k = KINDS[a.kind], dirty = foul && !k.water || (k.water || k.dives) && this.murk(p) === 2, name = `${a.name} the ${k.name.toLowerCase()}`, young = a.age < ADULT; a.age += day; if (young && a.age >= ADULT) { this.say(`${name} is grown up`); this.crowd = true; }
      if (a.loose) { this.roamFree(p, a, dt); continue; }
      const meal = p.food > 0 && !this.hungry; a.eating = meal && (a.eating ? a.food < .98 : a.food < .6); a.food = limit(a.food + (a.eating ? dt / 14 : -day * .9), 0, 1);
      if (a.sick) { a.health -= day / 3; if (a.food > .5 && !dirty && chance(.3)) a.sick = false; } else { a.health += a.food > .05 ? day / 2 : -day / 2; if (chance((this.day > 4 ? .01 : 0) + (a.food < .15 ? .5 : 0) + (dirty ? .3 : 0))) { a.sick = true; this.say(`${name} is sick. ${this.staff.some(w => w.job === 'vet') ? 'The vet is on the way' : 'Hire a vet'}`); } }
      a.health = limit(a.health, 0, 1); if (!a.health) { this.fame *= .85; this.die(p, a, a.sick ? 'died of sickness' : 'died of hunger'); continue; }
      if (a.age >= OLD) { if (a.age - day < OLD) this.say(`${name} is getting old`); if (chance(.1)) { this.die(p, a, `died of old age, ${Math.floor(a.age)} days old`); continue; } }
      if (a.due) { if ((a.due -= day) <= 0) { a.due = 0; a.rest = 3; const dad = a.dad || [0, '?'], b = this.add(a.kind, p, { age: 0, sex: this.random() < .5 ? 'f' : 'm', parents: [[a.id, a.name], dad], rest: 0 }); this.say(`${a.name} the ${k.name.toLowerCase()} has a baby: ${b.name}!`); this.born++; this.crowd = true; } }
      else if (a.rest > 0) a.rest -= day;
      else if (a.sex === 'f' && !young && !a.sick && chance(.8)) { const dad = this.mate(p, a); if (dad) { a.due = 2; a.dad = [dad.id, dad.name]; } }
      if (k.hunter && p.door && p.open && (a.food < .05 || (p.moods?.[a.kind] ?? 100) < 35) && !this.runaways.length && chance(.35)) this.escape(p, a);
    }
  }
  /** `lost` is for the page, which lays flowers where the animal was. */
  die(p, a, how) { p.animals.splice(p.animals.indexOf(a), 1); this.lost.push(a.id); if (this.lost.length > 90) this.lost.shift(); this.say(`${a.name} the ${KINDS[a.kind].name.toLowerCase()} ${how}`); this.crowd = true; }
  /** A father for her young: grown up, well, no close family, and only where all are happy and one more fits. */
  mate(p, a) {
    const k = KINDS[a.kind], same = p.animals.filter(b => b.kind === a.kind), kin = b => b.parents.some(q => q[0] === a.id || a.parents.some(o => o[0] === q[0])) || a.parents.some(q => q[0] === b.id);
    if ((p.moods?.[a.kind] ?? 0) < 75 || same.length + same.filter(b => b.due).length >= Math.max(3, k.herd[1]) || this.count >= MOST.animals || this.tilesFor(p, k) < p.animals.reduce((n, b) => n + (!KINDS[b.kind].water === !k.water ? this.space(b) : 0) + (b.due ? k.space : 0), k.space) * .6) return null;
    return same.find(b => b.sex === 'm' && b.age >= ADULT && !b.sick && !b.loose && !kin(b)) || null;
  }
  /** How much more people want to see a kind when there is a baby or a big family. */
  draw(kind) { const l = this.pens.filter(p => p.open).flatMap(p => p.animals.filter(a => a.kind === kind)); return (l.some(a => a.age < ADULT) ? 1.4 : 1) * Math.min(1.5, 1 + .12 * Math.max(0, l.length - KINDS[kind].herd[0])); }
  get count() { return this.pens.reduce((n, p) => n + p.animals.length, 0); }
  escape(p, a) { a.eating = false; a.loose = { x: p.door[0] % COLS, z: p.door[0] / COLS | 0, wait: 2, time: 0 }; this.fame *= .93; for (const g of this.guests) { g.sad = true; g.notes.set('fled', a.kind); g.goal = g.field = g.sit = null; g.stay = 0; g.pop = -1; } this.say(`${a.name} the ${KINDS[a.kind].name.toLowerCase()} has escaped! Visitors run home`); }
  /** It wanders along the paths until a keeper catches it. Without one the city does, for money. */
  roamFree(p, a, dt) {
    const l = a.loose; l.time += dt; if (l.time > 60 || !this.hasPath(l.x, l.z)) { const fee = Math.min(150, Math.max(0, this.money)); this.pay(fee); this.caught(a, `The city caught ${a.name} for $${Math.round(fee)}. A zookeeper does it for free`); return; }
    if ((l.wait -= dt) > 0) return; l.wait = 4; const next = SIDES.map(([x, z]) => [l.x + x, l.z + z]).filter(q => this.hasPath(...q)), on = next.filter(q => q[0] !== l.px || q[1] !== l.pz), o = on.length ? on : next; if (o.length) { const [x, z] = o[this.random() * o.length | 0]; Object.assign(l, { px: l.x, pz: l.z, x, z }); }
  }
  caught(a, text) { a.loose = null; a.food = Math.max(a.food, .5); this.crowd = true; this.say(text); }
  /** Why n of these animals cannot move in, or ''. */
  buyProblem(kind, p, n = 1) {
    const k = KINDS[kind], used = this.used(p, k); if (k.water && this.home(p, kind).cells.length < 3) return this.tilesFor(p, k) ? `The tank is too small for ${/^[AO]/.test(k.name) ? 'an' : 'a'} ${k.name.toLowerCase()}` : 'It needs a tank first: Decorate, then Tank'; if (this.home(p, kind).cells.length < 3) return `No room to walk for a ${k.name.toLowerCase()}`;
    const other = p.animals.find(a => a.kind !== kind && !(k.with && k.with === KINDS[a.kind].with)); if (other) return `${k.name} and ${KINDS[other.kind].name.toLowerCase()} cannot live together`;
    if (this.count + n > MOST.animals) return `The zoo has room for ${MOST.animals} animals`;
    if (this.tilesFor(p, k) < (used + n * k.space) * .35) return `Too full: make the ${k.water ? 'tank' : 'pen'} bigger first`; // they would stand inside each other
    return this.money < n * k.price ? 'Not enough money' : '';
  }
  buy(kind, p, n = 1) {
    const no = this.buyProblem(kind, p, n); if (no) return no;
    this.money -= n * KINDS[kind].price; if (!p.animals.length) p.food = 1; while (n--) this.add(kind, p); this.changed(); return '';
  }
  /** Sell one animal, or the last one of a kind. */
  sell(p, kind, a = p.animals.findLast(a => a.kind === kind)) { const i = p.animals.indexOf(a); if (i < 0 || a.loose) return 'Catch it first'; p.animals.splice(i, 1); this.money += this.price(a); this.changed(); return ''; }
  /** Make the tank as big as its animals want, from the back of the pen; with land kept for who needs it. Then plants, coral and toys. */
  fillTank(p, kinds) {
    const wets = kinds.map(k => KINDS[k]).filter(k => k.water || SEAS[k.land]); if (!wets.length) return; const only = wets.every(k => k.water), tiles = this.tiles(p), H = p.z1 - p.z0 + 1, count = () => tiles.filter(t => this.soil[t[2]] === TANK).length, want = Math.max(...wets.map(k => k.water ? this.used(p, k) : k.swim[0] * k.swim[1])), rows = only ? H : Math.min(H - 2, Math.max(3, Math.floor(H / 2)));
    if (count() < want) for (const [x, z] of tiles) if (z < p.z0 + rows && (only || x > p.x0 || count() < want)) this.paint(x, z, TANK);
    const inner = tiles.filter(t => this.soil[t[2]] === TANK), cx = inner.reduce((n, t) => n + t[0] / inner.length, 0), cz = inner.reduce((n, t) => n + t[1] / inner.length, 0), home = () => wets.every(k => !k.water || this.home(p, KINDS.indexOf(k)).cells.length > 6), mess = t => (t[2] * 7919 % 97) / 97, order = [...inner].sort((a, b) => mess(a) - mess(b)), put = (type, list = order) => list.some(t => !this.place(type, t[0], t[1]) && (home() || (this.clear(t[0], t[1]), false)));
    for (const k of wets) if (k.water && !p.things.some(t => k.toys.includes(t.type))) put(k.toys[0], [...inner].sort((a, b) => Math.hypot(a[0] - cx, a[1] - cz) - Math.hypot(b[0] - cx, b[1] - cz)));
    const lo = Math.min(Math.max(...wets.map(k => k.water ? k.trees[0] : 0)) + .02, ...wets.map(k => k.water ? k.trees[1] : 1)); for (let i = 0; i < 99 && p.things.filter(t => THINGS[t.type].green).length < lo * inner.length; i++) if (!put(i % 3 ? 'weed' : 'coral') && !put('weed')) break;
  }
  /** Add whatever the animals in this pen miss, as far as the money goes. An empty pen is made ready for the cheapest kind of its land. */
  decorate(p) {
    const start = this.money, all = [...new Set(p.animals.map(a => a.kind))]; this.fillTank(p, all); const dry = all.filter(k => !KINDS[k].water); if (all.length && !dry.length) { this.changed(p); return start - this.money; }
    const first = KINDS.map((_, i) => i).filter(i => KINDS[i].land === p.land).sort((a, b) => KINDS[a].price - KINDS[b].price)[0], kinds = dry.length ? dry : [first], tiles = this.tiles(p), cx = (p.x0 + p.x1) / 2, cz = (p.z0 + p.z1) / 2, was = Math.min(...kinds.map(k => this.home(p, k).dry.length));
    const roomy = part => kinds.every(k => this.home(p, k).dry.length >= Math.max(2, was * part)), edge = ([x, z]) => Math.min(x - p.x0, p.x1 - x, z - p.z0, p.z1 - z), mess = ([, , i]) => (i * 7919 % 97) / 97;
    // a pond, at the back when it can be
    const pond = kinds.map(k => !SEAS[KINDS[k].land] && KINDS[k].swim).filter(Boolean).sort((a, b) => b[0] * b[1] - a[0] * a[1])[0], ok = () => kinds.some(k => SEAS[KINDS[k].land]) || pond ? kinds.every(k => !KINDS[k].swim || SEAS[KINDS[k].land] || this.home(p, k).canSwim) : tiles.some(t => this.soil[t[2]] === 1);
    if (!ok()) { const old = tiles.map(t => this.soil[t[2]]), shapes = pond ? [pond, [pond[1], pond[0]]] : [[1, 1]]; done: for (const margin of [1, 0]) for (const [w, h] of shapes) for (const z of tiles.filter(t => t[0] === p.x0).map(t => t[1])) for (const x of tiles.filter(t => t[1] === p.z0).map(t => t[0]).sort((a, b) => Math.abs(a + w / 2 - .5 - cx) - Math.abs(b + w / 2 - .5 - cx))) {
      if (x < p.x0 + margin || z < p.z0 + margin || x + w - 1 > p.x1 - margin || z + h - 1 > p.z1 - margin) continue; const spot = tiles.filter(t => t[0] >= x && t[0] < x + w && t[1] >= z && t[1] < z + h); if (spot.some(t => this.thingAt(p, t[0], t[1]) || this.soil[t[2]] === TANK)) continue; if (this.money < w * h * SOILS[1][1]) break done;
      for (const t of spot) this.soil[t[2]] = 1; p.homes = null; if (ok() && roomy(.3)) { this.money -= spot.reduce((n, t) => n + SOILS[1][1] - (SOILS[old[tiles.indexOf(t)]]?.[1] || 0), 0); break done; } tiles.forEach((t, i) => this.soil[t[2]] = old[i]); p.homes = null; } }
    const put = (type, order, part, good = () => true) => { for (const t of order) { if (this.place(type, t[0], t[1])) continue; if (roomy(part) && good()) return true; this.clear(t[0], t[1]); } return false; };
    if (kinds.some(k => KINDS[k].den) && !p.things.some(t => t.type === 'shelter')) put('shelter', [...tiles].sort((a, b) => edge(a) - edge(b) || a[1] - b[1]), .25);
    for (const k of kinds) if (!this.home(p, k).toys.length) for (const type of KINDS[k].toys) if (put(type, [...tiles].sort((a, b) => Math.abs(a[0] - cx) + Math.abs(a[1] - cz - 1) - Math.abs(b[0] - cx) - Math.abs(b[1] - cz - 1)), .25, () => this.home(p, k).toys.length)) break;
    if (kinds.some(k => KINDS[k].mud) && !tiles.some(t => this.soil[t[2]] === 3)) for (const t of [...tiles].sort((a, b) => edge(a) - edge(b)).filter(t => !this.soil[t[2]] && !this.thingAt(p, t[0], t[1])).slice(0, 2)) this.paint(t[0], t[1], 3);
    const want = Math.min(Math.max(...kinds.map(k => KINDS[k].trees[0])) + .03, ...kinds.map(k => KINDS[k].trees[1])), green = Object.keys(THINGS).filter(t => THINGS[t].land === p.land), order = [...tiles].sort((a, b) => edge(a) + mess(a) - edge(b) - mess(b)); let i = 0;
    while (this.plants(p) < want && i < tiles.length) { const type = green[i++ % 3]; if (!put(type, order, .25) && !put(green[2], order, .25)) break; }
    this.changed(p); return start - this.money;
  }
  plants(p) { return p.things.filter(t => THINGS[t.type].land).length / ((p.x1 - p.x0 + 1) * (p.z1 - p.z0 + 1)); }
  get landPrice() { return Math.min(8000, Math.round(PRICE.land * 1.5 ** this.bought / 100) * 100); }
  /** Four more rows or columns: 'west', 'north' or 'east'. */
  buyLand(side) { const a = { ...this.area }; if (side === 'west') a.x0 = Math.max(0, a.x0 - 4); else if (side === 'east') a.x1 = Math.min(COLS - 1, a.x1 + 4); else a.z0 = Math.max(0, a.z0 - 4); if (a.x0 === this.area.x0 && a.x1 === this.area.x1 && a.z0 === this.area.z0) return 'There is no more land on this side'; if (this.money < this.landPrice) return 'Not enough money'; this.money -= this.landPrice; this.bought++; this.area = a; this.changed(); return ''; }
  hire(job) { if (this.staff.length >= MOST.staff) return `${MOST.staff} workers is enough`; const [x, z] = middle(...GATE); this.staff.push({ id: this.ids++, job, x, z, way: [], wait: 0, task: null }); return ''; }
  fire(job) { const i = this.staff.findLastIndex(w => w.job === job); if (i < 0) return; const [w] = this.staff.splice(i, 1); for (const q of [...this.pens, ...this.extras]) if (q.keeper === w.id) q.keeper = 0; }

  /* ----- how the animals feel ----- */
  /** Every need of a kind in a pen: [weight, how well it is met from 0 to 1, what is wrong]. */
  needs(p, kind) {
    const k = KINDS[kind], same = p.animals.filter(a => a.kind === kind), n = same.filter(a => a.age >= ADULT).length || same.length, fed = same.reduce((s, a) => s + a.food, 0) / (n && same.length), sick = same.filter(a => a.sick).length, all = this.tiles(p), used = this.used(p, k), size = this.tilesFor(p, k), home = this.home(p, kind), soft = all.filter(t => this.soil[t[2]] > 1 && this.soil[t[2]] !== TANK).length / all.length, green = k.water ? p.things.filter(t => THINGS[t.type].green).length / (size || 1) : this.plants(p), wild = SEAS[k.land], [lo, hi] = k.trees;
    const gap = q => Math.max(q.x0 - p.x1, p.x0 - q.x1, q.z0 - p.z1, p.z0 - q.z1) - 1, scary = k.prey && this.pens.find(q => q !== p && gap(q) < 3 && q.animals.some(a => KINDS[a.kind].hunter)), stuck = home.dry.length < 2;
    const list = [[30, wild ? k.water || home.pool ? 1 : 0 : p.land === k.land ? limit(1 - (soft - .3) * 2, 0, 1) : 0, wild ? `wants a tank of ${k.swim?.[0]} by ${k.swim?.[1]} with land beside it for a ramp` : p.land === k.land ? 'misses its own ground' : `wants ${LANDS[k.land][0].toLowerCase()} ground`], [30, stuck ? 0 : limit((size / used - .35) / .65, 0, 1), stuck ? 'cannot move, too much is in the way' : k.water ? 'needs a bigger tank' : 'needs more space'],
      [20, n < k.herd[0] ? (n - 1) / k.herd[0] : n > k.herd[1] ? .3 : 1, n < k.herd[0] ? `is lonely, wants ${k.herd[0]} or more` : `too many, ${k.herd[1]} at most`], [16, green < lo ? green / lo : limit(1 - (green - hi) * 4, 0, 1), green < lo ? k.water ? 'wants more plants or coral in the tank' : 'wants more plants' : `wants more open ${k.water ? 'water' : 'ground'}`],
      [14, home.toys.length ? 1 : 0, `is bored, wants a ${k.toys.map(t => THINGS[t].name.toLowerCase()).join(' or ')}`], [80, limit(fed / .35, 0, 1), this.hungry ? 'is hungry: no money for food' : 'is hungry, send a zookeeper'], [k.water ? 0 : 14, limit(1 - (p.dung.length - 3) / 7, 0, 1), 'stands in dung, send a zookeeper'], [k.water || home.pool ? 50 : 0, [1, .75, 0][this.murk(p)], 'swims in dirty water, a zookeeper must repair the filter']];
    if (sick) list.push([40, 1 - sick / same.length, 'is sick, send a vet']);
    if (k.water || wild) ; else if (k.swim) list.push([20, home.canSwim ? 1 : 0, `wants a pond of ${k.swim[0]} by ${k.swim[1]} to swim`]); else list.push([8, all.some(t => this.soil[t[2]] === 1) ? 1 : 0, 'is thirsty, wants a little water']);
    if (k.den) list.push([8, p.things.some(t => t.type === 'shelter') ? 1 : 0, 'wants a shelter']); if (k.mud) list.push([8, all.some(t => this.soil[t[2]] === 3) ? 1 : 0, 'wants some mud']); if (k.prey) list.push([25, scary ? 0 : 1, scary ? `is afraid of the ${KINDS[scary.animals[0].kind].name.toLowerCase()} close by` : '']); return list;
  }
  mood(p, kind) { const l = this.needs(p, kind); return Math.round(100 * l.reduce((s, [w, v]) => s + w * v, 0) / l.reduce((s, [w]) => s + w, 0)); }
  /** What is wrong with a kind, worst first. */
  wishes(p, kind) { return this.needs(p, kind).filter(q => q[1] < .8).sort((a, b) => b[0] * (1 - b[1]) - a[0] * (1 - a[1])).map(q => q[2]); }
  /** Steps along the path from the given tiles to every other one; -1 where no path leads. */
  flood(starts) { const d = new Int16Array(COLS * ROWS).fill(-1), q = starts; for (const i of q) d[i] = 0; for (let h = 0; h < q.length; h++) { const x = q[h] % COLS, z = q[h] / COLS | 0; for (const [a, b] of SIDES) { const i = (z + b) * COLS + x + a; if (this.hasPath(x + a, z + b) && d[i] < 0) { d[i] = d[q[h]] + 1; q.push(i); } } } return d; }
  /** Call after anything was built; `p` is the pen whose inside changed. */
  changed(p) {
    if (p) { p.homes = null; p.dung = p.dung.filter(([x, z]) => this.home(p, -1).can(x, z)); } this.toGate = this.flood([GATE[1] * COLS + GATE[0]]);
    for (const p of this.pens) {
      const s = []; for (let x = p.x0; x <= p.x1; x++) for (const [z, i] of [[p.z0 - 1, p.z0], [p.z1 + 1, p.z1]]) if (this.hasPath(x, z)) s.push([z * COLS + x, x, i]); for (let z = p.z0; z <= p.z1; z++) for (const [x, i] of [[p.x0 - 1, p.x0], [p.x1 + 1, p.x1]]) if (this.hasPath(x, z)) s.push([z * COLS + x, i, z]);
      const reach = s.filter(q => this.toGate[q[0]] >= 0); p.pump = null; p.open = !!reach.length; p.steps = this.flood(s.map(q => q[0])); p.views = [...new Set(reach.map(q => q[0]))];
      const old = p.door && reach.find(q => q[0] === p.door[0] && q[1] === p.door[1] && q[2] === p.door[2]), bare = q => !this.thingAt(p, q[1], q[2]) && ![1, TANK].includes(this.soil[q[2] * COLS + q[1]]) && !(ramp && q[1] === ramp.tile[0] && q[2] === ramp.tile[1]), ramp = this.rampOf(p); p.door = old && bare(old) ? old : reach.find(bare) || reach[0] || null; p.pump = this.pumpSpot(p); p.toDoor = p.door && this.flood([p.door[0]]); // the keeper's gate: path tile, then the pen tile behind it
    }
    this.built.fill(0); const by = {};
    for (const e of this.extras) { const { size: s = 1, paved } = EXTRAS[e.type], d = this.doors(e.type, e.x, e.z); for (let i = 0; i < s * s; i++) this.built[(e.z + (i / s | 0)) * COLS + e.x + i % s] = paved ? 1 : 2; if (!d.some(q => q[1] === e.side) && d.length) e.side = d[0][1]; const hall = EXTRAS[e.type].group === 'hall'; if (hall) { e.toDoor = this.flood(d.filter(q => q[1] === e.side).map(q => q[0])); e.open = d.some(q => q[1] === e.side && this.toGate[q[0]] >= 0); } if (hall ? e.open && this.lives(e).length : EXTRAS[e.type].group !== 'pretty') (by[e.type] ||= []).push(...d.filter(q => q[1] === e.side).map(q => q[0])); }
    this.ways = Object.fromEntries(Object.entries(by).map(([k, l]) => [k, l.length ? this.flood([...new Set(l)]) : null]));
    const nice = this.extras.filter(e => EXTRAS[e.type].group === 'pretty').map(e => { const { size = 1, near } = EXTRAS[e.type], c = (size - 1) / 2; return [e.x + c, e.z + c, near + c + .5]; }); let all = 0, near = 0; for (let i = 0; i < this.path.length; i++) if (this.path[i]) { all++; if (nice.some(e => Math.abs(e[0] - i % COLS) < e[2] && Math.abs(e[1] - (i / COLS | 0)) < e[2])) near++; } this.pretty = near / all;
    this.feel(); for (const g of this.guests) { g.goal = g.field = null; if (!this.hasPath(g.tx, g.tz)) g.gone = true; if (g.sit && !this.extras.includes(g.sit)) { g.sit = null; g.stay = 0; } }
  }
  /** Moods, and the kinds on show with their best mood: only pens that visitors can reach count. */
  feel() {
    const shown = new Map(); let sum = 0, n = 0; for (const p of this.pens) { p.moods = Object.fromEntries([...new Set(p.animals.map(a => a.kind))].map(k => [k, this.mood(p, k)])); if (p.open) for (const [k, m] of Object.entries(p.moods)) { shown.set(k, Math.max(shown.get(k) || 0, m)); const c = p.animals.filter(a => a.kind === +k).length; sum += m * c; n += c; } }
    this.housed = new Set(this.extras.flatMap(e => e.open && e.food > 0 ? this.lives(e) : [])); this.shown = shown; this.happy = n ? Math.round(sum / n) : 0;
  }
  /** The average of the last reviews. A new zoo needs ten before they count in full; in one from before there were reviews, `base`, its old stars, stands in for those still missing. */
  get score() { const n = Math.max(this.base ? LAST : 10, this.reviews.length); return (this.reviews.reduce((s, r) => s + r.stars, 0) + this.base * (n - this.reviews.length)) / n; }
  rate() { return Math.abs(this.score - this.stars) > .6 ? Math.round(this.score) : this.stars; } // a little more than half a star, so that it does not jump up and down every day
  /** What a visitor hopes for: something this zoo is known for, any animal, or something else. */
  hope() { const r = this.random(), pick = l => { let n = this.random() * l.reduce((s, k) => s + being(k).appeal, 0); return l.find(k => (n -= being(k).appeal) <= 0) ?? l[0]; }, all = [...KINDS.keys(), ...Object.keys(SMALL)], here = [...[...this.shown.keys()].map(Number), ...this.housed]; return r < .3 ? null : r < .6 && here.length ? ['wish', pick(here)] : r < .8 ? ['wish', pick(all)] : [WISHES[1 + (this.random() * 4 | 0)]]; }
  /** Is there any of it in the zoo? */
  offers([what, k]) { const has = group => Object.keys(this.ways).some(t => EXTRAS[t].group === group && t !== 'bin'); return what === 'wish' ? this.shown.has(k) || this.shown.has(String(k)) || this.housed.has(k) : what === 'tank' ? [...this.shown.keys()].some(q => KINDS[q].water) || [...this.housed].some(q => SMALL[q].hall === 'fishes') : what === 'baby' ? this.pens.some(p => p.open && p.animals.some(a => a.age < ADULT)) : has(what); }
  /** A visitor on the way out says what happened to them, and nothing that did not. */
  review(g) {
    const l = [...g.notes].map(([what, about]) => [what, about, REVIEWS[what][1]]), add = (what, times = 1) => l.push([what, undefined, REVIEWS[what][1] * times]), mess = g.mess / Math.max(1, g.steps), n = [...g.saw].reduce((s, k) => s + (SMALL[k] ? .5 : 1), 0); // two small kinds count as one
    if (!g.notes.has('fled')) { if (!n) add('none'); else if (n < 10 && !g.sad) add('few', n < 3 ? 2 : n < 5 ? 1.5 : 1); if (mess > .25) add('dirty', mess > .6 ? 3 : mess > .4 ? 2 : 1); if (g.hunger >= 1.2) add('food'); if (g.tired >= 1.2) add('rest'); if (g.hope && n && !this.offers(g.hope)) l.push([...g.hope.slice(0, 1), g.hope[1], 1]); }
    l.sort((a, b) => b[2] - a[2]); const stars = limit(Math.round(5 - l.reduce((s, q) => s + q[2], 0)), 1, 5), [what, about] = stars < 5 && l[0] || (g.hope?.[0] === 'wish' && g.saw.has(g.hope[1]) ? ['got', g.hope[1]] : ['best']);
    const part = ([what, about]) => ({ what, about, says: this.random() * REVIEWS[what][2].length | 0 });
    this.reviews.push({ stars, day: this.day, parts: [[what, about], ...stars < 5 ? l.slice(1, 2) : []].map(part) }); if (this.reviews.length > LAST) this.reviews.shift();
  }
  /** The words of one review: the worst thing first, then one more. */
  tell(r) { return r.parts.slice(0, r.was ? 1 : 2).map(q => REVIEWS[q.what][2][q.says].replace('$', ((EXTRAS[q.about] || being(q.about))?.name || '').toLowerCase())).join('. ').replace(/([!?])\. /g, '$1 '); }
  /** An answer to a review is a promise about the worst thing in it. */
  fill(text, { parts: [q], goal }) { return text.replace('$', (being(q.about)?.name || '').toLowerCase()).replace('#', goal); }
  get variety() { return this.shown.size + this.housed.size / 2; }
  promiseProblem(r) { const [q] = r.parts; return r.due || r.was || !Object.hasOwn(REPLIES, q.what) ? 'There is nothing to promise' : this.promises.some(p => p.parts[0].what === q.what && p.parts[0].about === q.about) ? 'You promised this already' : this.promises.length >= PROMISES ? `Keep one of your ${PROMISES} promises first` : ''; }
  promise(r) { const no = this.promiseProblem(r); if (no) return no; r.due = this.day + WORD; r.goal = r.parts[0].what === 'few' ? Math.min(10, Math.ceil(this.variety) + 3) : 0; this.promises.push(r); return ''; }
  /** Things to build count when they are there; the rest when, of all reviews of a whole day after the promise, hardly one complains. Looked at in the morning. */
  isKept({ parts: [{ what, about }], due, goal }) {
    if (WISHES.includes(what)) return this.offers([what, about]); if (what === 'none' || what === 'few') return this.variety >= Math.max(goal, .5);
    const l = this.reviews.filter(r => r.day === this.day - 1 && !r.was); return this.day - 1 > due - WORD && l.length > 2 && l.filter(r => r.parts.some(q => q.what === what)).length <= l.length / 10;
  }
  /** They come back and write again: with friends when the word was kept, and one star less when not. */
  answer(r, kept) {
    this.promises.splice(this.promises.indexOf(r), 1); this.reviews = this.reviews.filter(q => q !== r); const what = kept ? 'kept' : 'broken'; if (kept) this.friends += 6;
    this.reviews.push({ stars: kept ? 5 - (r.parts.length > 1) : Math.max(1, r.stars - 1), day: this.day, was: r.stars, parts: [{ what, about: undefined, says: this.random() * REVIEWS[what][2].length | 0 }, r.parts[0]] }); if (this.reviews.length > LAST) this.reviews.shift();
    this.say(kept ? 'You kept your promise! A visitor came back with friends and gave more stars' : 'You broke a promise. A visitor took a star away');
  }
  /** What the last reviews ask for or complain about most: name, how often. */
  asked(wishes) { const n = new Map(); for (const r of this.reviews.filter(r => r.parts[0].what !== 'kept').flatMap(r => r.parts)) if (REVIEWS[r.what][1] && WISHES.includes(r.what) === wishes) { const name = r.what === 'wish' ? being(r.about).name : REVIEWS[r.what][0]; n.set(name, (n.get(name) || 0) + 1); } return [...n].sort((a, b) => b[1] - a[1]); }

  /* ----- time ----- */
  get food() { return Math.round(this.pens.reduce((s, p) => s + p.animals.reduce((n, a) => n + (3 + KINDS[a.kind].price * .018) * (a.age < ADULT ? .5 : 1), 0), 0)); }
  get wages() { return this.staff.reduce((n, w) => n + JOBS[w.job][1], 0); }
  get upkeep() { return this.extras.reduce((n, e) => n + (EXTRAS[e.type].cost || 0) + this.lives(e).length * 3, 0); }
  /** How clean the paths look, from 0 to 1. */
  get clean() { return 1 - Math.min(1, this.dirt / 30); }
  step(dt) {
    this.clock += dt; if (this.clock >= DAY) { this.clock -= DAY; this.newDay(); }
    for (const p of this.pens) if (p.animals.length) { p.food = Math.max(0, p.food - dt / (DAY * 2.4)); if (p.pump) { const was = this.murk(p); p.filter = Math.max(0, p.filter - dt / (DAY * 5)); if (this.murk(p) > was) { this.fresh = true; if (was) this.say('A tank filter broke: the water gets dirty. A zookeeper can repair it'); } } this.live(p, dt); if ((p.nextDung -= dt) <= 0) { p.nextDung = (50 + this.random() * 30) / p.animals.length ** .5; if (p.dung.length < 12 && p.animals.some(a => !KINDS[a.kind].water) && this.home(p, -1).cells.length) { const s = this.home(p, -1).spot(this.random); p.dung.push(s); } } }
    for (const e of this.extras) if (this.lives(e).length) { const was = e.food; e.food = Math.max(0, e.food - dt / (DAY * 4)); if (was >= .25 && e.food < .25) this.say(`The animals in the ${EXTRAS[e.type].name.toLowerCase()} are hungry. Send a zookeeper`); }
    if (this.crowd) { this.crowd = false; this.fresh = true; this.changed(); } // fresh: the page has to look who lives here
    if ((this.feelIn -= dt) <= 0) { this.feelIn = 1; this.feel(); if (this.pens.some(p => p.animals.some(a => a.sick))) this.calm = 0; this.aim(); }
    const pull = [...this.shown].reduce((s, [k, m]) => s + KINDS[k].appeal * m / 100 * this.draw(+k), 0) + [...this.housed].reduce((s, k) => s + SMALL[k].appeal * .7, 0) + [...new Set(this.extras.map(e => e.type))].reduce((n, t) => n + (this.ways[t] ? EXTRAS[t].pull || 0 : 0), 0), want = this.shown.size || this.housed.size ? Math.min(MOST.guests, (5 + pull * .72) * (.25 + 1.1 * this.fame)) + this.friends : 0;
    this.nextGuest -= dt; if (this.nextGuest <= 0) { this.nextGuest = 34 / Math.max(2, want); if (this.guests.length < 100 && !this.runaways.length && this.guests.filter(g => !g.busy).length < want) this.arrive(); // who eats or rests does not keep others out
    }
    for (const g of this.guests) this.walk(g, dt); if (this.guests.some(g => g.gone)) this.guests = this.guests.filter(g => !g.gone);
    for (const w of this.staff) this.work(w, dt);
  }
  newDay() {
    this.day++; if (this.count >= 5) this.calm++; for (const e of this.extras) { e.before = e.sold; e.sold = 0; } const bill = this.food + this.wages + this.upkeep; this.soldYesterday = this.sold; this.sold = 0; this.hungry = this.money < bill; this.pay(Math.min(bill, Math.max(0, this.money))); if (this.hungry) this.say('No money for food, wages and shops. The city helps out, but the animals are hungry.');
    if (this.money < 400) this.pay(-PRICE.grant); this.yesterday = Math.round(this.today); this.today = 0; this.feel();
    this.friends = 0; for (const r of [...this.promises]) if (this.isKept(r)) this.answer(r, true); else if (this.day > r.due) this.answer(r, false);
    const s = this.rate(); if (s > this.stars) this.say(s === 5 ? 'Five stars! Your zoo is the best in the land.' : `Your zoo now has ${s} star${s > 1 ? 's' : ''}!`); else if (s < this.stars) this.say('The zoo lost a star.'); this.stars = s;
  }
  arrive() { const [x, z] = GATE; this.pay(-PRICE.ticket); this.guests.push({ id: this.ids++, x, z, fx: x, fz: z, tx: x, tz: z, part: 1, seen: new Set(), joy: 0, looks: 0, stay: 0, age: 0, goal: null, field: null, side: this.random() * .6 - .3, pace: .8 + this.random() * .5, hunger: this.random() * .6, tired: this.random() * .4, gift: this.random() < .5 ? 'wanted' : '', taste: FOODS[this.random() * FOODS.length | 0], fun: this.random() * 3 | 0, had: new Set(), hope: this.hope(), saw: new Set(), notes: new Map(), steps: 0, mess: 0 }); }
  /** What a visitor wants besides animals, when it is not too far away: the type of a shop, ride or bench, or nothing. */
  craving(g, here) {
    if (g.sad) return ''; const near = (group, most, like = () => 0) => { let best = '', d = 1e9; for (const [t, way] of Object.entries(this.ways)) { const n = way[here]; if (EXTRAS[t].group !== group || t === 'bin' || n < 0 || n > most || group !== 'food' && g.had.has(t)) continue; if (n + like(t) < d) { d = n + like(t); best = t; } } return best; };
    return g.hunger >= .8 && near('food', 14, t => t === g.taste ? -8 : 0) || g.tired >= .8 && near('rest', 8) || g.gift === 'wanted' && g.looks > 1 && g.joy / g.looks > .4 && !g.goal && near('gift', 30) || !g.goal && near('hall', 40) || g.fun > 0 && g.looks > 0 && near('ride', 14) || '';
  }
  /** At a shop, a ride or a bench. A full one is passed by, and so is one that asks too much. */
  serve(g, want, here) {
    const { sale, size = 1, group } = EXTRAS[want], room = want === 'bench' ? 2 : group === 'hall' ? 9 : 6, e = this.extras.find(e => e.type === want && this.doors(want, e.x, e.z).some(q => q[0] === here && q[1] === e.side) && (group !== 'ride' && group !== 'rest' && group !== 'hall' || this.guests.filter(o => o.sit === e).length < room));
    if (!e) { if (group === 'rest') g.tired = .5; else if (group === 'food') g.hunger = .5; else g.had.add(want); return; }
    const seat = () => { const l = this.guests.filter(o => o.sit === e).map(o => o.seat); let i = 0; while (l.includes(i)) i++; g.seat = i; g.sit = e; };
    if (want === 'bench') { seat(); g.pop = 1; g.tired = 0; g.stay = 5 + this.random() * 5; return; }
    if (group === 'hall') { // a walk along the cases
      const l = this.lives(e), fed = Math.min(1, e.food * 4), sum = l.reduce((s, k) => s + SMALL[k].appeal, 0) * fed; g.had.add(want); if (!l.length) return; seat(); g.tour = g.stay = 4 + 4 * l.length; for (const k of l) g.saw.add(k); g.pop = fed < .5 ? -1 : 1; g.joy += fed < .5 ? -.3 : .3; if (fed < .5 && !g.notes.has('sad')) g.notes.set('sad', l[0]);
      this.pay(-sum * .9); e.sold += sum * .9; return;
    }
    const [, times, buys] = FEES[e.fee], fee = Math.round(sale * times); if (group !== 'food') g.had.add(want); g.face = [e.x + (size - 1) / 2, e.z + (size - 1) / 2];
    if (sale && this.random() >= buys) { g.notes.set('dear', want); g.pop = -1; g.joy -= .2; g.stay = 1; if (group === 'food') g.hunger = .4; return; }
    this.pay(-fee); this.sold += fee; e.sold += fee; g.pop = 1; g.stay = 2 + this.random() * 2; if (sale && !e.fee) g.joy += .15;
    if (group === 'food') { g.hunger = 0; g.trash = this.random() < .3; if (want === g.taste) g.joy += .15; } else if (group === 'gift') { if (want !== 'photo') g.balloon = true; if (this.random() < .5) g.gift = 'bought'; } else { seat(); g.fun--; g.joy += .2; g.stay = 9; }
  }
  /** One goal is done: pay it out. Looked at once a second. */
  aim() { for (const [id, title, n, reward, count] of this.wanted) if (count(this) >= n) { this.goals.push(id); this.pay(-reward); this.say(`Goal reached: ${title}. You get $${reward.toLocaleString('en-US')}`); this.won = true; } }
  get wanted() { return GOALS.filter(g => !this.goals.includes(g[0])).slice(0, 3); }
  /** Someone brings a weak animal of a kind that lives here and still has room. */
  rescue() {
    if (all_(this).some(a => a.saved)) return 'One rescue animal at a time'; if (!this.staff.some(w => w.job === 'vet')) return 'Hire a vet first'; const l = this.pens.flatMap(p => [...new Set(p.animals.map(a => a.kind))].filter(k => ['', 'Not enough money'].includes(this.buyProblem(k, p))).map(k => [p, k])); if (!l.length) return 'No pen has room for one more';
    const [p, k] = l[this.random() * l.length | 0], a = this.add(k, p, { food: .1, health: .5, sick: true, saved: true }); this.changed(); this.say(`${a.name} the ${KINDS[k].name.toLowerCase()} needs your care`); return '';
  }
  /** One step down a field made by flood(), or null. */
  down(field, x, z) { let best = field[z * COLS + x], next = null; for (const [a, b] of SIDES) { const i = (z + b) * COLS + x + a; if (this.hasPath(x + a, z + b) && field[i] >= 0 && field[i] < best) { best = field[i]; next = [x + a, z + b]; } } return next; }
  /** A visitor goes to a place beside the closest pen not seen yet, looks, pays for a happy animal, and leaves early after a sad one. Who has seen everything soon strolls on for a while. `field` leads to where the visitor is going. */
  walk(g, dt) { // g.pop: 1 or -1 when something just made the visitor happy or sad; the page shows a face and sets it back
    g.age += dt; g.hunger += dt / 90; if (g.stay > 0) { g.stay -= dt; return; } g.sit = null; g.tired += dt / 80;
    if (g.part < 1) { g.part = Math.min(1, g.part + dt * g.pace * .75); g.x = g.fx + (g.tx - g.fx) * g.part; g.z = g.fz + (g.tz - g.fz) * g.part; return; }
    const here = g.tz * COLS + g.tx, pen = g.goal && this.pens.includes(g.goal) && g.goal.animals.length ? g.goal : null; if (this.random() < (g.trash ? .06 : .0025) && this.litter[here] < 3 && !(this.ways.bin?.[here] >= 0 && this.ways.bin[here] < 5)) { this.litter[here]++; this.dirt++; g.trash = false; }
    if (pen && g.field[here] === 0) {
      g.seen.add(pen.id); { const m = Object.values(pen.moods), low = Math.min(...m); g.pop = low < 45 ? -1 : low >= 85 ? 1 : 0; } g.goal = g.field = null; g.stay = 3 + this.random() * 3; g.face = [(pen.x0 + pen.x1) / 2, (pen.z0 + pen.z1) / 2];
      const first = pen.animals[0].kind, ill = pen.animals.find(a => a.sick), note = (what, k) => { if (!g.notes.has(what)) g.notes.set(what, k); }; if (ill) note('ill', ill.kind); if (this.murk(pen) === 2) note('murk', first); if (pen.dung.length > 7) note('dung', first);
      for (const [k, m] of Object.entries(pen.moods)) { g.saw.add(+k); if (m < 45) note('sad', +k); else if (m < 65) note('meh', +k); g.looks++; g.joy += (m - 55) / 45; if (m >= 40) this.pay(-KINDS[k].appeal * m / 100 * .9); if (m < 45) { g.sad = true; if (this.random() < .1) this.say(`Visitors are upset: the ${KINDS[k].name.toLowerCase()} ${this.wishes(pen, k)[0]}.`); } }
      return;
    }
    if (!pen || g.sad) g.goal = g.sad ? null : this.pens.filter(p => p.animals.length && !g.seen.has(p.id) && p.views.length && p.steps[here] >= 0).sort((a, b) => a.steps[here] - b.steps[here])[0];
    const any = l => this.flood([l[this.random() * l.length | 0]]);
    if (g.goal && !pen) { g.field = any(g.goal.views); if (g.field[here] === 0) return; } // here already: look first
    else if (!g.goal && (g.sad || g.age > 40)) g.field = null;
    else if (!g.goal && !(g.field?.[here] > 0)) { if (g.field) g.stay = 1 + this.random() * 2; const near = []; this.toGate.forEach((d, i) => { if (d >= 0 && i !== here) near.push(i); }); g.field = near.length ? any(near) : null; if (g.stay > 0) return; }
    const want = this.craving(g, here); g.busy = !!want; if (want && this.ways[want][here] === 0) { this.serve(g, want, here); return; }
    const field = want ? this.ways[want] : g.field || this.toGate; if (!want && !g.field && field[here] <= 0) {
      const comfort = 1 - (g.hunger >= 1 ? .5 : 0) - (g.tired >= 1 ? .5 : 0); if (g.hunger >= 1.2 && !Object.keys(this.ways).some(t => EXTRAS[t].group === 'food') && this.random() < .04) this.say('Visitors go home hungry. A food shop would help.');
      this.fame += (limit((.45 + .55 * g.joy / Math.max(2, g.looks)) * (.6 + .4 * this.clean) * (.92 + .08 * comfort) + .06 * Math.min(1, this.pretty * 1.5), 0, 1) - this.fame) * .035; this.review(g); g.gone = true; return;
    }
    const next = this.down(field, g.tx, g.tz); if (!next) { if (g.goal) g.seen.add(g.goal.id); else if (!g.field) g.gone = true; g.goal = g.field = null; return; }
    g.fx = g.tx; g.fz = g.tz; [g.tx, g.tz] = next; g.steps++; if (this.litter[here]) g.mess++; g.part = 0; g.face = null;
  }

  cure(a) { if (!a.sick || a.loose) return; a.sick = false; this.cured++; a.health = Math.max(a.health, .5); this.say(`The vet cured ${a.name} the ${KINDS[a.kind].name.toLowerCase()}`); }
  /** Where the filter of a tank stands, in metres: in a corner or at an edge of the tank, near the keeper's gate. */
  pumpSpot(p) {
    const ramp = this.rampOf(p), wet = (x, z) => x >= p.x0 && z >= p.z0 && x <= p.x1 && z <= p.z1 && this.soil[z * COLS + x] === TANK, [dx, dz] = p.door ? p.door.slice(1) : [p.x0, p.z0]; let best = null, low = 1e9;
    for (const [x, z] of this.tiles(p)) if (wet(x, z) && !(x === dx && z === dz) && !(ramp && x === ramp.tile[0] + ramp.dir[0] && z === ramp.tile[1] + ramp.dir[1])) { const l = SIDES.filter(([a, b]) => !wet(x + a, z + b)), a = l.reduce((n, q) => n + q[0], 0), b = l.reduce((n, q) => n + q[1], 0), d = Math.hypot(x - dx, z - dz) + (a && b ? 0 : a || b ? 6 : 50); if (d < low) { low = d; const m = middle(x, z); best = [m[0] + a * .62, m[1] + b * .62]; } }
    return best;
  }
  /** 0 clear water, 1 cloudy, 2 dirty: the filter stands still. */
  murk(p) { return !p.pump || p.filter > .3 ? 0 : p.filter > .1 ? 1 : 2; }
  /** Does the keeper's gate lead straight into a tank? */
  wetDoor(p) { return !!p.door && this.soil[p.door[2] * COLS + p.door[1]] === TANK; }
  /** Metres from the glass at the gate, inward, and sideways from the middle of the gate. */
  atGate(p, x, z) { const [i, a, b] = p.door, [gx, gz] = middle(i % COLS, i / COLS | 0), [cx, cz] = middle(a, b), u = (cx - gx) / TILE, v = (cz - gz) / TILE; return [(x - gx) * u + (z - gz) * v - TILE / 2, Math.abs((z - gz) * u - (x - gx) * v)]; }
  /** How high a worker stands, and whether they swim: up the steps, over the glass, onto the deck, into the water. */
  footing(w) {
    const p = w.task?.pen; if (!p || !this.wetDoor(p)) return { y: 0, swim: false }; const [u, side] = this.atGate(p, w.x, w.z), level = this.levelOf(p), deck = level + DECK;
    if (side < .7 && u < 1) return { y: deck * limit((u + .5) / .5, 0, 1), swim: false }; const x = Math.floor((w.x - WEST) / TILE), z = Math.floor((w.z - NORTH) / TILE);
    return this.penAt(x, z) === p && this.soil[z * COLS + x] === TANK ? { y: level - 1.2 * limit((Math.hypot(u, side) - 1) / 1.5, .15, 1), swim: true } : { y: 0, swim: false };
  }
  /* ----- workers find their own work. They walk along `way`, in metres. ----- */
  work(w, dt) {
    if (w.wait > 0) { w.wait -= dt; return; }
    if (w.way.length) { const [x, z] = w.way[0], d = Math.hypot(x - w.x, z - w.z), climbs = w.task?.pen && this.wetDoor(w.task.pen) && Math.abs(this.atGate(w.task.pen, w.x, w.z)[0]) < .6, s = (climbs ? .6 : 2.4) * dt; if (d <= s) { [w.x, w.z] = w.way.shift(); } else { w.x += (x - w.x) / d * s; w.z += (z - w.z) / d * s; } return; }
    const t = w.task, tx = Math.floor((w.x - WEST) / TILE), tz = Math.floor((w.z - NORTH) / TILE), along = field => { let q = [tx, tz]; while ((q = this.down(field, ...q))) w.way.push(middle(...q)); };
    if (t?.pen) {
      const p = t.pen, inner = this.penAt(tx, tz) === p; if (!this.pens.includes(p) || !p.door || t.step !== 'go' && !inner && t.step !== 'out') { w.task = null; return; }
      const gate = middle(p.door[0] % COLS, p.door[0] / COLS | 0), dives = this.wetDoor(p), home = this.home(p, dives ? -2 : -1), inside = middle(p.door[1], p.door[2]).map((v, i) => dives ? gate[i] + (v - gate[i]) * .75 : v), to = q => { w.way = home.route([w.x, w.z], q); };
      if (t.step === 'go') { if (tz * COLS + tx !== p.door[0]) { w.task = null; return; } w.way = [inside]; t.step = 'in'; }
      else if (t.step === 'in' && w.job === 'vet') { if (p.animals.some(a => a.sick && !a.loose)) { to(home.near((home.box[0] + home.box[2]) / 2, (home.box[1] + home.box[3]) / 2)); t.step = 'cure'; } else { to(inside); w.way.push(gate); t.step = 'out'; } }
      else if (t.step === 'cure') { const a = p.animals.find(a => a.sick && !a.loose); if (a) this.cure(a); w.wait = 3; t.step = 'in'; }
      else if (t.step === 'in') { if (p.food < .9) { to(home.near((home.box[0] + home.box[2]) / 2, (home.box[1] + home.box[3]) / 2)); t.step = 'feed'; } else if (p.dung.length) { t.dung = p.dung.reduce((a, b) => Math.hypot(a[0] - w.x, a[1] - w.z) < Math.hypot(b[0] - w.x, b[1] - w.z) ? a : b); to(t.dung); t.step = 'sweep'; } else if (p.pump && p.filter < .55) { to(home.near(...p.pump)); t.step = 'repair'; } else { to(inside); w.way.push(gate); t.step = 'out'; } }
      else if (t.step === 'sweep') { const i = p.dung.indexOf(t.dung); if (i >= 0) p.dung.splice(i, 1); w.wait = 1; t.step = 'in'; }
      else if (t.step === 'repair') { if (this.murk(p)) this.fresh = true; p.filter = 1; w.wait = 3; t.step = 'in'; }
      else if (t.step === 'feed') { p.food = 1; w.wait = 2.5; t.step = 'in'; } else w.task = null;
      return;
    }
    if (t?.hall) { // in by the open front, feed, and out again
      const e = t.hall, s = EXTRAS[e.type].size / 2, mid = [WEST + (e.x + s) * TILE, NORTH + (e.z + s) * TILE]; if (!this.extras.includes(e)) w.task = null; else if (t.step === 'go') { if (e.toDoor[tz * COLS + tx] !== 0) { w.task = null; return; } t.back = middle(tx, tz); w.way = [mid]; t.step = 'feed'; } else if (t.step === 'feed') { e.food = 1; w.wait = 2.5; t.step = 'out'; } else { w.way = [t.back]; w.task = null; } return;
    }
    if (!this.hasPath(tx, tz)) { let best = GATE, d = 1e9; for (let i = 0; i < this.path.length; i++) if (this.path[i]) { const q = [i % COLS, i / COLS | 0], e = Math.hypot(q[0] - tx, q[1] - tz); if (e < d) { d = e; best = q; } } w.way = [middle(...best)]; return; } // the path or pen was taken away
    const here = tz * COLS + tx;
    if (w.job === 'cleaner') { if (this.litter[here]) { this.dirt -= this.litter[here]; this.litter[here] = 0; w.wait = 1.5; return; } if (this.dirt) { const far = this.flood([here]); let best = -1; for (let i = 0; i < far.length; i++) if (this.litter[i] && far[i] > 0 && (best < 0 || far[i] < far[best])) best = i; if (best >= 0) { along(this.flood([best])); return; } } }
    else if (w.job === 'vet') { const busy = new Set(this.staff.filter(o => o.job === w.job).map(o => o.task?.pen)), p = this.pens.filter(p => p.door && p.toDoor[here] >= 0 && !busy.has(p) && p.animals.some(a => a.sick && !a.loose)).sort((a, b) => a.toDoor[here] - b.toDoor[here])[0]; if (p) { w.task = { pen: p, step: 'go' }; along(p.toDoor); return; } }
    else {
      for (const a of this.runaways) { const field = this.flood([a.loose.z * COLS + a.loose.x]), d = field[here]; if (d < 0) continue; if (d < 2) { this.caught(a, `A zookeeper brought ${a.name} home`); w.wait = 2; } else { along(field); w.way.length = Math.min(3, w.way.length); } return; }
      const has = o => [...this.pens, ...this.extras].some(q => q.keeper === o.id), nobodys = !has(w) || !this.staff.some(o => o.job === 'keeper' && !has(o)), busy = new Set(this.staff.filter(o => o.job === w.job).map(o => o.task?.pen)), urgent = p => Math.max(1.5 * (1 - p.food), p.dung.length / 8, p.pump ? .65 * (1 - p.filter) : 0);
      for (const mine of [q => q.keeper === w.id, q => nobodys && !q.keeper]) { // their own places first; what is nobody's goes to the free ones, or to all when every keeper has places of their own
      const p = this.pens.filter(p => p.animals.length && p.door && p.toDoor[here] >= 0 && !busy.has(p) && mine(p) && urgent(p) > .45).sort((a, b) => urgent(b) - b.toDoor[here] * .006 - urgent(a) + a.toDoor[here] * .006)[0];
      const e = this.extras.filter(e => this.lives(e).length && mine(e) && e.food < .5 && e.toDoor[here] >= 0 && !this.staff.some(o => o.task?.hall === e)).sort((a, b) => a.toDoor[here] - b.toDoor[here])[0]; if (e && !(p && urgent(p) > 1.4 * (1 - e.food))) { w.task = { hall: e, step: 'go' }; along(e.toDoor); return; }
      if (p) { w.task = { pen: p, step: 'go' }; along(p.toDoor); return; }
      }
    }
    const next = SIDES.map(([a, b]) => [tx + a, tz + b]).filter(q => this.hasPath(...q)); if (next.length) w.way = [middle(...next[this.random() * next.length | 0])]; w.wait = 1 + this.random() * 2; // nothing to do: a slow walk
  }

  /* ----- saving. What comes back from storage is not trusted. ----- */
  save() {
    const { money, day, clock, fame, hungry, stars, yesterday, today, area: a, bought, terrain, water, flip } = this, row = r => [r.stars, r.day, r.parts.map(q => [q.what, q.about ?? null, q.says]), r.was || 0]; return { v: 2, money, day, clock, fame, hungry, stars, yesterday, today, area: [a.x0, a.z0, a.x1], bought, terrain, water, flip, dried: this.dried, born: this.born, cured: this.cured, calm: this.calm, reviews: this.reviews.map(row), promises: this.promises.map(r => [...row(r), r.due, r.goal, this.reviews.indexOf(r)]), base: this.base, goals: this.goals, sold: this.sold, soldYesterday: this.soldYesterday, extras: this.extras.map(e => [e.type, e.x, e.z, e.fee, e.sold, e.before, ...(e.cases ? [e.cases, e.food, this.staff.findIndex(w => w.id === e.keeper)] : [])]), path: this.path.join(''), soil: this.soil.join(''), staff: this.staff.map(w => w.job),
      pens: this.pens.map(p => [p.x0, p.z0, p.x1, p.z1, p.land, p.animals.map(a => [a.kind, a.id, a.name, a.sex, a.age, a.food, a.health, a.sick, a.parents, a.due, a.rest, a.dad, a.saved]), p.things.map(t => [t.type, t.x, t.z]), p.food, p.dung.length, this.staff.findIndex(w => w.id === p.keeper), p.tall ?? null, p.filter]) };
  }
  static load(d, random) {
    if (!d || typeof d.path !== 'string' || !Array.isArray(d.pens)) return null; const num = (v, a, b, o) => Number.isFinite(v) ? limit(v, a, b) : o, int = v => Number.isInteger(v) ? v : -1, list = (v, n) => Array.isArray(v) ? v.slice(0, n) : [], old = d.v === 1, own = (o, k) => typeof k === 'string' && Object.hasOwn(o, k);
    const [w, h] = [[28, 21], [44, 33], [88, 66]].find(s => s[0] * s[1] === d.path.length) || [1e9]; if (old !== (w === 28) || !old && d.v !== 2 || w > COLS) return null; const dx = (COLS - w) / 2, dz = ROWS - h; // the map grew twice; old zoos lie in its middle, at the gate
    const z = new Zoo(random, old ? {} : { terrain: own(TERRAINS, d.terrain) ? d.terrain : 'grass', water: own(WATERS, d.water) ? d.water : 'none', flip: d.flip === true });
    if (!old) { const [a, b, c] = list(d.area, 3).map(int); if (c !== undefined) z.area = { x0: limit(a + dx, 0, GATE[0] - 1), z0: limit(b + dz, 0, ROWS - 3), x1: limit(c + dx, GATE[0] + 1, COLS - 1), z1: ROWS - 1 }; z.bought = Math.floor(num(d.bought, 0, 99, 0)); }
    if (!old) for (const q of list(d.dried, COLS * ROWS).map(int)) { const i = (q / w | 0) * COLS + dz * COLS + q % w + dx; if (z.wild[i]) { z.wild[i] = 0; z.dried.push(i); } }
    for (let i = 0; i < d.path.length; i++) if (d.path[i] === '1') { const x = i % w + dx, y = (i / w | 0) + dz; if (z.inside(x, y)) z.path[y * COLS + x] = 1; }
    const was = new Map(), word = v => typeof v === 'string' && v ? v.slice(0, 16) : '?', kin = q => Array.isArray(q) ? [int(q[0]), word(q[1])] : [0, '?']; // was: the number an animal had when saved, and its number now
    z.money = 1e9; for (const job of list(d.staff, MOST.staff)) if (own(JOBS, job)) z.hire(job);
    for (const q of d.pens.slice(0, MOST.pens)) {
      if (!Array.isArray(q) || !own(LANDS, q[4]) || z.addPen(int(q[0]) + dx, int(q[1]) + dz, int(q[2]) + dx, int(q[3]) + dz, q[4])) continue; const p = z.pens.at(-1), animals = list(q[old ? 6 : 5], MOST.animals).map(a => Array.isArray(a) ? a : [a]).filter(([k]) => int(k) >= 0 && k < KINDS.length);
      if (!old) { if (typeof d.soil === 'string' && d.soil.length === w * h) for (const [x, y, i] of z.tiles(p)) z.soil[i] = limit(+d.soil[(y - dz) * w + x - dx] || 0, 0, TANK) | 0; for (const t of list(q[6], 400)) if (Array.isArray(t) && own(THINGS, t[0])) z.place(t[0], int(t[1]) + dx, int(t[2]) + dz); }
      // no buying rules here: an animal you own never gets lost
      if ([0, 1, 2].includes(q[10])) p.tall = q[10];
      z.changed(p); for (const [k, id, name, sex, age, food, health, sick, parents, due, rest, dad, saved] of animals) if (z.count < MOST.animals) { const o = id === undefined ? {} : { name: word(name), sex: sex === 'm' ? 'm' : 'f', age: num(age, 0, 1e6, ADULT + 1), food: num(food, 0, 1, 1), health: num(health, .05, 1, 1), sick: sick === true, parents: list(parents, 2).map(kin), due: num(due, 0, 2, 0), rest: num(rest, -1, 3, 1), dad: dad ? kin(dad) : undefined, saved: saved === true || undefined }, a = z.add(k, p, o); if (int(id) > 0) was.set(id, a.id); } z.changed(p); if (old) z.decorate(p); p.food = old ? 1 : num(q[7], 0, 1, 1); if (!old) { for (let i = num(q[8], 0, 12, 0); i >= 1; i--) p.dung.push(z.home(p, -1).spot(z.random)); p.keeper = z.staff[int(q[9])]?.id || 0; p.filter = num(q[11], 0, 1, 1); }
    }
    for (const p of z.pens) for (const a of p.animals) for (const q of [...a.parents, ...(a.dad ? [a.dad] : [])]) q[0] = was.get(q[0]) || 0;
    for (const q of list(d.extras, MOST.extras)) if (Array.isArray(q) && own(EXTRAS, q[0])) if (!z.addExtra(q[0], int(q[1]) + dx, int(q[2]) + dz, true)) Object.assign(z.extras.at(-1), { fee: [0, 1, 2].includes(q[3]) ? q[3] : 1, sold: num(q[4], 0, 1e6, 0), before: num(q[5], 0, 1e6, 0) }, z.extras.at(-1).cases && { cases: Array.from({ length: CASES }, (_, i) => { const l = list(q[6], CASES), k = l[i]; return own(SMALL, k) && SMALL[k].hall === q[0] && l.indexOf(k) === i ? k : null; }), food: num(q[7], 0, 1, 1), keeper: z.staff[int(q[8])]?.id || 0 });
    if (old && z.pens.length) { for (let i = 0; i < z.pens.length / 4; i++) z.hire('keeper'); z.hire('cleaner'); }
    const read = r => { if (!Array.isArray(r) || ![1, 2, 3, 4, 5].includes(r[0])) return null;
      const parts = list(r[2], 2).filter(q => Array.isArray(q) && own(REVIEWS, q[0]) && (!REVIEWS[q[0]][2][0].includes('$') || (q[0] === 'dear' ? own(EXTRAS, q[1]) : KINDS[int(q[1])] || own(SMALL, q[1])))).map(([what, about, says]) => ({ what, about: about ?? undefined, says: REVIEWS[what][2][int(says)] ? says : 0 }));
      const was = parts.length > 1 && ['kept', 'broken'].includes(parts[0].what) && [1, 2, 3, 4, 5].includes(r[3]); return parts.length ? { stars: r[0], day: Math.floor(num(r[1], 1, 1e6, 1)), parts, ...(was && { was: r[3] }) } : null; };
    const said = list(d.reviews, LAST).map(read), day = Math.floor(num(d.day, 1, 1e6, 1)); z.reviews = said.filter(Boolean);
    for (const q of list(d.promises, PROMISES)) { const r = q && said[int(q[6])] || read(q); if (r && !z.promiseProblem(r)) { Object.assign(r, { due: Math.floor(num(q[4], day, day + WORD, day)), goal: Math.floor(num(q[5], 0, 10, 0)) }); z.promises.push(r); } }
    z.base = num(d.base, 0, 5, Math.floor(num(d.stars, 0, 5, 0))); // a zoo from before there were reviews keeps its stars until visitors have spoken
    Object.assign(z, { goals: [...new Set(list(d.goals, 99))].filter(id => GOALS.some(g => g[0] === id)), cured: Math.floor(num(d.cured, 0, 1e6, 0)), calm: Math.floor(num(d.calm, 0, 1e6, 0)), born: Math.floor(num(d.born, 0, 1e6, 0)), sold: num(d.sold, 0, 1e6, 0), soldYesterday: num(d.soldYesterday, 0, 1e6, 0), money: num(d.money, 0, 1e8, 4200), day, clock: num(d.clock, 0, DAY, 0), fame: num(d.fame, 0, 1, .5), hungry: d.hungry === true, stars: Math.floor(num(d.stars, 0, 5, 0)), yesterday: num(d.yesterday, -1e8, 1e8, 0), today: num(d.today, -1e8, 1e8, 0) }); z.changed(); return z;
  }
}
if (typeof module !== 'undefined') module.exports = { Zoo, MOST, KINDS, SMALL, CASES, REPLIES, WORD, LANDS, REVIEWS, PRICE, COLS, ROWS, GATE, DAY, THINGS, TERRAINS, SIZES, JOBS, EXTRAS, ADULT, GOALS, FEES, FOODS, OLD, PLACES, TANK, HEIGHTS, DEPTH };
