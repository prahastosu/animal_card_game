"""What each species does in nature: the places it lives in, its page in the sticker book, and what it does when tapped. art.py checks every name."""


def names(text):
    return [n.strip() for n in text.replace("\n", " ").split(",") if n.strip()]


LIVES = {place: names(text) for place, text in {
    "reef": """Ocellaris clownfish, Maroon clownfish, Tomato clownfish, Pink skunk clownfish, Daisy parrotfish, Blue parrotfish, Midnight parrotfish, Red snapper, Red lionfish, Blue tang, Yellow tang,
        Powder blue tang, Sailfin tang, Naso tang, Purple tang, Convict tang, Achilles tang, Bluespine unicornfish, Moorish idol, Copperband butterflyfish, Raccoon butterflyfish, Threadfin butterflyfish,
        Longnose butterflyfish, Pennant coralfish, Emperor angelfish, Royal angelfish, Flame angelfish, Bicolor angelfish, Queen angelfish, French angelfish, Coral beauty, Rock beauty, Clown triggerfish,
        Picasso triggerfish, Queen triggerfish, Orange-lined triggerfish, Redtoothed triggerfish, Mandarinfish, Royal gramma, Sergeant major, Blue-green chromis, Yellowtail damselfish,
        Blue devil, Humbug damselfish, Domino damselfish, Cleaner wrasse, Moon wrasse, Sixline wrasse, Bird wrasse, Humphead wrasse, Harlequin tuskfish, Yellow boxfish, Longhorn cowfish, Coral hind, Humpback grouper,
        Oriental sweetlips, Harlequin sweetlips, Sea goldie, Foxface rabbitfish, Firefish, Yellow coral goby, Flame hawkfish, Longnose hawkfish, Bluestripe snapper, Pajama cardinalfish, Sabre squirrelfish,
        Trumpetfish, Porcupinefish, Blacktip reef shark, Whitetip reef shark, Tiger shark, Nurse shark, Zebra shark, Epaulette shark, Hammerhead shark, Whale shark, Giant manta ray, Spotted eagle ray,
        Bluespotted ribbontail ray, Leopard whipray, Bowmouth guitarfish, Green turtle, Hawksbill turtle, Loggerhead turtle, Banded sea krait, Annulated sea snake, Bottlenose dolphin, Spinner dolphin,
        Giant moray, Green moray, Zebra moray, Snowflake moray, Ribbon eel, Spotted garden eel, Great barracuda, Giant trevally, Bluefin trevally, Rainbow runner, Goliath grouper, Common octopus, Blue-ringed octopus,
        Mimic octopus, Flamboyant cuttlefish, Caribbean reef squid, Chambered nautilus, Spanish dancer, Sea wasp, Blue jellyfish, Pygmy seahorse, Tiger tail seahorse, Zebra seahorse,
        Ornate ghost pipefish, Banded pipefish, Caribbean spiny lobster, Pistol shrimp, Peacock mantis shrimp, Hermit crab, Boxer crab, Porcelain crab, Skunk cleaner shrimp, Peppermint shrimp,
        Harlequin shrimp, Slipper lobster, Stonefish, Painted frogfish""",
    "farm": """Foxface rabbitfish, Blue parrotfish, Milkfish, Banggai cardinalfish, Sergeant major, Humbug damselfish, Moon wrasse, Orange-lined triggerfish, Yellow boxfish, Longhorn cowfish, Porcupinefish, Convict tang, Indian mackerel, Anchovy, European sardine, Needlefish,
        Great barracuda, Green turtle, Hawksbill turtle, Olive ridley turtle, Dugong, Bottlenose dolphin, Annulated sea snake, Bluespotted ribbontail ray, Common seahorse, Tiger tail seahorse, Banded pipefish, Ornate ghost pipefish,
        Common cuttlefish, Bobtail squid, Mimic octopus, Blue-ringed octopus, Blue jellyfish, Moon jelly, Hermit crab, Giant tiger prawn, Stonefish, Zebra moray""",
    "kelp": """Atlantic cod, Atlantic salmon, Atlantic herring, Atlantic mackerel, European seabass, Gilt-head bream, European plaice, Tub gurnard, European conger, Sea lamprey, Beluga sturgeon, Spiny dogfish, Leopard shark, Port Jackson shark, Great white shark, Basking shark,
        Sand tiger shark, Thornback ray, Marbled electric ray, Spotted ratfish, Common seahorse, Lined seahorse, Big-belly seahorse, Long-snouted seahorse, Leafy sea dragon, Weedy sea dragon, Common octopus, Giant Pacific octopus, Common cuttlefish, Bobtail squid,
        Sea otter, Harbour seal, California sea lion, Marine iguana, Gray whale, Vaquita, European lobster, American lobster, California spiny lobster, Sea spider, Lion's mane jellyfish, Moon jelly, Compass jellyfish, Pacific sea nettle, Crystal jelly, Mauve stinger, Fried egg jellyfish, Sea gooseberry, Scallop""",
    "deep": """Anglerfish, Lanternfish, Viperfish, Fangtooth, Gulper eel, Barreleye, Marine hatchetfish, Black dragonfish, Tripod fish, Blobfish, Slender snipe eel, Pacific grenadier, Giant oarfish, African coelacanth, Indonesian coelacanth, Hagfish,
        Goblin shark, Frilled shark, Greenland shark, Bluntnose sixgill shark, Spotted ratfish, Giant squid, Humboldt squid, Dumbo octopus, Vampire squid, Chambered nautilus, Sperm whale, Cuvier's beaked whale, Giant isopod, Sea spider, Japanese spider crab, Swordfish, Opah""",
    "ice": """Narwhal, Beluga whale, Bowhead whale, Orca, Humpback whale, Blue whale, Minke whale, Fin whale, Walrus, Leopard seal, Harbour seal, Emperor penguin, Adélie penguin, Greenland shark, Atlantic cod, Atlantic herring, Antarctic krill, Red king crab, Sea spider, Sea angel, Lion's mane jellyfish, Sea gooseberry""",
    "ocean": """Bluefin tuna, Yellowfin tuna, Skipjack tuna, Albacore, Blue marlin, Black marlin, White marlin, Striped marlin, Sailfish, Swordfish, Mahi-mahi, Wahoo, Spanish mackerel, Atlantic mackerel, Rainbow runner, European sardine, Flying fish, Pilotfish, Remora, Ocean sunfish, Opah,
        Great white shark, Blue shark, Shortfin mako, Thresher shark, Hammerhead shark, Whale shark, Basking shark, Giant manta ray, Spinetail devil ray, Cownose ray, Leatherback turtle, Loggerhead turtle, Olive ridley turtle, Yellow-bellied sea snake, Orca, Humpback whale, Blue whale, Fin whale, Sperm whale,
        Common dolphin, Spinner dolphin, Risso's dolphin, Long-finned pilot whale, Humboldt squid, Man o' war, By-the-wind sailor, Violet sea snail, Blue dragon, Mauve stinger, Compass jellyfish, Pacific sea nettle""",
    "mangrove": """Mudskipper, Gray snapper, Banggai cardinalfish, Milkfish, Atlantic tarpon, Needlefish, Goliath grouper, Great barracuda, Bull shark, Lemon shark, Nurse shark, Largetooth sawfish, Southern stingray, Cownose ray, Spiny butterfly ray, Saltwater crocodile, Manatee, Green turtle, Kemp's ridley turtle, Flatback turtle,
        Fiddler crab, Horseshoe crab, Atlantic blue crab, Ghost crab, Sally Lightfoot crab, Hermit crab, Giant tiger prawn, Pistol shrimp, Lined seahorse, Banded pipefish, Cannonball jellyfish, Bobtail squid""",
    # decorations
    "reef*": """Staghorn coral, Brain coral, Table coral, Cauliflower coral, Fire coral, Toadstool leather coral, Sea fan, Sea whip, Magnificent anemone, Bubble-tip anemone, Christmas tree worms, Tube sponge, Giant barrel sponge, Blue sea squirt, Halimeda, Giant clam, Tiger cowrie, Triton's trumpet,
        Blue sea star, Crown-of-thorns starfish, Royal starfish, Slate pencil urchin, Long-spined sea urchin, Sea apple, Anna's sea slug, Rock""",
    "farm*": """Seaweed line, Green eucheuma, Red eucheuma, Sea grapes, Sea lettuce, Peacock's tail seaweed, Sargassum, Turtle grass, Chocolate chip star, Leaf sheep, Sea bunny, Spotted sea hare, Queen conch, Rock""",
    "kelp*": """Giant kelp, Bull kelp, Sugar kelp, Dulse, Sea lettuce, Dahlia anemone, Plumose anemone, Dead man's fingers, Feather duster worm, Stalked jellyfish, Blue mussels, Common limpet, Red abalone, Chiton, Purple sea urchin, Red sea urchin, Sunflower star, Bat star, Common starfish, Common brittle star, Mossy rock""",
    "deep*": """Black smoker, Giant tube worms, Venus's flower basket, Sea lily, Sea pen, Bamboo coral, Bubblegum coral, Black coral, Sea pig, Rock""",
    "ice*": """Volcano sponge, Antarctic soft coral, Dahlia anemone, Sea lily, Common brittle star, Rock""",
    "ocean*": """Black coral, Sea whip, Bubblegum coral, Giant barrel sponge, Sea pen, Sand dollar, Rock""",
    "mangrove*": """Mangrove roots, Mangrove seedling, Turtle grass, Halimeda, Pacific oyster, Sea lettuce, Queen conch, Chocolate chip star, Sand dollar, Mossy rock""",
}.items()}

BOOK = {page: names(text) for page, text in {  # every other animal is on the fish page
    "shark": """Great white shark, Tiger shark, Bull shark, Blacktip reef shark, Whitetip reef shark, Blue shark, Shortfin mako, Thresher shark, Lemon shark, Nurse shark, Zebra shark, Leopard shark, Goblin shark, Basking shark, Epaulette shark, Sand tiger shark, Hammerhead shark, Port Jackson shark, Whale shark, Spiny dogfish,
        Frilled shark, Greenland shark, Bluntnose sixgill shark, Spotted ratfish, Giant manta ray, Spotted eagle ray, Cownose ray, Bluespotted ribbontail ray, Southern stingray, Leopard whipray, Marbled electric ray, Thornback ray, Spiny butterfly ray, Spinetail devil ray, Largetooth sawfish, Bowmouth guitarfish""",
    "mammal": """Narwhal, Orca, Beluga whale, Humpback whale, Blue whale, Bottlenose dolphin, Sperm whale, Cuvier's beaked whale, Manatee, Harbour seal, Adélie penguin, Emperor penguin, Vaquita, Dugong, Common dolphin, Spinner dolphin, Risso's dolphin, Long-finned pilot whale, Minke whale, Gray whale, Bowhead whale, Fin whale, Leopard seal, Sea otter, California sea lion, Walrus""",
    "reptile": "Green turtle, Hawksbill turtle, Loggerhead turtle, Olive ridley turtle, Kemp's ridley turtle, Flatback turtle, Leatherback turtle, Banded sea krait, Yellow-bellied sea snake, Annulated sea snake, Marine iguana, Saltwater crocodile",
    "crab": """Fiddler crab, Caribbean spiny lobster, California spiny lobster, European lobster, American lobster, Pistol shrimp, Hermit crab, Horseshoe crab, Peacock mantis shrimp, Sea spider, Atlantic blue crab, Sally Lightfoot crab, Red king crab, Japanese spider crab, Boxer crab, Porcelain crab, Ghost crab, Skunk cleaner shrimp,
        Peppermint shrimp, Harlequin shrimp, Giant tiger prawn, Giant isopod, Slipper lobster, Antarctic krill""",
    "octopus": "Common octopus, Blue-ringed octopus, Mimic octopus, Giant Pacific octopus, Dumbo octopus, Vampire squid, Giant squid, Humboldt squid, Common cuttlefish, Flamboyant cuttlefish, Caribbean reef squid, Bobtail squid, Chambered nautilus, Scallop, Spanish dancer, Blue dragon, Violet sea snail, Sea angel",
    "jelly": "Lion's mane jellyfish, Blue jellyfish, Sea wasp, Moon jelly, Compass jellyfish, Pacific sea nettle, Fried egg jellyfish, Mauve stinger, Crystal jelly, Cannonball jellyfish, Man o' war, By-the-wind sailor, Sea gooseberry",
}.items()}

TAPS = {tap: names(text) for tap, text in {
    "puff": "Porcupinefish",
    "ink": "Common octopus, Blue-ringed octopus, Mimic octopus, Giant Pacific octopus, Giant squid, Humboldt squid, Common cuttlefish, Flamboyant cuttlefish, Caribbean reef squid, Bobtail squid",
    "back": """Common octopus, Blue-ringed octopus, Mimic octopus, Giant Pacific octopus, Giant squid, Humboldt squid, Common cuttlefish, Caribbean reef squid, Bobtail squid, Chambered nautilus, Caribbean spiny lobster, California spiny lobster, European lobster, American lobster, Slipper lobster,
        Pistol shrimp, Skunk cleaner shrimp, Peppermint shrimp, Giant tiger prawn, Antarctic krill""",  # shoots off tail first
    "leap": """Flying fish, Bottlenose dolphin, Common dolphin, Spinner dolphin, Risso's dolphin, Orca, Humpback whale, Minke whale, Great white shark, Shortfin mako, Thresher shark, Basking shark, Spotted eagle ray, Giant manta ray, Spinetail devil ray, Blue marlin, Black marlin, White marlin, Striped marlin, Sailfish, Swordfish,
        Mahi-mahi, Atlantic salmon, Milkfish, Atlantic tarpon, Needlefish, Yellowfin tuna, Skipjack tuna, Bluefin tuna, Adélie penguin, California sea lion""",
    "blow": "Blue whale, Fin whale, Gray whale, Bowhead whale, Sperm whale, Cuvier's beaked whale, Long-finned pilot whale, Beluga whale, Narwhal, Vaquita, Dugong, Manatee",
}.items()}
GLOW = {  # where the light is on the picture (from left, from top), its reach as a part of the width, its colour
    "Anglerfish": (.95, .2, .35, "#b8fff0"), "Black dragonfish": (.9, .93, .22, "#ffe27a"), "Gulper eel": (.01, .62, .14, "#ff9ab4"), "Lanternfish": (.5, .6, .6, "#8fe8ff"), "Viperfish": (.45, .7, .5, "#8fe8ff"),
    "Marine hatchetfish": (.45, .8, .5, "#8fe8ff"), "Vampire squid": (.5, .5, .8, "#8fb8ff"), "Humboldt squid": (.4, .5, .5, "#ff9a8a"), "Crystal jelly": (.5, .45, .7, "#8fffb0"), "Mauve stinger": (.5, .3, 1, "#ffa0e8"),
    "Sea gooseberry": (.5, .35, .5, "#b0e0ff"), "Antarctic krill": (.5, .5, .5, "#a0d8ff"), "Bobtail squid": (.45, .5, .6, "#a8f0ff"), "Blue-ringed octopus": (.5, .5, .7, "#4fa8ff"),
}
