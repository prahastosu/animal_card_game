"""What the sticker book tells about each animal, in English and Indonesian. art.py checks that every animal is here.
Habitat is made of the places in nature.py plus the region; food is a list of words from FOOD."""

from nature import names

HABITAT = {  # place: English, Indonesian
    "reef": ("coral reef", "terumbu karang"), "farm": ("shallow coast", "pesisir dangkal"), "kelp": ("cool coast", "pesisir sejuk"),
    "deep": ("deep ocean", "laut dalam"), "ice": ("icy sea", "laut es"), "ocean": ("open ocean", "laut lepas"), "mangrove": ("shallow coast", "pesisir dangkal"),
    "stream": ("mountain stream", "sungai pegunungan"), "forest": ("rainforest river", "sungai hutan hujan"), "pond": ("ponds and aquariums", "kolam dan akuarium"),
}
# A place in the game holds more animals than really use its plants, so the plants are named only for these.
PLANTS = {
    "farm": (("seagrass and seaweed beds", "padang lamun dan rumput laut"), names("""Foxface rabbitfish, Milkfish, Banggai cardinalfish, Longhorn cowfish, Green turtle, Dugong, Common seahorse,
        Tiger tail seahorse, Banded pipefish, Ornate ghost pipefish, Common cuttlefish, Bobtail squid, Blue parrotfish,
        Thorny seahorse, Dwarf seahorse, Robust ghost pipefish""")),
    "kelp": (("kelp forest", "hutan kelp"), names("""Leopard shark, Port Jackson shark, Big-belly seahorse, Leafy sea dragon, Weedy sea dragon, Giant Pacific octopus,
        Sea otter, Harbour seal, California sea lion, California spiny lobster, Horn shark, Purple-striped jelly""")),
    "mangrove": (("mangroves", "hutan bakau"), names("""Mudskipper, Gray snapper, Milkfish, Atlantic tarpon, Goliath grouper, Great barracuda, Lemon shark, Nurse shark,
        Largetooth sawfish, Saltwater crocodile, Manatee, Fiddler crab, Giant tiger prawn, Mud crab, Barramundi""")),
}
REGION = dict(line.split("=") for line in """Indo-Pacific=Indo-Pasifik
Indonesia=Indonesia
Southeast Asia=Asia Tenggara
Western Pacific=Pasifik Barat
Eastern Pacific=Pasifik Timur
North Pacific=Pasifik Utara
Red Sea=Laut Merah
Caribbean and western Atlantic=Karibia dan Atlantik Barat
Atlantic=Atlantik
North Atlantic=Atlantik Utara
Mediterranean and eastern Atlantic=Mediterania dan Atlantik Timur
Black Sea and Caspian Sea=Laut Hitam dan Laut Kaspia
Gulf of California=Teluk California
Galápagos Islands=Kepulauan Galápagos
Australia=Australia
Australia and New Zealand=Australia dan Selandia Baru
Northern Australia=Australia Utara
East Africa=Afrika Timur
Japan=Jepang
East Asia=Asia Timur
South Asia=Asia Selatan
Borneo and Sumatra=Kalimantan dan Sumatra
Java=Jawa
Papua=Papua
Papua and northern Australia=Papua dan Australia Utara
Thailand=Thailand
Vietnam=Vietnam
China=Tiongkok
Sri Lanka=Sri Lanka
Himalayas=Himalaya
Europe=Eropa
Europe and Asia=Eropa dan Asia
Africa=Afrika
Congo=Kongo
Lake Malawi=Danau Malawi
North America=Amerika Utara
Mexico=Meksiko
Central America=Amerika Tengah
Amazon=Amazon
Andes mountains=Pegunungan Andes
Hawaii=Hawaii
South America=Amerika Selatan
Southern Africa=Afrika bagian selatan
Arctic=Arktika
Antarctica=Antarktika
Southern Ocean=Samudra Selatan
cool seas worldwide=laut sejuk di seluruh dunia
cold northern seas=laut dingin di utara
warm seas worldwide=laut hangat di seluruh dunia
oceans worldwide=samudra di seluruh dunia""".splitlines())
FOOD = dict(line.split("=") for line in """algae=alga
water plants=tumbuhan air
leaves=daun
tree bark=kulit kayu
fruit=buah
seeds=biji
insects=serangga
insect larvae=larva serangga
mosquito larvae=jentik nyamuk
crayfish=lobster air tawar
frogs=katak
small mammals=mamalia kecil
plankton=plankton
small fish=ikan kecil
fish=ikan
fish eggs=telur ikan
squid=cumi-cumi
octopus=gurita
crabs=kepiting
lobsters=lobster
shrimp=udang
krill=kril
tiny crustaceans=udang-udangan kecil
worms=cacing
snails=siput
clams=kerang
sea urchins=bulu babi
starfish=bintang laut
brittle stars=bintang ular
corals=karang
sponges=spons
sea squirts=sea squirt
anemones=anemon
jellyfish=ubur-ubur
man o' war=ubur-ubur api
seagrass=lamun
seaweed=rumput laut
leaves=daun
seals=anjing laut
penguins=penguin
sea turtles=penyu
sea snakes=ular laut
birds=burung
mammals=mamalia
rays=pari
eels=belut laut
sea butterflies=kupu-kupu laut
parasites on other fish=parasit di tubuh ikan lain
blood of fish=darah ikan
dead animals=bangkai hewan
food scraps=sisa makanan
bits of food in the mud=sisa makanan di lumpur""".splitlines())

# name | Latin name | Indonesian name | region | food | fun fact | fun fact in Indonesian
FACTS = {row[0]: row[1:] for row in ([cell.strip() for cell in line.split("|")] for line in """
Ocellaris clownfish|Amphiprion ocellaris|Ikan badut ocellaris|Indo-Pacific|plankton, algae, tiny crustaceans|It lives safely among stinging anemone arms, because slime protects its skin.|Ia aman tinggal di antara tentakel anemon yang menyengat karena kulitnya dilindungi lendir.
Maroon clownfish|Amphiprion biaculeatus|Ikan badut merah marun|Indo-Pacific|plankton, algae|It has a sharp spine on each cheek.|Ada duri tajam di setiap pipinya.
Tomato clownfish|Amphiprion frenatus|Ikan badut tomat|Western Pacific|plankton, algae|Babies have two or three white stripes, but grown-ups keep only one.|Anaknya punya dua atau tiga garis putih, tetapi yang dewasa hanya punya satu.
Pink skunk clownfish|Amphiprion perideraion|Ikan badut sigung merah muda|Indo-Pacific|plankton, algae|It has a white line along its back, like a skunk.|Ada garis putih di punggungnya, mirip sigung.
Daisy parrotfish|Chlorurus sordidus|Ikan kakatua daisy|Indo-Pacific|algae|It crunches coral rock and poops out white sand.|Ia mengunyah batu karang lalu mengeluarkannya sebagai pasir putih.
Blue parrotfish|Scarus coeruleus|Ikan kakatua biru|Caribbean and western Atlantic|algae|Its teeth are joined together like a parrot's beak.|Giginya menyatu seperti paruh burung kakatua.
Midnight parrotfish|Scarus coelestinus|Ikan kakatua tengah malam|Caribbean and western Atlantic|algae|Its beak never stops growing, so scraping rocks keeps it short.|Paruhnya terus tumbuh, jadi mengerik batu membuatnya tetap pendek.
Red snapper|Lutjanus campechanus|Kakap merah Atlantik|Caribbean and western Atlantic|fish, shrimp, crabs, squid|It can live for more than 50 years.|Ia bisa hidup lebih dari 50 tahun.
Gray snapper|Lutjanus griseus|Kakap abu-abu|Caribbean and western Atlantic|small fish, shrimp, crabs|Young ones hide among mangrove roots until they are big enough for the reef.|Anaknya bersembunyi di akar bakau sampai cukup besar untuk pindah ke terumbu.
Red lionfish|Pterois volitans|Lepu ayam merah|Indo-Pacific|small fish, shrimp|The spines on its back are venomous, so nobody should touch it.|Duri di punggungnya berbisa, jadi jangan disentuh.
Blue tang|Paracanthurus hepatus|Botana biru|Indo-Pacific|plankton, algae|It has a spine by its tail as sharp as a little knife.|Di dekat ekornya ada duri setajam pisau kecil.
Yellow tang|Zebrasoma flavescens|Botana kuning|North Pacific|algae|It nibbles algae off the shells of sea turtles.|Ia membersihkan alga dari cangkang penyu.
Powder blue tang|Acanthurus leucosternon|Botana biru muda|Indo-Pacific|algae|Big groups graze on the reef together, like cows in a field.|Mereka makan alga beramai-ramai seperti sapi di padang rumput.
Sailfin tang|Zebrasoma velifer|Botana layar|Indo-Pacific|algae|It raises its fins like sails to look twice as big.|Ia membentangkan siripnya seperti layar agar tampak jauh lebih besar.
Naso tang|Naso lituratus|Botana naso|Indo-Pacific|seaweed|Its orange mouth looks as if it is wearing lipstick.|Mulutnya oranye seperti memakai lipstik.
Purple tang|Zebrasoma xanthurum|Botana ungu|Red Sea|algae|Its body is purple, but its tail is bright yellow.|Tubuhnya ungu, tetapi ekornya kuning cerah.
Convict tang|Acanthurus triostegus|Botana garis|Indo-Pacific|algae|Its black stripes look like an old-time prisoner's clothes.|Garis hitamnya mirip baju narapidana zaman dulu.
Achilles tang|Acanthurus achilles|Botana Achilles|Western Pacific|algae|It loves places where the waves crash.|Ia suka tempat ombak memecah.
Bluespine unicornfish|Naso unicornis|Ikan unicorn duri biru|Indo-Pacific|seaweed|The horn on its forehead grows as it gets older.|Tanduk di dahinya tumbuh saat ia makin besar.
Moorish idol|Zanclus cornutus|Ikan moris idol|Indo-Pacific|sponges, algae|Its long mouth reaches food hidden in cracks.|Mulut panjangnya bisa meraih makanan di celah karang.
Copperband butterflyfish|Chelmon rostratus|Kepe-kepe garis tembaga|Indo-Pacific|worms, tiny crustaceans|The dark spot on its fin looks like an eye and fools hunters.|Bintik gelap di siripnya mirip mata dan mengecoh pemangsa.
Raccoon butterflyfish|Chaetodon lunula|Kepe-kepe rakun|Indo-Pacific|worms, snails, corals|It wears a dark mask like a raccoon and is active at night.|Ia bertopeng gelap seperti rakun dan aktif di malam hari.
Threadfin butterflyfish|Chaetodon auriga|Kepe-kepe auriga|Indo-Pacific|worms, corals, algae|A long thread grows from the back fin of a grown-up.|Sirip punggung ikan dewasa punya benang panjang.
Longnose butterflyfish|Forcipiger flavissimus|Kepe-kepe hidung panjang|Indo-Pacific|worms, tiny crustaceans|Its long snout works like tweezers.|Moncong panjangnya bekerja seperti pinset.
Pennant coralfish|Heniochus acuminatus|Ikan bendera|Indo-Pacific|plankton, tiny crustaceans|Its long white fin waves like a flag.|Sirip putihnya yang panjang melambai seperti bendera.
Emperor angelfish|Pomacanthus imperator|Ikan bidadari kaisar|Indo-Pacific|sponges, algae|Young ones have blue and white rings and look like a different fish.|Anaknya berpola lingkaran biru putih, seperti ikan yang berbeda.
Royal angelfish|Pygoplites diacanthus|Ikan bidadari kerajaan|Indo-Pacific|sponges, sea squirts|It likes to stay close to caves where it can hide.|Ia suka tinggal di dekat gua tempat ia bisa bersembunyi.
Flame angelfish|Centropyge loriculus|Ikan bidadari api|Western Pacific|algae, tiny crustaceans|It is only as long as a finger but glows like fire.|Panjangnya hanya sejari, tetapi warnanya menyala seperti api.
Bicolor angelfish|Centropyge bicolor|Ikan bidadari dua warna|Indo-Pacific|algae, worms, tiny crustaceans|It looks as if it was dipped in two pots of paint.|Ia tampak seperti dicelup ke dua kaleng cat.
Queen angelfish|Holacanthus ciliaris|Ikan bidadari ratu|Caribbean and western Atlantic|sponges, sea squirts, algae|The spot on its head looks like a crown.|Bintik di kepalanya mirip mahkota.
French angelfish|Pomacanthus paru|Ikan bidadari Prancis|Caribbean and western Atlantic|sponges, algae, sea squirts|Pairs often stay together for a long time.|Mereka sering hidup berpasangan dalam waktu lama.
Coral beauty|Centropyge bispinosa|Ikan bidadari jelita|Indo-Pacific|algae|It dashes from one hiding hole to the next all day.|Sepanjang hari ia melesat dari satu lubang ke lubang lain.
Rock beauty|Holacanthus tricolor|Ikan bidadari batu|Caribbean and western Atlantic|sponges, algae|Young ones are all yellow with one dark spot.|Anaknya kuning polos dengan satu bintik gelap.
Clown triggerfish|Balistoides conspicillum|Triger badut|Indo-Pacific|sea urchins, crabs, clams|Its jaws are strong enough to crack a sea urchin.|Rahangnya cukup kuat untuk memecahkan bulu babi.
Picasso triggerfish|Rhinecanthus aculeatus|Triger Picasso|Indo-Pacific|algae, worms, sea urchins, crabs|In Hawaii it is called humuhumunukunukuapua'a.|Di Hawaii namanya humuhumunukunukuapua'a.
Queen triggerfish|Balistes vetula|Triger ratu|Atlantic|sea urchins, crabs|It blows water at sea urchins to flip them over.|Ia menyemburkan air untuk membalikkan bulu babi.
Orange-lined triggerfish|Balistapus undulatus|Triger garis oranye|Indo-Pacific|algae, sea urchins, crabs, corals|At night it locks itself into a hole with the spine on its back.|Malam hari ia mengunci tubuhnya di lubang dengan duri punggungnya.
Redtoothed triggerfish|Odonus niger|Triger gigi merah|Indo-Pacific|plankton, sponges|Its teeth really are red.|Giginya memang berwarna merah.
Banggai cardinalfish|Pterapogon kauderni|Capungan Banggai|Indonesia|plankton, tiny crustaceans|In the wild it comes from the Banggai Islands, and the father carries the eggs in his mouth.|Asalnya dari Kepulauan Banggai, dan sang ayah mengerami telur di dalam mulutnya.
Mandarinfish|Synchiropus splendidus|Ikan mandarin|Western Pacific|tiny crustaceans, worms|Its skin has no scales, only bad-tasting slime.|Kulitnya tidak bersisik, hanya dilapisi lendir yang tidak enak.
Royal gramma|Gramma loreto|Gramma kerajaan|Caribbean and western Atlantic|plankton, parasites on other fish|It often swims upside down under ledges.|Ia sering berenang terbalik di bawah tebing karang.
Sergeant major|Abudefduf vaigiensis|Ikan sersan mayor|Indo-Pacific|plankton, algae|Its stripes look like the badge of an army sergeant.|Garis-garisnya mirip tanda pangkat sersan.
Blue-green chromis|Chromis viridis|Betok biru hijau|Indo-Pacific|plankton|A whole group can vanish into one coral in a moment.|Satu kawanan bisa lenyap ke dalam satu karang dalam sekejap.
Yellowtail damselfish|Chrysiptera parasema|Betok ekor kuning|Western Pacific|plankton, algae|It is small but bravely guards its own patch of coral.|Tubuhnya kecil, tetapi ia berani menjaga karangnya sendiri.
Blue devil|Chrysiptera cyanea|Betok biru|Indo-Pacific|algae, plankton|When scared it can turn almost black.|Saat takut, warnanya bisa berubah hampir hitam.
Humbug damselfish|Dascyllus aruanus|Betok zebra|Indo-Pacific|plankton, algae|A little family shares one coral as its home.|Satu keluarga kecil tinggal bersama di satu karang.
Domino damselfish|Dascyllus trimaculatus|Betok domino|Indo-Pacific|plankton, algae|Young ones live among anemone arms, like clownfish.|Anaknya tinggal di antara tentakel anemon, seperti ikan badut.
Cleaner wrasse|Labroides dimidiatus|Ikan dokter pembersih|Indo-Pacific|parasites on other fish|Big fish line up to be cleaned, and it even swims into their mouths.|Ikan besar antre untuk dibersihkan, bahkan ia masuk ke mulut mereka.
Moon wrasse|Thalassoma lunare|Keling bulan|Indo-Pacific|fish eggs, crabs, small fish|Its yellow tail is shaped like a crescent moon.|Ekor kuningnya berbentuk bulan sabit.
Sixline wrasse|Pseudocheilinus hexataenia|Keling enam garis|Indo-Pacific|tiny crustaceans|At night it sleeps in a bubble of its own slime.|Malam hari ia tidur di dalam gelembung lendirnya sendiri.
Bird wrasse|Gomphosus varius|Keling burung|Indo-Pacific|crabs, shrimp, brittle stars|Its long snout looks like a bird's beak.|Moncong panjangnya mirip paruh burung.
Humphead wrasse|Cheilinus undulatus|Ikan napoleon|Indo-Pacific|snails, sea urchins, crabs, starfish|It is one of the biggest reef fish and can grow as long as a bed.|Ia salah satu ikan karang terbesar dan bisa sepanjang tempat tidur.
Harlequin tuskfish|Choerodon fasciatus|Ikan gading harlequin|Western Pacific|crabs, snails, clams|Its teeth are bright blue.|Giginya berwarna biru terang.
Yellow boxfish|Ostracion cubicum|Buntal kotak kuning|Indo-Pacific|algae, worms, sponges|Its body is a hard box, so only its fins and tail can move.|Tubuhnya kotak keras, jadi hanya sirip dan ekornya yang bergerak.
Longhorn cowfish|Lactoria cornuta|Buntal tanduk|Indo-Pacific|worms, algae, tiny crustaceans|It blows on the sand to uncover its food.|Ia meniup pasir untuk menemukan makanannya.
Coral hind|Cephalopholis miniata|Kerapu merah bintik biru|Indo-Pacific|small fish, shrimp|It waits very still, then gulps its food in a flash.|Ia menunggu tanpa bergerak, lalu menelan mangsa secepat kilat.
Humpback grouper|Chromileptes altivelis|Kerapu tikus|Indo-Pacific|small fish, shrimp|In Indonesia it is called the mouse grouper because of its small pointed head.|Di Indonesia ia disebut kerapu tikus karena kepalanya kecil dan runcing.
Oriental sweetlips|Plectorhinchus vittatus|Bibir tebal garis|Indo-Pacific|worms, shrimp, snails|It rests in groups by day and looks for food at night.|Siang hari ia beristirahat berkelompok, malamnya mencari makan.
Harlequin sweetlips|Plectorhinchus chaetodonoides|Bibir tebal harlequin|Indo-Pacific|shrimp, crabs, snails|Young ones wiggle like a poisonous flatworm; this is their colour as a child.|Anaknya meliuk seperti cacing pipih beracun; inilah warnanya saat masih kecil.
Sea goldie|Pseudanthias squamipinnis|Ikan anthias emas|Indo-Pacific|plankton|All are born female, and some later become male.|Semua lahir betina, lalu sebagian berubah menjadi jantan.
Foxface rabbitfish|Siganus vulpinus|Baronang muka rubah|Western Pacific|algae|Its spines are venomous, but it is a peaceful plant eater.|Durinya berbisa, tetapi ia pemakan tumbuhan yang tenang.
Firefish|Nemateleotris magnifica|Gobi api|Indo-Pacific|plankton|It flicks its tall fin to signal its friends.|Ia menggerakkan sirip tingginya untuk memberi tanda kepada temannya.
Yellow coral goby|Gobiodon okinawae|Gobi karang kuning|Western Pacific|plankton, tiny crustaceans|It perches between coral branches like a tiny bird.|Ia bertengger di sela cabang karang seperti burung mungil.
Flame hawkfish|Neocirrhites armatus|Ikan elang api|Western Pacific|tiny crustaceans, small fish|It sits on coral and swoops down like a hawk.|Ia duduk di atas karang lalu menukik seperti elang.
Longnose hawkfish|Oxycirrhites typus|Ikan elang hidung panjang|Indo-Pacific|tiny crustaceans, small fish|Its red checks hide it among red sea fans.|Pola kotak merah menyamarkannya di antara kipas laut merah.
Bluestripe snapper|Lutjanus kasmira|Kakap garis biru|Indo-Pacific|small fish, shrimp, crabs|By day hundreds gather in one shining yellow cloud.|Siang hari ratusan ikan berkumpul seperti awan kuning berkilau.
Pajama cardinalfish|Sphaeramia nematoptera|Capungan piyama|Western Pacific|plankton, tiny crustaceans|Its spotted back half looks like pajama trousers.|Bagian belakang tubuhnya yang berbintik mirip celana piyama.
Sabre squirrelfish|Sargocentron spiniferum|Ikan tupai pedang|Indo-Pacific|crabs, shrimp, small fish|Its big eyes help it see in the dark.|Mata besarnya membantunya melihat dalam gelap.
Trumpetfish|Aulostomus chinensis|Ikan terompet|Indo-Pacific|small fish, shrimp|It hides by swimming beside bigger fish.|Ia bersembunyi dengan berenang di samping ikan yang lebih besar.
Porcupinefish|Diodon holocanthus|Buntal landak|warm seas worldwide|snails, sea urchins, crabs|It gulps water and swells into a spiky ball.|Ia menelan air sampai menggembung menjadi bola berduri.
Bluefin tuna|Thunnus thynnus|Tuna sirip biru|North Atlantic|fish, squid|It keeps its body warmer than the water around it.|Tubuhnya lebih hangat daripada air di sekitarnya.
Yellowfin tuna|Thunnus albacares|Madidihang|warm seas worldwide|fish, squid, crabs|It must keep swimming to breathe.|Ia harus terus berenang agar bisa bernapas.
Skipjack tuna|Katsuwonus pelamis|Cakalang|warm seas worldwide|small fish, squid, tiny crustaceans|Smoked skipjack, called cakalang fufu, is a famous food from Manado.|Cakalang asap, yaitu cakalang fufu, adalah makanan terkenal dari Manado.
Albacore|Thunnus alalunga|Albakora|warm seas worldwide|fish, squid|Its side fins are very long, like the wings of a glider.|Sirip sampingnya sangat panjang, seperti sayap pesawat layang.
Blue marlin|Makaira nigricans|Marlin biru|warm seas worldwide|fish, squid|Females grow much bigger than males.|Betinanya tumbuh jauh lebih besar daripada jantan.
Black marlin|Istiompax indica|Marlin hitam|Indo-Pacific|fish, squid|Grown-ups cannot fold their stiff side fins flat.|Sirip sampingnya kaku sehingga yang dewasa tidak bisa melipatnya.
White marlin|Kajikia albida|Marlin putih|Atlantic|fish, squid|Its back fin has a round tip, not a pointed one.|Ujung sirip punggungnya membulat, tidak runcing.
Striped marlin|Kajikia audax|Marlin loreng|Indo-Pacific|fish, squid|Its stripes light up when it is excited.|Garis-garisnya menyala saat ia bersemangat.
Sailfish|Istiophorus platypterus|Ikan layaran|warm seas worldwide|fish, squid|It is one of the fastest fish in the sea.|Ia termasuk ikan tercepat di laut.
Swordfish|Xiphias gladius|Ikan pedang|oceans worldwide|fish, squid|It can warm its eyes and brain to see better in cold water.|Ia bisa menghangatkan mata dan otaknya agar melihat lebih baik di air dingin.
Mahi-mahi|Coryphaena hippurus|Lemadang|warm seas worldwide|fish, squid, crabs|It can flash gold, blue and green.|Warnanya bisa berkilau emas, biru, dan hijau.
Wahoo|Acanthocybium solandri|Tenggiri wahoo|warm seas worldwide|fish, squid|It is a fast hunter with teeth like tiny scissors.|Ia pemburu cepat dengan gigi seperti gunting kecil.
Spanish mackerel|Scomberomorus maculatus|Tenggiri Spanyol|Caribbean and western Atlantic|small fish, squid|A cousin of this fish is used to make pempek in Palembang.|Kerabat ikan ini dipakai untuk membuat pempek di Palembang.
Atlantic mackerel|Scomber scombrus|Makerel Atlantik|North Atlantic|plankton, small fish|It has no swim bladder, so it sinks if it stops swimming.|Ia tidak punya gelembung renang, jadi tenggelam bila berhenti berenang.
Indian mackerel|Rastrelliger kanagurta|Ikan kembung|Indo-Pacific|plankton|It swims with its mouth wide open to catch plankton.|Ia berenang dengan mulut terbuka lebar untuk menangkap plankton.
Rainbow runner|Elagatis bipinnulata|Ikan sunglir|warm seas worldwide|small fish, tiny crustaceans|It rubs against sharks to scratch its skin clean.|Ia menggosokkan tubuhnya ke hiu untuk membersihkan kulit.
Great barracuda|Sphyraena barracuda|Barakuda besar|warm seas worldwide|fish, squid|It shoots forward like an arrow to catch fish.|Ia melesat seperti anak panah untuk menangkap ikan.
Giant trevally|Caranx ignobilis|Kuwe gerong|Indo-Pacific|fish, crabs, squid, birds|Some leap out of the water to catch flying birds.|Sebagian bisa melompat keluar air untuk menangkap burung.
Bluefin trevally|Caranx melampygus|Kuwe sirip biru|Indo-Pacific|small fish, shrimp|It hunts together with octopuses and eels.|Ia berburu bersama gurita dan belut laut.
Goliath grouper|Epinephelus itajara|Kerapu goliat|Atlantic|crabs, lobsters, fish|It makes a boom so deep that divers can feel it.|Suara dentumnya begitu dalam sampai penyelam bisa merasakannya.
European sardine|Sardina pilchardus|Sarden Eropa|Mediterranean and eastern Atlantic|plankton|Huge groups turn together like one big animal.|Kawanan besarnya berbelok bersama seperti satu hewan raksasa.
Anchovy|Engraulis encrasicolus|Ikan teri Eropa|Mediterranean and eastern Atlantic|plankton|It is tiny but feeds whales, birds and people.|Ia kecil, tetapi menjadi makanan paus, burung, dan manusia.
Atlantic herring|Clupea harengus|Ikan haring Atlantik|North Atlantic|plankton, krill|Herring make bubbling sounds at night, maybe to stay together.|Pada malam hari ia mengeluarkan bunyi gelembung, mungkin agar tetap berkumpul.
Milkfish|Chanos chanos|Ikan bandeng|Indo-Pacific|algae, plankton|It has no teeth, and people in Indonesia have farmed it for centuries.|Ia tidak punya gigi, dan sudah berabad-abad dibudidayakan di Indonesia.
Atlantic tarpon|Megalops atlanticus|Tarpon Atlantik|Atlantic|fish, crabs, shrimp|It can gulp air at the surface to breathe.|Ia bisa menghirup udara di permukaan untuk bernapas.
Flying fish|Hirundichthys affinis|Ikan terbang|Atlantic|plankton|It can glide over the waves farther than a football field.|Ia bisa melayang di atas ombak lebih jauh dari lapangan sepak bola.
Needlefish|Tylosurus crocodilus|Ikan cendro|warm seas worldwide|small fish|Its bones can be green.|Tulangnya bisa berwarna hijau.
Pilotfish|Naucrates ductor|Ikan pilot|warm seas worldwide|parasites on other fish, food scraps|It swims beside sharks, and they hardly ever eat it.|Ia berenang di samping hiu, dan hiu hampir tidak pernah memakannya.
Remora|Echeneis naucrates|Ikan remora|warm seas worldwide|food scraps, parasites on other fish, small fish|A sucker on its head lets it ride on sharks and turtles.|Alat pengisap di kepalanya membuatnya bisa menumpang pada hiu dan penyu.
Ocean sunfish|Mola mola|Mola-mola|oceans worldwide|jellyfish, small fish, squid|It can weigh as much as a small car and lies on its side to sunbathe.|Beratnya bisa seperti mobil kecil, dan ia suka berjemur sambil berbaring miring.
Opah|Lampris guttatus|Ikan opah|oceans worldwide|squid, fish|It is the first fish found to be warm in its whole body.|Ia ikan pertama yang diketahui hangat di seluruh tubuhnya.
Atlantic cod|Gadus morhua|Kod Atlantik|North Atlantic|fish, crabs, worms|The little beard on its chin helps it feel for food.|Janggut kecil di dagunya membantu meraba makanan.
Atlantic salmon|Salmo salar|Salmon Atlantik|North Atlantic|small fish, shrimp, squid|It finds the river where it was born again by its smell.|Ia menemukan kembali sungai tempat lahirnya lewat bau.
European seabass|Dicentrarchus labrax|Kakap putih Eropa|Mediterranean and eastern Atlantic|small fish, shrimp, crabs|It swims from the sea into river mouths.|Ia berenang dari laut sampai ke muara sungai.
Gilt-head bream|Sparus aurata|Ikan bream kepala emas|Mediterranean and eastern Atlantic|clams, snails, crabs|It wears a golden band between its eyes.|Ada pita emas di antara kedua matanya.
European plaice|Pleuronectes platessa|Ikan sebelah Eropa|North Atlantic|worms, clams|As a baby grows, one eye moves over to the other side.|Saat tumbuh, satu matanya pindah ke sisi yang lain.
Tub gurnard|Chelidonichthys lucerna|Ikan gurnard|Mediterranean and eastern Atlantic|crabs, shrimp, small fish|It walks on the sea floor with finger-like fins.|Ia berjalan di dasar laut dengan sirip yang mirip jari.
Beluga sturgeon|Acipenser huso|Sturgeon beluga|Black Sea and Caspian Sea|fish|It can live for more than 100 years.|Ia bisa hidup lebih dari 100 tahun.
Mudskipper|Boleophthalmus boddarti|Ikan gelodok|Southeast Asia|algae|It is a fish that can walk and breathe out of the water.|Ia ikan yang bisa berjalan dan bernapas di luar air.
Stonefish|Synanceia verrucosa|Ikan batu|Indo-Pacific|small fish, shrimp|It looks just like a rock and is one of the most venomous fish.|Ia persis seperti batu dan termasuk ikan paling berbisa.
Painted frogfish|Antennarius pictus|Ikan kodok|Indo-Pacific|small fish, shrimp|It fishes with a little lure on its own head.|Ia memancing dengan umpan kecil di kepalanya sendiri.
Giant moray|Gymnothorax javanicus|Belut moray raksasa|Indo-Pacific|fish, crabs, octopus|It has a second set of jaws in its throat.|Ia punya rahang kedua di dalam tenggorokannya.
Green moray|Gymnothorax funebris|Belut moray hijau|Caribbean and western Atlantic|fish, crabs, octopus|Its skin is really dark, and yellow slime makes it look green.|Kulitnya sebenarnya gelap; lendir kuning membuatnya tampak hijau.
Zebra moray|Gymnomuraena zebra|Belut moray zebra|Indo-Pacific|crabs, snails, sea urchins|Its flat teeth are made for cracking crabs.|Gigi datarnya dipakai untuk memecahkan kepiting.
Snowflake moray|Echidna nebulosa|Belut moray kepingan salju|Indo-Pacific|crabs, shrimp|It can wriggle over wet rocks from pool to pool.|Ia bisa merayap di batu basah dari satu kolam ke kolam lain.
Ribbon eel|Rhinomuraena quaesita|Belut pita|Indo-Pacific|small fish|It is black when young, then turns blue and later yellow.|Saat muda ia hitam, lalu menjadi biru, dan akhirnya kuning.
Spotted garden eel|Heteroconger hassi|Belut kebun berbintik|Indo-Pacific|plankton|It stands in the sand like grass and waves in the water.|Ia berdiri di pasir seperti rumput yang melambai.
European conger|Conger conger|Belut konger Eropa|Mediterranean and eastern Atlantic|fish, octopus, crabs|It loves to hide in shipwrecks.|Ia suka bersembunyi di bangkai kapal.
Sea lamprey|Petromyzon marinus|Lamprey laut|North Atlantic|blood of fish|It has no jaws, only a round mouth full of teeth.|Ia tidak punya rahang, hanya mulut bundar penuh gigi.
Hagfish|Myxine glutinosa|Ikan hag|North Atlantic|dead animals, worms|It makes buckets of slime and ties itself in a knot to wipe it off.|Ia membuat banyak lendir, lalu menyimpulkan tubuhnya untuk membersihkannya.
Common seahorse|Hippocampus kuda|Kuda laut biasa|Indo-Pacific|tiny crustaceans|The father carries the babies in his pouch.|Sang ayah mengandung anak-anaknya di dalam kantong.
Tiger tail seahorse|Hippocampus comes|Kuda laut ekor harimau|Southeast Asia|tiny crustaceans|Pairs greet each other with a dance every morning.|Pasangannya saling menyapa dengan tarian setiap pagi.
Lined seahorse|Hippocampus erectus|Kuda laut bergaris|Caribbean and western Atlantic|tiny crustaceans|It has no stomach, so it must eat all day.|Ia tidak punya lambung, jadi harus makan sepanjang hari.
Big-belly seahorse|Hippocampus abdominalis|Kuda laut perut besar|Australia and New Zealand|tiny crustaceans|It is one of the biggest seahorses, longer than a ruler.|Ia salah satu kuda laut terbesar, lebih panjang dari penggaris.
Zebra seahorse|Hippocampus zebra|Kuda laut zebra|Northern Australia|tiny crustaceans|Its stripes make it look like a tiny zebra.|Garis-garisnya membuatnya mirip zebra mungil.
Long-snouted seahorse|Hippocampus guttulatus|Kuda laut moncong panjang|Mediterranean and eastern Atlantic|tiny crustaceans|Its skin has soft threads like a horse's mane.|Kulitnya punya benang lembut seperti surai kuda.
Pygmy seahorse|Hippocampus bargibanti|Kuda laut kerdil|Western Pacific|tiny crustaceans|It is as small as a fingernail and looks just like its coral.|Ia sekecil kuku jari dan sangat mirip karang tempatnya tinggal.
Leafy sea dragon|Phycodurus eques|Naga laut berdaun|Australia|tiny crustaceans|It looks like drifting seaweed, so nobody notices it.|Ia mirip rumput laut yang hanyut, jadi sulit terlihat.
Weedy sea dragon|Phyllopteryx taeniolatus|Naga laut rumput|Australia|tiny crustaceans|The father carries the eggs on his tail.|Sang ayah membawa telur di ekornya.
Ornate ghost pipefish|Solenostomus paradoxus|Ikan pipa hantu hias|Indo-Pacific|tiny crustaceans|It floats head down and hides among feather stars.|Ia melayang dengan kepala di bawah dan bersembunyi di antara lili laut.
Banded pipefish|Dunckerocampus dactyliophorus|Ikan pipa belang|Indo-Pacific|tiny crustaceans|It is a straight cousin of the seahorse.|Ia sepupu kuda laut yang bertubuh lurus.
Anglerfish|Melanocetus johnsonii|Ikan sungut ganda|oceans worldwide|fish|Only the female has the glowing lamp; the male is tiny.|Hanya betina yang punya lampu menyala; jantannya sangat kecil.
Lanternfish|Myctophum punctatum|Ikan lentera|North Atlantic|plankton, tiny crustaceans|Every night it swims up from the deep to eat.|Setiap malam ia naik dari laut dalam untuk makan.
Viperfish|Chauliodus sloani|Ikan viper|oceans worldwide|fish, shrimp|Its teeth are too long to fit inside its mouth.|Giginya terlalu panjang untuk muat di dalam mulutnya.
Fangtooth|Anoplogaster cornuta|Ikan gigi taring|oceans worldwide|fish, squid|For its size, its teeth are among the biggest of any sea fish.|Dibanding ukuran tubuhnya, giginya termasuk yang terbesar di antara ikan laut.
Gulper eel|Eurypharynx pelecanoides|Belut pelikan|oceans worldwide|shrimp, fish, squid|Its mouth opens like a giant balloon.|Mulutnya mengembang seperti balon raksasa.
Barreleye|Macropinna microstoma|Ikan mata tabung|North Pacific|jellyfish, tiny crustaceans|You can see its green eyes through its clear head.|Mata hijaunya terlihat dari luar karena kepalanya bening.
Marine hatchetfish|Argyropelecus aculeatus|Ikan kapak laut|warm seas worldwide|plankton, tiny crustaceans|Lights on its belly hide its shadow from hunters below.|Lampu di perutnya menyamarkan bayangannya dari pemangsa di bawah.
Black dragonfish|Idiacanthus atlanticus|Ikan naga hitam|Southern Ocean|fish, tiny crustaceans|Only females have the glowing beard and the big teeth.|Hanya betina yang punya janggut menyala dan gigi besar.
Tripod fish|Bathypterois grallator|Ikan tripod|oceans worldwide|tiny crustaceans|It stands on three long fins and waits for food to drift by.|Ia berdiri di atas tiga sirip panjang sambil menunggu makanan lewat.
Blobfish|Psychrolutes microporos|Ikan blob|Australia and New Zealand|snails|Deep down it looks like a normal fish; it turns to jelly only at the surface.|Di laut dalam ia tampak seperti ikan biasa; baru di permukaan tubuhnya lembek seperti jeli.
Slender snipe eel|Nemichthys scolopaceus|Belut paruh burung|oceans worldwide|tiny crustaceans|It is as long as a child but as thin as a pencil.|Panjangnya seperti anak kecil, tetapi tipis seperti pensil.
Pacific grenadier|Coryphaenoides acrolepis|Ikan ekor tikus Pasifik|North Pacific|fish, squid, shrimp|Its long thin tail earned it the name rattail.|Ekornya panjang dan tipis sehingga dijuluki ikan ekor tikus.
Giant oarfish|Regalecus glesne|Ikan dayung raksasa|oceans worldwide|krill, tiny crustaceans|It is the longest bony fish, longer than a car.|Ia ikan bertulang keras terpanjang, lebih panjang dari mobil.
African coelacanth|Latimeria chalumnae|Coelacanth Afrika|East Africa|fish, squid|People thought it was extinct until one was caught in 1938.|Orang mengira ia sudah punah sampai seekor tertangkap pada tahun 1938.
Indonesian coelacanth|Latimeria menadoensis|Ikan raja laut|Indonesia|fish, squid|It was discovered in the sea near Manado, Sulawesi.|Ia ditemukan di laut dekat Manado, Sulawesi.
Great white shark|Carcharodon carcharias|Hiu putih besar|cool seas worldwide|seals, fish, rays|It can lose and regrow thousands of teeth in its life.|Ribuan giginya bisa tanggal dan tumbuh lagi sepanjang hidupnya.
Tiger shark|Galeocerdo cuvier|Hiu macan|warm seas worldwide|fish, sea turtles, birds, sea snakes|It eats almost anything, and its stripes fade with age.|Ia makan hampir apa saja, dan lorengnya memudar saat tua.
Bull shark|Carcharhinus leucas|Hiu banteng|warm seas worldwide|fish, rays, sea turtles|It can live in rivers as well as in the sea.|Ia bisa hidup di sungai maupun di laut.
Blacktip reef shark|Carcharhinus melanopterus|Hiu karang sirip hitam|Indo-Pacific|small fish, squid|It hunts in water so shallow that its fin sticks out.|Ia berburu di air sangat dangkal sampai siripnya terlihat.
Whitetip reef shark|Triaenodon obesus|Hiu karang sirip putih|Indo-Pacific|fish, octopus, crabs|By day it rests on the bottom, often in a pile with friends.|Siang hari ia beristirahat di dasar, sering bertumpuk dengan temannya.
Blue shark|Prionace glauca|Hiu biru|oceans worldwide|squid, fish|It travels across whole oceans.|Ia mengembara menyeberangi samudra.
Shortfin mako|Isurus oxyrinchus|Hiu mako sirip pendek|oceans worldwide|fish, squid|It is the fastest shark of all.|Ia hiu tercepat di dunia.
Thresher shark|Alopias vulpinus|Hiu tikus|oceans worldwide|fish, squid|It whips fish with its very long tail.|Ia mencambuk ikan dengan ekornya yang sangat panjang.
Lemon shark|Negaprion brevirostris|Hiu lemon|Caribbean and western Atlantic|fish, rays, crabs|Babies grow up among mangrove roots with their friends.|Anaknya tumbuh di antara akar bakau bersama teman-temannya.
Nurse shark|Ginglymostoma cirratum|Hiu perawat|Caribbean and western Atlantic|fish, crabs, lobsters, snails|It sucks food out of holes like a vacuum cleaner.|Ia menyedot makanan dari lubang seperti penyedot debu.
Zebra shark|Stegostoma tigrinum|Hiu belimbing|Indo-Pacific|snails, clams, crabs, small fish|Babies have stripes, and grown-ups have spots.|Anaknya bergaris, sedangkan yang dewasa berbintik.
Leopard shark|Triakis semifasciata|Hiu macan tutul|Eastern Pacific|crabs, clams, worms, fish|It is gentle and harmless to people.|Ia jinak dan tidak berbahaya bagi manusia.
Goblin shark|Mitsukurina owstoni|Hiu goblin|oceans worldwide|fish, squid, crabs|Its jaws shoot forward to grab food.|Rahangnya melesat ke depan untuk menangkap mangsa.
Basking shark|Cetorhinus maximus|Hiu penjemur|cool seas worldwide|plankton|It is the second biggest fish and eats with its mouth wide open.|Ia ikan terbesar kedua dan makan dengan mulut terbuka lebar.
Epaulette shark|Hemiscyllium ocellatum|Hiu berjalan|Northern Australia|worms, crabs|It can walk on its fins, even out of the water.|Ia bisa berjalan dengan siripnya, bahkan di luar air.
Sand tiger shark|Carcharias taurus|Hiu harimau pasir|warm seas worldwide|fish, rays, squid|It swallows air to float without moving.|Ia menelan udara agar bisa mengapung tanpa bergerak.
Hammerhead shark|Sphyrna mokarran|Hiu martil besar|warm seas worldwide|rays, fish|Its wide head finds rays hidden under the sand.|Kepala lebarnya bisa menemukan pari yang tersembunyi di pasir.
Port Jackson shark|Heterodontus portusjacksoni|Hiu Port Jackson|Australia|sea urchins, starfish, crabs|Its eggs look like a corkscrew.|Telurnya berbentuk ulir seperti sekrup.
Whale shark|Rhincodon typus|Hiu paus|warm seas worldwide|plankton, small fish, fish eggs|It is the biggest fish in the world, and you can meet it in Cenderawasih Bay, Papua.|Ia ikan terbesar di dunia dan bisa ditemui di Teluk Cenderawasih, Papua.
Spiny dogfish|Squalus acanthias|Hiu duri|cool seas worldwide|fish, squid, crabs|Mothers carry their babies for almost two years.|Induknya mengandung hampir dua tahun.
Frilled shark|Chlamydoselachus anguineus|Hiu berjumbai|oceans worldwide|squid, fish|It has about 300 teeth shaped like tiny forks.|Ia punya sekitar 300 gigi berbentuk seperti garpu kecil.
Greenland shark|Somniosus microcephalus|Hiu Greenland|North Atlantic|fish, seals, dead animals|It can live for hundreds of years, longer than any other animal with a backbone.|Ia bisa hidup ratusan tahun, terlama di antara hewan bertulang belakang.
Bluntnose sixgill shark|Hexanchus griseus|Hiu enam insang|oceans worldwide|fish, rays, squid|It has six gill slits; most sharks have five.|Ia punya enam celah insang; kebanyakan hiu hanya lima.
Spotted ratfish|Hydrolagus colliei|Ikan tikus berbintik|Eastern Pacific|clams, crabs, worms|It flaps its side fins like wings.|Ia mengepakkan sirip sampingnya seperti sayap.
Giant manta ray|Mobula birostris|Pari manta raksasa|warm seas worldwide|plankton|It has the biggest brain of any fish.|Otaknya paling besar di antara semua ikan.
Spotted eagle ray|Aetobatus narinari|Pari elang bintik|Atlantic|clams, snails, crabs|It digs for food with a snout like a duck's bill.|Ia menggali makanan dengan moncong mirip paruh bebek.
Cownose ray|Rhinoptera bonasus|Pari hidung sapi|Caribbean and western Atlantic|clams, snails|Thousands may travel together.|Ribuan ekor bisa bepergian bersama.
Bluespotted ribbontail ray|Taeniura lymma|Pari totol biru|Indo-Pacific|worms, crabs, shrimp|Its bright blue spots warn that its tail is venomous.|Bintik biru cerahnya memberi tanda bahwa ekornya berbisa.
Southern stingray|Hypanus americanus|Pari selatan|Caribbean and western Atlantic|clams, worms, crabs, small fish|It hides under the sand with only its eyes showing.|Ia bersembunyi di bawah pasir dan hanya matanya yang tampak.
Leopard whipray|Himantura leoparda|Pari macan tutul|Indo-Pacific|crabs, small fish, clams|Its tail can be much longer than its body.|Ekornya bisa jauh lebih panjang dari tubuhnya.
Marbled electric ray|Torpedo marmorata|Pari listrik marmer|Mediterranean and eastern Atlantic|small fish|It makes electricity to stun its food.|Ia menghasilkan listrik untuk melumpuhkan mangsa.
Thornback ray|Raja clavata|Pari duri|Mediterranean and eastern Atlantic|crabs, shrimp, small fish|Its egg cases are called mermaid's purses.|Kantong telurnya dijuluki dompet putri duyung.
Spiny butterfly ray|Gymnura altavela|Pari kupu-kupu berduri|Atlantic|fish, crabs|It is much wider than it is long.|Tubuhnya jauh lebih lebar daripada panjangnya.
Spinetail devil ray|Mobula mobular|Pari setan|warm seas worldwide|krill, small fish|It jumps high out of the water and lands with a splash.|Ia melompat tinggi keluar air lalu jatuh dengan cipratan besar.
Largetooth sawfish|Pristis pristis|Pari gergaji|warm seas worldwide|fish, shrimp|It is a ray, not a shark, and it is born with a soft saw.|Ia pari, bukan hiu, dan gergajinya masih lunak saat lahir.
Bowmouth guitarfish|Rhina ancylostomus|Pari barong|Indo-Pacific|crabs, clams, fish|It looks like half shark and half ray.|Ia tampak seperti setengah hiu dan setengah pari.
Narwhal|Monodon monoceros|Narwhal|Arctic|fish, squid, shrimp|Its long tusk is really a tooth.|Gadingnya yang panjang sebenarnya adalah gigi.
Orca|Orcinus orca|Orca (paus pembunuh)|oceans worldwide|fish, seals, squid|It is the biggest dolphin, and each family has its own calls.|Ia lumba-lumba terbesar, dan tiap keluarga punya suara sendiri.
Beluga whale|Delphinapterus leucas|Paus beluga|Arctic|fish, squid, crabs|It is called the canary of the sea because it sings so much.|Ia dijuluki burung kenari laut karena suka bernyanyi.
Humpback whale|Megaptera novaeangliae|Paus bungkuk|oceans worldwide|krill, small fish|Males sing long songs that travel far through the sea.|Jantannya menyanyikan lagu panjang yang terdengar jauh di laut.
Blue whale|Balaenoptera musculus|Paus biru|oceans worldwide|krill|It is the biggest animal that has ever lived.|Ia hewan terbesar yang pernah hidup.
Bottlenose dolphin|Tursiops truncatus|Lumba-lumba hidung botol|warm seas worldwide|fish, squid|Each one has its own whistle, like a name.|Masing-masing punya siulan sendiri, seperti nama.
Sperm whale|Physeter macrocephalus|Paus sperma|oceans worldwide|squid, fish|It sleeps standing upright in the water.|Ia tidur dengan posisi tegak di dalam air.
Cuvier's beaked whale|Ziphius cavirostris|Paus paruh Cuvier|oceans worldwide|squid, fish|It dives deeper than any other mammal, almost 3 kilometres.|Ia menyelam paling dalam di antara mamalia, hampir 3 kilometer.
Manatee|Trichechus manatus|Manatee|Caribbean and western Atlantic|seagrass, leaves|This gentle sea cow is related to elephants.|Sapi laut yang lembut ini berkerabat dengan gajah.
Dugong|Dugong dugon|Duyung|Indo-Pacific|seagrass|Sailors may have mistaken it for a mermaid.|Pelaut dulu mungkin mengiranya putri duyung.
Harbour seal|Phoca vitulina|Anjing laut pelabuhan|cold northern seas|fish, squid, crabs|It rests on the beach curved like a banana.|Ia beristirahat di pantai dengan tubuh melengkung seperti pisang.
Leopard seal|Hydrurga leptonyx|Anjing laut macan tutul|Antarctica|krill, penguins, fish, seals|Some of its teeth work like a sieve for krill.|Sebagian giginya berfungsi seperti saringan untuk kril.
California sea lion|Zalophus californianus|Singa laut California|Eastern Pacific|fish, squid|It can walk on its flippers and barks like a dog.|Ia bisa berjalan dengan siripnya dan menggonggong seperti anjing.
Walrus|Odobenus rosmarus|Walrus|Arctic|clams, worms, snails|It uses its tusks to pull itself onto the ice.|Ia memakai gadingnya untuk naik ke atas es.
Sea otter|Enhydra lutris|Berang-berang laut|North Pacific|sea urchins, clams, crabs|It uses stones as tools to open shells.|Ia memakai batu sebagai alat untuk membuka kerang.
Adélie penguin|Pygoscelis adeliae|Penguin Adélie|Antarctica|krill, fish|It builds its nest out of little stones.|Ia membuat sarang dari batu-batu kecil.
Emperor penguin|Aptenodytes forsteri|Penguin kaisar|Antarctica|fish, krill, squid|The father keeps the egg warm on his feet all winter.|Sang ayah menghangatkan telur di atas kakinya sepanjang musim dingin.
Vaquita|Phocoena sinus|Vaquita|Gulf of California|fish, squid, shrimp|It is the smallest and rarest porpoise; only a few are left.|Ia kerabat lumba-lumba yang paling kecil dan paling langka; hanya tersisa sedikit.
Common dolphin|Delphinus delphis|Lumba-lumba biasa|oceans worldwide|fish, squid|It has an hourglass pattern on its side.|Ada pola jam pasir di sisi tubuhnya.
Spinner dolphin|Stenella longirostris|Lumba-lumba pemintal|warm seas worldwide|small fish, squid, shrimp|It leaps and spins many times in the air; you can see it at Lovina, Bali.|Ia melompat dan berputar berkali-kali di udara; bisa dilihat di Lovina, Bali.
Risso's dolphin|Grampus griseus|Lumba-lumba Risso|warm seas worldwide|squid, octopus|It gets whiter with age because of its many scratches.|Makin tua ia makin putih karena banyak bekas goresan.
Long-finned pilot whale|Globicephala melas|Paus pilot sirip panjang|cool seas worldwide|squid, fish|Families stay together for life.|Keluarganya hidup bersama seumur hidup.
Minke whale|Balaenoptera acutorostrata|Paus minke|oceans worldwide|krill, small fish|White bands on its flippers look like mittens.|Pita putih di siripnya mirip sarung tangan.
Gray whale|Eschrichtius robustus|Paus abu-abu|North Pacific|tiny crustaceans, worms|It rolls on its side to suck food from the mud.|Ia berguling miring untuk menyedot makanan dari lumpur.
Bowhead whale|Balaena mysticetus|Paus kepala busur|Arctic|krill, tiny crustaceans|It can live for more than 200 years and breaks ice with its head.|Ia bisa hidup lebih dari 200 tahun dan memecahkan es dengan kepalanya.
Fin whale|Balaenoptera physalus|Paus sirip|oceans worldwide|krill, small fish|It is the second longest animal, and its jaw is white on one side only.|Ia hewan terpanjang kedua, dan rahangnya putih hanya di satu sisi.
Green turtle|Chelonia mydas|Penyu hijau|warm seas worldwide|seagrass, algae|Its body fat is green because of the plants it eats.|Lemak tubuhnya hijau karena tumbuhan yang dimakannya.
Hawksbill turtle|Eretmochelys imbricata|Penyu sisik|warm seas worldwide|sponges, anemones, jellyfish|Its beak is pointed like a hawk's.|Paruhnya runcing seperti paruh elang.
Loggerhead turtle|Caretta caretta|Penyu tempayan|warm seas worldwide|crabs, snails, clams, jellyfish|Its big strong head can crush hard shells.|Kepalanya besar dan kuat untuk memecahkan cangkang keras.
Olive ridley turtle|Lepidochelys olivacea|Penyu lekang|warm seas worldwide|crabs, shrimp, jellyfish, algae|Thousands of mothers may come to lay eggs on one beach.|Ribuan induk bisa datang bertelur di satu pantai.
Kemp's ridley turtle|Lepidochelys kempii|Penyu Kemp|Caribbean and western Atlantic|crabs, clams, jellyfish|It is the rarest sea turtle, and it lays its eggs by day.|Ia penyu paling langka dan bertelur pada siang hari.
Flatback turtle|Natator depressus|Penyu pipih|Northern Australia|jellyfish, clams, shrimp|It lays eggs only on the beaches of Australia.|Ia hanya bertelur di pantai-pantai Australia.
Leatherback turtle|Dermochelys coriacea|Penyu belimbing|oceans worldwide|jellyfish|It is the biggest turtle, and its back feels like leather.|Ia penyu terbesar, dan punggungnya terasa seperti kulit.
Banded sea krait|Laticauda colubrina|Ular laut belang|Indo-Pacific|eels, fish|It hunts in the sea but rests and lays eggs on land.|Ia berburu di laut, tetapi beristirahat dan bertelur di darat.
Yellow-bellied sea snake|Hydrophis platurus|Ular laut perut kuning|Indo-Pacific|small fish|It lives its whole life in the open sea.|Seumur hidupnya ia tinggal di laut lepas.
Annulated sea snake|Hydrophis cyanocinctus|Ular laut cincin biru|Indo-Pacific|eels, fish|Its flat tail works like a paddle.|Ekornya yang pipih berfungsi seperti dayung.
Marine iguana|Amblyrhynchus cristatus|Iguana laut|Galápagos Islands|algae|It sneezes out the salt from the sea.|Ia bersin untuk membuang garam laut.
Saltwater crocodile|Crocodylus porosus|Buaya muara|Indo-Pacific|fish, crabs, birds, mammals|It is the biggest living reptile.|Ia reptil terbesar yang masih hidup.
Fiddler crab|Tubuca sp.|Kepiting biola|Indo-Pacific|algae, bits of food in the mud|The male waves his big claw to say hello.|Jantannya melambaikan capit besarnya untuk menyapa.
Caribbean spiny lobster|Panulirus argus|Lobster duri Karibia|Caribbean and western Atlantic|snails, clams, crabs|Many walk in a long line, one behind another.|Mereka berjalan berbaris panjang, satu di belakang yang lain.
California spiny lobster|Panulirus interruptus|Lobster duri California|Eastern Pacific|sea urchins, clams, snails|It makes a noise by rubbing its feelers, like a violin.|Ia berbunyi dengan menggesekkan sungutnya, seperti biola.
European lobster|Homarus gammarus|Lobster Eropa|Mediterranean and eastern Atlantic|crabs, clams, starfish, worms|It is blue when alive and turns red only when cooked.|Ia berwarna biru saat hidup dan baru merah setelah dimasak.
American lobster|Homarus americanus|Lobster Amerika|North Atlantic|crabs, clams, starfish, worms|One claw is for crushing and the other for cutting.|Satu capitnya untuk meremukkan, satunya untuk memotong.
Pistol shrimp|Alpheus heterochaelis|Udang pistol|Caribbean and western Atlantic|small fish, worms, shrimp|Its claw snaps so fast that it makes a loud bang.|Capitnya menjepret begitu cepat sampai berbunyi keras.
Hermit crab|Dardanus sp.|Kelomang|Indo-Pacific|algae, worms, dead animals|It moves into a bigger shell when it grows.|Ia pindah ke cangkang yang lebih besar saat tumbuh.
Horseshoe crab|Limulus polyphemus|Belangkas Atlantik|Atlantic|worms, clams|It is closer to spiders than to crabs, and its blood is blue.|Ia lebih dekat dengan laba-laba daripada kepiting, dan darahnya biru.
Peacock mantis shrimp|Odontodactylus scyllarus|Udang mantis merak|Indo-Pacific|crabs, snails, clams|Its punch is one of the fastest in the animal world.|Pukulannya termasuk yang tercepat di dunia hewan.
Sea spider|Colossendeis sp.|Laba-laba laut|cool seas worldwide|anemones, sponges, jellyfish|Its body is so small that part of its gut is in its legs.|Tubuhnya sangat kecil sehingga sebagian ususnya ada di kaki.
Atlantic blue crab|Callinectes sapidus|Rajungan biru Atlantik|Caribbean and western Atlantic|clams, fish, snails|Its back legs are paddles for swimming.|Kaki belakangnya berbentuk dayung untuk berenang.
Sally Lightfoot crab|Grapsus grapsus|Kepiting kaki lincah|Eastern Pacific|algae, dead animals|It runs over wet rocks so quickly that it seems to dance.|Ia berlari di batu basah begitu lincah seperti menari.
Red king crab|Paralithodes camtschaticus|Kepiting raja merah|North Pacific|clams, worms, starfish, sea urchins|It is a relative of hermit crabs.|Ia berkerabat dengan kelomang.
Japanese spider crab|Macrocheira kaempferi|Kepiting laba-laba Jepang|Japan|dead animals, clams, algae|With its legs stretched out it can be as wide as a car is long.|Saat kakinya terentang, lebarnya bisa sepanjang mobil.
Boxer crab|Lybia tessellata|Kepiting petinju|Indo-Pacific|food scraps, tiny crustaceans|It holds a small anemone in each claw, like boxing gloves.|Ia memegang anemon kecil di tiap capit, seperti sarung tinju.
Porcelain crab|Neopetrolisthes maculatus|Kepiting porselen|Indo-Pacific|plankton|It fans food out of the water with feathery mouth parts.|Ia menyaring makanan dari air dengan bagian mulut seperti bulu.
Ghost crab|Ocypode quadrata|Kepiting hantu|Atlantic|clams, small fish, dead animals|It is sand-coloured and runs very fast sideways.|Ia sewarna pasir dan berlari menyamping sangat cepat.
Skunk cleaner shrimp|Lysmata amboinensis|Udang pembersih|Indo-Pacific|parasites on other fish, food scraps|It dances to invite fish to be cleaned; its Latin name honours Ambon.|Ia menari untuk mengundang ikan dibersihkan; nama Latinnya berasal dari Ambon.
Peppermint shrimp|Lysmata wurdemanni|Udang permen|Caribbean and western Atlantic|anemones, food scraps, worms|Its red stripes look like peppermint candy.|Garis merahnya mirip permen.
Harlequin shrimp|Hymenocera picta|Udang harlequin|Indo-Pacific|starfish|It eats starfish and almost nothing else.|Ia makan bintang laut dan hampir tidak makan yang lain.
Giant tiger prawn|Penaeus monodon|Udang windu|Indo-Pacific|worms, small fish, clams, algae|It hides in the sand by day and comes out at night.|Siang hari ia bersembunyi di pasir dan keluar pada malam hari.
Giant isopod|Bathynomus giganteus|Isopoda raksasa|Caribbean and western Atlantic|dead animals|It is a giant cousin of the woodlouse and can go years without food.|Ia sepupu raksasa kutu kayu dan bisa bertahun-tahun tanpa makan.
Slipper lobster|Scyllarides aequinoctialis|Udang kipas|Caribbean and western Atlantic|clams|It has no claws; its flat feelers work like shovels.|Ia tidak bercapit; sungutnya yang pipih mirip sekop.
Antarctic krill|Euphausia superba|Kril Antarktika|Southern Ocean|algae, plankton|It is small, but whales, seals and penguins all live on it.|Ia kecil, tetapi menjadi makanan paus, anjing laut, dan penguin.
Common octopus|Octopus vulgaris|Gurita biasa|warm seas worldwide|crabs, clams, fish|It has three hearts and blue blood.|Ia punya tiga jantung dan darah biru.
Blue-ringed octopus|Hapalochlaena lunulata|Gurita cincin biru|Indo-Pacific|crabs, shrimp|It is tiny but very venomous, and its rings glow blue as a warning.|Ia kecil tetapi sangat berbisa, dan cincin birunya menyala sebagai peringatan.
Mimic octopus|Thaumoctopus mimicus|Gurita peniru|Southeast Asia|crabs, worms, small fish|It copies sea snakes, flatfish and lionfish; it was discovered off Sulawesi.|Ia meniru ular laut, ikan sebelah, dan lepu ayam; ditemukan di perairan Sulawesi.
Giant Pacific octopus|Enteroctopus dofleini|Gurita raksasa Pasifik|North Pacific|crabs, clams, fish|It is the biggest octopus and can solve puzzles.|Ia gurita terbesar dan bisa memecahkan teka-teki.
Dumbo octopus|Grimpoteuthis sp.|Gurita dumbo|oceans worldwide|tiny crustaceans, worms, snails|It swims by flapping fins that look like elephant ears.|Ia berenang dengan mengepakkan sirip yang mirip telinga gajah.
Vampire squid|Vampyroteuthis infernalis|Cumi-cumi vampir|oceans worldwide|dead animals, food scraps|It drinks no blood; it eats bits that drift down from above.|Ia tidak minum darah; ia makan serpihan yang jatuh dari atas.
Giant squid|Architeuthis dux|Cumi-cumi raksasa|oceans worldwide|fish, squid|Its eyes are as big as dinner plates.|Matanya sebesar piring makan.
Humboldt squid|Dosidicus gigas|Cumi-cumi Humboldt|Eastern Pacific|fish, squid, krill|It flashes red and white to talk to other squid.|Ia berkedip merah dan putih untuk berkomunikasi.
Common cuttlefish|Sepia officinalis|Sotong biasa|Mediterranean and eastern Atlantic|shrimp, crabs, small fish|It changes colour in a moment but cannot see colours itself.|Ia berganti warna dalam sekejap, tetapi ia sendiri buta warna.
Flamboyant cuttlefish|Ascarosepion pfefferi|Sotong flamboyan|Indo-Pacific|small fish, shrimp|It walks on the sea floor instead of swimming.|Ia lebih suka berjalan di dasar laut daripada berenang.
Caribbean reef squid|Sepioteuthis sepioidea|Cumi-cumi karang Karibia|Caribbean and western Atlantic|small fish, shrimp|It can shoot out of the water and glide.|Ia bisa melesat keluar air lalu melayang.
Bobtail squid|Euprymna tasmanica|Cumi-cumi ekor pendek|Australia|shrimp, tiny crustaceans|Glowing bacteria live in its body as its night light.|Bakteri menyala hidup di tubuhnya sebagai lampu malam.
Chambered nautilus|Nautilus pompilius|Nautilus berongga|Indo-Pacific|crabs, shrimp, dead animals|It has about 90 arms, and rooms in its shell help it float.|Ia punya sekitar 90 lengan, dan ruang di cangkangnya membantunya mengapung.
Scallop|Aequipecten opercularis|Kerang simping ratu|Mediterranean and eastern Atlantic|plankton|It swims by clapping its shell and has many tiny eyes.|Ia berenang dengan mengatupkan cangkang dan punya banyak mata kecil.
Spanish dancer|Hexabranchus sanguineus|Penari Spanyol|Indo-Pacific|sponges|This sea slug swims like a dancer's swirling skirt.|Siput laut ini berenang seperti rok penari yang berputar.
Blue dragon|Glaucus atlanticus|Naga biru|warm seas worldwide|man o' war|It floats upside down and steals stings from its food.|Ia mengapung terbalik dan mengambil sengat dari mangsanya.
Violet sea snail|Janthina janthina|Siput laut ungu|warm seas worldwide|man o' war, jellyfish|It hangs from a raft of bubbles and never swims.|Ia bergantung pada rakit gelembung dan tidak pernah berenang.
Sea angel|Clione limacina|Malaikat laut|cold northern seas|sea butterflies|It is a snail without a shell that flies through the water.|Ia siput tanpa cangkang yang terbang di dalam air.
Lion's mane jellyfish|Cyanea capillata|Ubur-ubur surai singa|cold northern seas|plankton, small fish, jellyfish|It is one of the longest animals; its tentacles can reach 30 metres.|Ia salah satu hewan terpanjang; tentakelnya bisa mencapai 30 meter.
Blue jellyfish|Cyanea lamarckii|Ubur-ubur biru|North Atlantic|plankton, jellyfish|It is a small blue cousin of the lion's mane jellyfish.|Ia sepupu kecil berwarna biru dari ubur-ubur surai singa.
Sea wasp|Chironex fleckeri|Tawon laut|Indo-Pacific|small fish, shrimp|It has 24 eyes and a very dangerous sting.|Ia punya 24 mata dan sengat yang sangat berbahaya.
Moon jelly|Aurelia aurita|Ubur-ubur bulan|oceans worldwide|plankton|It has no brain, no heart and no bones.|Ia tidak punya otak, jantung, maupun tulang.
Compass jellyfish|Chrysaora hysoscella|Ubur-ubur kompas|Mediterranean and eastern Atlantic|plankton, jellyfish|The brown lines on its bell look like a compass.|Garis cokelat di payungnya mirip kompas.
Pacific sea nettle|Chrysaora fuscescens|Ubur-ubur jelatang Pasifik|Eastern Pacific|plankton, small fish, jellyfish|It is named after stinging nettle plants.|Namanya diambil dari tanaman jelatang yang menyengat.
Fried egg jellyfish|Cotylorhiza tuberculata|Ubur-ubur telur ceplok|Mediterranean and eastern Atlantic|plankton|Little fish hide safely among its arms.|Ikan kecil bersembunyi dengan aman di antara lengannya.
Mauve stinger|Pelagia noctiluca|Ubur-ubur ungu|warm seas worldwide|plankton|It glows in the dark when waves shake it.|Ia menyala dalam gelap saat terguncang ombak.
Crystal jelly|Aequorea victoria|Ubur-ubur kristal|Eastern Pacific|jellyfish, plankton|Its green glow helped scientists win a Nobel Prize.|Cahaya hijaunya membantu ilmuwan meraih Hadiah Nobel.
Cannonball jellyfish|Stomolophus meleagris|Ubur-ubur bola meriam|Caribbean and western Atlantic|plankton, fish eggs|It is a strong swimmer for a jellyfish.|Ia perenang kuat untuk ukuran ubur-ubur.
Man o' war|Physalia physalis|Ubur-ubur api|warm seas worldwide|small fish, plankton|It is not one animal but many living together as a team.|Ia bukan satu hewan, tetapi banyak hewan kecil yang hidup bersama.
By-the-wind sailor|Velella velella|Pelaut angin|warm seas worldwide|plankton|A little sail on its back lets the wind push it.|Layar kecil di punggungnya membuatnya terdorong angin.
Sea gooseberry|Pleurobrachia pileus|Ubur-ubur sisir|North Atlantic|plankton|Rows of tiny combs shine like rainbows as it swims.|Barisan sisir kecilnya berkilau seperti pelangi saat berenang.
Oceanic whitetip shark|Carcharhinus longimanus|Hiu koboi|warm seas worldwide|fish, squid|Its fins are long and round, as if dipped in white paint.|Siripnya panjang dan membulat, seperti dicelup cat putih.
Grey reef shark|Carcharhinus amblyrhynchos|Hiu karang abu-abu|Indo-Pacific|fish, squid, octopus|It arches its back and swims in a wiggle to say: go away!|Ia melengkungkan punggung dan berenang meliuk untuk berkata: pergi!
Silvertip shark|Carcharhinus albimarginatus|Hiu sirip perak|Indo-Pacific|fish, rays, octopus|Every fin has a shining white edge.|Setiap siripnya punya tepi putih berkilau.
Silky shark|Carcharhinus falciformis|Hiu sutra|warm seas worldwide|fish, squid|Its skin feels smooth like silk because its scales are so tiny.|Kulitnya terasa halus seperti sutra karena sisiknya sangat kecil.
Tawny nurse shark|Nebrius ferrugineus|Hiu bisu|Indo-Pacific|octopus, crabs, fish|It sucks octopuses out of their holes.|Ia menyedot gurita keluar dari lubangnya.
Porbeagle|Lamna nasus|Hiu porbeagle|cool seas worldwide|fish, squid|It keeps its body warm in cold water and seems to play with seaweed.|Tubuhnya tetap hangat di air dingin, dan ia tampak suka bermain rumput laut.
Megamouth shark|Megachasma pelagios|Hiu mulut besar|warm seas worldwide|krill, plankton, jellyfish|Nobody knew it existed until 1976.|Tidak ada yang tahu ia ada sampai tahun 1976.
Cookiecutter shark|Isistius brasiliensis|Hiu pemotong kue|warm seas worldwide|squid, fish|It bites round pieces out of big animals, like a cookie cutter.|Ia menggigit potongan bundar dari hewan besar, seperti cetakan kue.
Horn shark|Heterodontus francisci|Hiu tanduk|Eastern Pacific|sea urchins, crabs|Eating purple sea urchins can stain its teeth purple.|Makan bulu babi ungu bisa membuat giginya ikut ungu.
Whitespotted bamboo shark|Chiloscyllium plagiosum|Hiu bambu bintik putih|Indo-Pacific|small fish, shrimp, crabs|It lays eggs in flat, leathery cases.|Ia bertelur dalam kantong pipih yang liat seperti kulit.
Small-spotted catshark|Scyliorhinus canicula|Hiu kucing berbintik|Mediterranean and eastern Atlantic|crabs, worms, small fish|When afraid it curls up like a doughnut.|Saat takut ia melingkar seperti donat.
Reef manta ray|Mobula alfredi|Pari manta karang|Indo-Pacific|plankton|The spots on its belly are different on every manta, like a fingerprint.|Bintik di perutnya berbeda pada setiap manta, seperti sidik jari.
Common eagle ray|Myliobatis aquila|Pari elang biasa|Mediterranean and eastern Atlantic|clams, crabs, snails|Its flat teeth fit together like floor tiles.|Gigi datarnya tersusun rapat seperti ubin lantai.
Cowtail stingray|Pastinachus ater|Pari ekor sapi|Indo-Pacific|worms, clams, crabs|The end of its tail looks like a waving flag.|Ujung ekornya mirip bendera yang berkibar.
Round stingray|Urobatis halleri|Pari bundar|Eastern Pacific|worms, crabs, clams|It is as round as a plate.|Bentuknya bundar seperti piring.
Undulate ray|Raja undulata|Pari bergelombang|Mediterranean and eastern Atlantic|crabs, shrimp, small fish|Its wavy pattern looks like someone drew on it.|Pola bergelombangnya seperti habis digambari.
Bottlenose wedgefish|Rhynchobatus australiae|Pari kekeh|Indo-Pacific|crabs, clams, small fish|It is a ray that swims like a shark, and it needs our protection.|Ia pari yang berenang seperti hiu, dan perlu kita lindungi.
Striped dolphin|Stenella coeruleoalba|Lumba-lumba garis|warm seas worldwide|fish, squid|It can leap as high as a two-storey house.|Ia bisa melompat setinggi rumah dua lantai.
Atlantic spotted dolphin|Stenella frontalis|Lumba-lumba totol Atlantik|Atlantic|fish, squid|Babies have no spots; more appear every year.|Anaknya tidak berbintik; bintiknya bertambah setiap tahun.
Pacific white-sided dolphin|Aethalodelphis obliquidens|Lumba-lumba sisi putih Pasifik|North Pacific|small fish, squid|It loves to somersault out of the water.|Ia suka berjungkir balik keluar dari air.
Commerson's dolphin|Cephalorhynchus commersonii|Lumba-lumba Commerson|South America|small fish, squid, shrimp|It is one of the smallest dolphins and often swims upside down.|Ia salah satu lumba-lumba terkecil dan sering berenang terbalik.
Hourglass dolphin|Cephalorhynchus cruciger|Lumba-lumba jam pasir|Southern Ocean|small fish, squid|It lives near the ice and is seen by only a few people.|Ia hidup di dekat es dan jarang dilihat orang.
Harbour porpoise|Phocoena phocoena|Pesut pelabuhan|cold northern seas|small fish, squid|It has to eat almost all day long to stay warm.|Ia harus makan hampir sepanjang hari agar tetap hangat.
Dall's porpoise|Phocoenoides dalli|Pesut Dall|North Pacific|small fish, squid|It swims so fast that it throws up a tail of spray.|Ia berenang sangat cepat sampai air menyembur di belakangnya.
Irrawaddy dolphin|Orcaella brevirostris|Pesut|Southeast Asia|fish, shrimp, squid|A famous family lives in the Mahakam River in Kalimantan.|Salah satu kelompoknya yang terkenal hidup di Sungai Mahakam, Kalimantan.
Indo-Pacific humpback dolphin|Sousa chinensis|Lumba-lumba bungkuk|Indo-Pacific|fish, squid|Babies are dark grey, and some grown-ups turn pink.|Anaknya abu-abu tua, dan sebagian yang dewasa menjadi merah muda.
False killer whale|Pseudorca crassidens|Paus pembunuh palsu|warm seas worldwide|fish, squid|It is a dolphin that shares its food with friends.|Ia lumba-lumba yang suka berbagi makanan dengan temannya.
Melon-headed whale|Peponocephala electra|Paus kepala melon|warm seas worldwide|squid, fish|Its white lips look as if it drank milk.|Bibir putihnya seperti habis minum susu.
Pygmy sperm whale|Kogia breviceps|Paus sperma kerdil|warm seas worldwide|squid, shrimp, fish|When scared it lets out a dark red cloud to hide in.|Saat takut ia mengeluarkan awan merah tua untuk bersembunyi.
Southern right whale|Eubalaena australis|Paus sikat selatan|Southern Ocean|krill, tiny crustaceans|It lifts its tail into the wind like a sail.|Ia mengangkat ekornya ke arah angin seperti layar.
Sei whale|Balaenoptera borealis|Paus sei|oceans worldwide|tiny crustaceans, krill, small fish|It is one of the fastest whales.|Ia salah satu paus tercepat.
Bryde's whale|Balaenoptera edeni|Paus Bryde|warm seas worldwide|small fish, krill, squid|It has three ridges on its head and stays in warm water all year.|Ada tiga garis menonjol di kepalanya, dan ia tinggal di laut hangat sepanjang tahun.
Omura's whale|Balaenoptera omurai|Paus Omura|Indo-Pacific|krill, small fish|It got its own name only in 2003, and it lives in Indonesia too.|Ia baru diberi nama sendiri pada tahun 2003, dan juga hidup di Indonesia.
Weddell seal|Leptonychotes weddellii|Anjing laut Weddell|Antarctica|fish, squid, octopus|It scrapes the ice with its teeth to keep its breathing hole open.|Ia mengikis es dengan giginya agar lubang napasnya tetap terbuka.
Harp seal|Pagophilus groenlandicus|Anjing laut harpa|Arctic|fish, tiny crustaceans|Its babies have fluffy white fur.|Anaknya berbulu putih lembut.
Ringed seal|Pusa hispida|Anjing laut cincin|Arctic|fish, tiny crustaceans|The mother digs a snow cave to keep her baby warm.|Induknya menggali gua salju agar anaknya hangat.
Hawaiian monk seal|Neomonachus schauinslandi|Anjing laut biarawan Hawaii|Hawaii|fish, octopus, squid, crabs|It is a seal that lives on warm beaches, and it is very rare.|Ia anjing laut yang hidup di pantai hangat, dan sangat langka.
Southern elephant seal|Mirounga leonina|Anjing laut gajah selatan|Southern Ocean|squid, fish|It is the biggest seal, and males have a nose like a short trunk.|Ia anjing laut terbesar, dan jantannya punya hidung mirip belalai pendek.
Ribbon seal|Histriophoca fasciata|Anjing laut pita|North Pacific|fish, squid|Its white bands look like ribbons tied around it.|Pita putihnya seperti diikatkan di tubuhnya.
King penguin|Aptenodytes patagonicus|Penguin raja|Southern Ocean|fish, squid|Its fluffy brown chicks look so different that explorers thought they were another bird.|Anaknya yang cokelat berbulu tebal dulu dikira jenis burung lain.
Gentoo penguin|Pygoscelis papua|Penguin gentoo|Antarctica|krill, fish|It is the fastest swimming penguin.|Ia penguin dengan renang tercepat.
Chinstrap penguin|Pygoscelis antarcticus|Penguin tali dagu|Antarctica|krill, fish|The black line under its chin looks like a helmet strap.|Garis hitam di dagunya mirip tali helm.
Southern rockhopper penguin|Eudyptes chrysocome|Penguin pelompat batu|South America|krill, squid, small fish|It hops from rock to rock with both feet together.|Ia melompat dari batu ke batu dengan kedua kaki bersamaan.
Little penguin|Eudyptula minor|Penguin kecil|Australia and New Zealand|small fish, squid|It is the smallest penguin, and its feathers are blue.|Ia penguin terkecil, dan bulunya biru.
African penguin|Spheniscus demersus|Penguin Afrika|Southern Africa|small fish, squid|It brays like a donkey.|Suaranya mirip ringkikan keledai.
Galápagos penguin|Spheniscus mendiculus|Penguin Galápagos|Galápagos Islands|small fish|It is the only penguin that lives at the equator.|Ia satu-satunya penguin yang hidup di garis khatulistiwa.
Olive sea snake|Aipysurus laevis|Ular laut zaitun|Northern Australia|fish, fish eggs, shrimp|It can feel light with the skin of its tail.|Ia bisa merasakan cahaya dengan kulit ekornya.
Turtle-headed sea snake|Emydocephalus annulatus|Ular laut kepala penyu|Northern Australia|fish eggs|It eats only fish eggs, which it scrapes off the coral.|Ia hanya makan telur ikan yang dikikisnya dari karang.
Spine-bellied sea snake|Hydrophis curtus|Ular laut perut berduri|Indo-Pacific|fish|It must come up for air, but it can stay under for a long time.|Ia harus naik untuk bernapas, tetapi tahan lama di dalam air.
Clark's anemonefish|Amphiprion clarkii|Ikan badut Clark|Indo-Pacific|plankton, algae|It can make friends with more kinds of anemones than any other clownfish.|Ia bisa berteman dengan lebih banyak jenis anemon daripada ikan badut lain.
Saddleback clownfish|Amphiprion polymnus|Ikan badut pelana|Western Pacific|plankton, algae|It drags shells and coconuts to its anemone to lay eggs on.|Ia menyeret cangkang dan tempurung kelapa ke anemonnya sebagai tempat bertelur.
Orangeband surgeonfish|Acanthurus olivaceus|Botana pita oranye|Western Pacific|algae|Young ones are all yellow, so they look like another fish.|Anaknya kuning polos sehingga tampak seperti ikan lain.
Lined surgeonfish|Acanthurus lineatus|Botana kasur|Indo-Pacific|algae|It guards its own little garden of algae.|Ia menjaga kebun alga kecilnya sendiri.
Sohal surgeonfish|Acanthurus sohal|Botana sohal|Red Sea|algae|The orange spine by its tail is as sharp as a blade.|Duri oranye di dekat ekornya setajam pisau.
Stoplight parrotfish|Sparisoma viride|Ikan kakatua lampu merah|Caribbean and western Atlantic|algae|It can change from a red-brown female into a green male.|Ia bisa berubah dari betina merah kecokelatan menjadi jantan hijau.
Green humphead parrotfish|Bolbometopon muricatum|Ikan kakatua benjol|Indo-Pacific|corals, algae|It is the biggest parrotfish, and it makes lots of white sand.|Ia ikan kakatua terbesar, dan ia membuat banyak pasir putih.
Bluecheek butterflyfish|Chaetodon semilarvatus|Kepe-kepe pipi biru|Red Sea|corals|It is almost always seen with its partner.|Ia hampir selalu terlihat bersama pasangannya.
Foureye butterflyfish|Chaetodon capistratus|Kepe-kepe empat mata|Caribbean and western Atlantic|corals, worms|It has a false eye near its tail, so hunters bite the wrong end.|Ada mata palsu di dekat ekornya sehingga pemangsa salah gigit.
Bluering angelfish|Pomacanthus annularis|Ikan bidadari cincin biru|Indo-Pacific|sponges, sea squirts|It wears a blue ring behind its head.|Ada cincin biru di belakang kepalanya.
Blueface angelfish|Pomacanthus xanthometopon|Ikan bidadari muka biru|Indo-Pacific|sponges, algae, sea squirts|Its yellow mask looks like sunglasses.|Topeng kuningnya mirip kacamata.
Lemonpeel angelfish|Centropyge flavissima|Ikan bidadari kulit lemon|Western Pacific|algae|It is as yellow as a lemon, with blue rings around its eyes.|Warnanya sekuning lemon, dengan lingkaran biru di matanya.
Titan triggerfish|Balistoides viridescens|Triger titan|Indo-Pacific|sea urchins, crabs, clams, corals|It guards its nest so bravely that it chases divers.|Ia menjaga sarangnya dengan berani sampai mengejar penyelam.
Whitespotted boxfish|Ostracion meleagris|Buntal kotak bintik putih|Indo-Pacific|sponges, algae, worms|Males are blue and orange; females are black with white spots.|Jantannya biru dan oranye; betinanya hitam berbintik putih.
Bluehead wrasse|Thalassoma bifasciatum|Keling kepala biru|Caribbean and western Atlantic|plankton, tiny crustaceans, parasites on other fish|If the blue-headed boss is gone, the biggest female can become the new one.|Jika pemimpin berkepala biru pergi, betina terbesar bisa menggantikannya.
Yellowtail coris|Coris gaimard|Keling ekor kuning|Indo-Pacific|snails, crabs, clams|Babies are bright orange with white spots.|Anaknya oranye cerah dengan bintik putih.
Potato grouper|Epinephelus tukula|Kerapu kentang|Indo-Pacific|fish, rays, crabs|Its dark spots are shaped like potatoes.|Bintik gelapnya berbentuk seperti kentang.
Peacock grouper|Cephalopholis argus|Kerapu merak|Indo-Pacific|fish, crabs|It sometimes hunts together with an octopus.|Kadang ia berburu bersama gurita.
Blackspotted puffer|Arothron nigropunctatus|Buntal muka anjing|Indo-Pacific|corals, sponges, crabs|Its face looks like a puppy, and it puffs up like a balloon.|Mukanya mirip anak anjing, dan ia bisa menggembung seperti balon.
Valentini puffer|Canthigaster valentini|Buntal Valentini|Indo-Pacific|algae, worms, snails|It is poisonous, and a harmless filefish copies its look to stay safe.|Ia beracun, dan ikan lain yang tidak beracun meniru rupanya agar aman.
Orange-spotted filefish|Oxymonacanthus longirostris|Ikan pakol bintik oranye|Indo-Pacific|corals|It even smells like the coral it eats, so hunters cannot find it.|Baunya pun seperti karang yang dimakannya, jadi pemangsa sulit menemukannya.
Blackbar soldierfish|Myripristis jacobus|Ikan prajurit garis hitam|Caribbean and western Atlantic|plankton, shrimp|It hides in caves by day and makes clicking sounds.|Siang hari ia bersembunyi di gua dan mengeluarkan bunyi klik.
Yellowfin goatfish|Mulloidichthys vanicolensis|Biji nangka sirip kuning|Indo-Pacific|worms, tiny crustaceans|It tastes the sand with the two whiskers on its chin.|Ia mencicipi pasir dengan dua sungut di dagunya.
Bluespotted cornetfish|Fistularia commersonii|Ikan terompet cornet|Indo-Pacific|small fish, squid|It is so thin that small fish do not see it coming.|Tubuhnya sangat tipis sehingga ikan kecil tidak melihatnya datang.
Coral shrimpfish|Aeoliscus strigatus|Ikan piso-piso|Indo-Pacific|tiny crustaceans|It swims with its head down and hides among sea urchin spines.|Ia berenang dengan kepala di bawah dan bersembunyi di antara duri bulu babi.
Neon goby|Elacatinus oceanops|Gobi neon|Caribbean and western Atlantic|parasites on other fish|This tiny cleaner works right on the face of big fish.|Si pembersih mungil ini bekerja di muka ikan-ikan besar.
Purple firefish|Nemateleotris decora|Gobi api ungu|Indo-Pacific|plankton|It dives into its hole the moment it is scared.|Ia langsung menyelam ke lubangnya begitu merasa takut.
Yellow-and-blueback fusilier|Caesio teres|Ekor kuning|Indo-Pacific|plankton|Large schools stream past the reef like a yellow and blue river.|Kawanan besarnya mengalir di depan terumbu seperti sungai kuning biru.
Longfin batfish|Platax teira|Ikan platax|Indo-Pacific|algae, plankton, jellyfish|Babies float on their side and look like a dead leaf.|Anaknya mengapung miring dan mirip daun kering.
Emperor red snapper|Lutjanus sebae|Kakap merah kaisar|Indo-Pacific|fish, crabs, squid|Babies hide among the spines of sea urchins.|Anaknya bersembunyi di antara duri bulu babi.
Barramundi|Lates calcarifer|Kakap putih|Indo-Pacific|fish, shrimp, crabs|Most are born male and become female when they are older.|Kebanyakan lahir jantan lalu menjadi betina saat lebih tua.
Peacock flounder|Bothus lunatus|Ikan sebelah merak|Caribbean and western Atlantic|small fish, crabs, shrimp|It can change its colours to match the sea floor in seconds.|Ia bisa mengubah warnanya mengikuti dasar laut dalam hitungan detik.
Dogtooth tuna|Gymnosarda unicolor|Tuna gigi anjing|Indo-Pacific|fish, squid|It has big pointed teeth, unlike most tunas.|Giginya besar dan runcing, tidak seperti kebanyakan tuna.
Bigeye tuna|Thunnus obesus|Tuna mata besar|warm seas worldwide|fish, squid|Its big eyes help it hunt deep down where it is dim.|Mata besarnya membantunya berburu di laut dalam yang redup.
Narrow-barred Spanish mackerel|Scomberomorus commerson|Ikan tenggiri|Indo-Pacific|small fish, squid, shrimp|This is the real tenggiri, loved in pempek and fish crackers.|Inilah tenggiri asli yang dipakai untuk pempek dan kerupuk ikan.
Golden trevally|Gnathanodon speciosus|Kuwe emas|Indo-Pacific|shrimp, crabs, small fish|Golden babies swim along with sharks and big groupers.|Anaknya yang keemasan berenang bersama hiu dan kerapu besar.
Bigeye trevally|Caranx sexfasciatus|Kuwe mata besar|Indo-Pacific|fish, squid, shrimp|Huge schools turn round and round like a silver tornado.|Kawanan besarnya berputar-putar seperti tornado perak.
Cobia|Rachycentron canadum|Ikan gabus laut|warm seas worldwide|crabs, squid, fish|It follows big rays and looks a bit like a shark.|Ia suka mengikuti pari besar dan agak mirip hiu.
Yellowtail amberjack|Seriola lalandi|Amberjack ekor kuning|cool seas worldwide|small fish, squid|It races through the water in fast, strong groups.|Ia melaju di air dalam kelompok yang cepat dan kuat.
Lookdown|Selene vomer|Ikan lookdown|Atlantic|shrimp, crabs, small fish, worms|Seen from the front it is so thin that it almost disappears.|Dilihat dari depan ia begitu tipis sampai hampir menghilang.
Roosterfish|Nematistius pectoralis|Ikan ayam jago|Eastern Pacific|small fish|It raises its tall fin like the comb of a rooster.|Ia menegakkan sirip tingginya seperti jengger ayam jago.
Shortbill spearfish|Tetrapturus angustirostris|Ikan tombak paruh pendek|Indo-Pacific|fish, squid|It is a cousin of the marlin with a much shorter spear.|Ia sepupu marlin dengan tombak yang jauh lebih pendek.
Haddock|Melanogrammus aeglefinus|Ikan haddock|North Atlantic|worms, clams, brittle stars|Males make knocking and humming sounds to call females.|Jantannya mengeluarkan bunyi ketukan dan dengungan untuk memanggil betina.
Atlantic wolffish|Anarhichas lupus|Ikan serigala Atlantik|North Atlantic|sea urchins, crabs, clams, snails|Its blood has a natural antifreeze, and new teeth replace the worn ones.|Darahnya punya zat antibeku alami, dan gigi barunya mengganti yang aus.
Blackfin icefish|Chaenocephalus aceratus|Ikan es sirip hitam|Antarctica|fish, krill|Its blood is clear instead of red.|Darahnya bening, bukan merah.
Stoplight loosejaw|Malacosteus niger|Ikan rahang lepas|oceans worldwide|tiny crustaceans, fish, shrimp|It shines a red light that most deep-sea animals cannot see.|Ia menyalakan lampu merah yang tidak bisa dilihat kebanyakan hewan laut dalam.
Atlantic footballfish|Himantolophus groenlandicus|Ikan bola Atlantik|Atlantic|fish, squid|The female is as round as a ball, and the male is tiny.|Betinanya bulat seperti bola, dan jantannya sangat kecil.
Orange roughy|Hoplostethus atlanticus|Ikan roughy oranye|oceans worldwide|fish, shrimp, squid|It can live for more than 200 years.|Ia bisa hidup lebih dari 200 tahun.
Telescopefish|Gigantura chuni|Ikan teleskop|warm seas worldwide|fish|Its eyes point forward like binoculars.|Matanya menghadap ke depan seperti teropong.
Pacific spookfish|Rhinochimaera pacifica|Ikan hantu Pasifik|Western Pacific|crabs, shrimp, worms|Its long nose can sense tiny bits of electricity from its food.|Hidung panjangnya bisa merasakan listrik lemah dari makanannya.
Garrick's bristlemouth|Cyclothone braueri|Ikan mulut sikat Garrick|oceans worldwide|tiny crustaceans|Its group of fish is the most common on Earth, but people almost never see them.|Kelompok ikannya paling banyak di Bumi, tetapi hampir tidak pernah terlihat orang.
Thorny seahorse|Hippocampus histrix|Kuda laut berduri|Indo-Pacific|tiny crustaceans|Its thorns make it hard to swallow.|Durinya membuatnya sulit ditelan.
Dwarf seahorse|Hippocampus zosterae|Kuda laut mini|Caribbean and western Atlantic|tiny crustaceans|It is one of the slowest fish in the world.|Ia salah satu ikan paling lambat di dunia.
Bluestripe pipefish|Doryrhamphus excisus|Ikan pipa garis biru|Indo-Pacific|tiny crustaceans, parasites on other fish|It sometimes works as a cleaner for bigger fish.|Kadang ia bekerja sebagai pembersih bagi ikan yang lebih besar.
Robust ghost pipefish|Solenostomus cyanopterus|Ikan pipa hantu lamun|Indo-Pacific|tiny crustaceans|It looks exactly like a blade of seagrass.|Ia sangat mirip sehelai daun lamun.
Coconut octopus|Amphioctopus marginatus|Gurita kelapa|Indo-Pacific|crabs, clams, shrimp|It carries coconut shells and hides inside them; divers filmed this in Indonesia.|Ia membawa tempurung kelapa lalu bersembunyi di dalamnya; ini direkam di Indonesia.
Wunderpus|Wunderpus photogenicus|Gurita wunderpus|Southeast Asia|crabs, small fish|The white marks on its head are different on every animal.|Tanda putih di kepalanya berbeda pada setiap ekor.
Day octopus|Octopus cyanea|Gurita siang|Indo-Pacific|crabs, clams, fish|Most octopuses hunt at night, but this one hunts by day.|Kebanyakan gurita berburu di malam hari, tetapi yang ini berburu siang hari.
Bigfin reef squid|Sepioteuthis lessoniana|Cumi-cumi sirip besar|Indo-Pacific|small fish, shrimp|It is one of the fastest growing animals in the sea.|Ia salah satu hewan laut yang paling cepat tumbuh.
Pharaoh cuttlefish|Acanthosepion pharaonis|Sotong firaun|Indo-Pacific|crabs, small fish, shrimp|It can hold its arms to look like a hermit crab.|Ia bisa mengatur lengannya agar mirip kelomang.
Giant cuttlefish|Ascarosepion apama|Sotong raksasa|Australia|crabs, fish|It is the biggest cuttlefish, and males flash colours to impress.|Ia sotong terbesar, dan jantannya memamerkan warna yang berkedip.
Firefly squid|Watasenia scintillans|Cumi-cumi kunang-kunang|Japan|tiny crustaceans, small fish|In spring it makes the sea in Toyama Bay glow blue.|Pada musim semi ia membuat laut di Teluk Toyama menyala biru.
Strawberry squid|Histioteuthis heteropsis|Cumi-cumi stroberi|Eastern Pacific|shrimp, fish, squid|One eye is big and looks up; the other is small and looks down.|Satu matanya besar melihat ke atas; satunya kecil melihat ke bawah.
Colossal squid|Mesonychoteuthis hamiltoni|Cumi-cumi kolosal|Southern Ocean|fish, squid|It is the heaviest animal without a backbone.|Ia hewan terberat yang tidak bertulang belakang.
Cockatoo squid|Galiteuthis phyllura|Cumi-cumi kaca|North Pacific|plankton, small fish|It is see-through like glass.|Tubuhnya tembus pandang seperti kaca.
Greater argonaut|Argonauta argo|Argonaut besar|warm seas worldwide|small fish, jellyfish, tiny crustaceans|The mother makes a thin shell with her arms to carry her eggs.|Induknya membuat cangkang tipis dengan lengannya untuk membawa telur.
Mud crab|Scylla serrata|Kepiting bakau|Indo-Pacific|clams, snails, fish|It digs a deep home in the mud among mangrove roots.|Ia menggali rumah yang dalam di lumpur di antara akar bakau.
Flower crab|Portunus pelagicus|Rajungan|Indo-Pacific|clams, small fish, worms|Males are blue, and females are brownish green.|Jantannya biru, sedangkan betinanya hijau kecokelatan.
Dungeness crab|Metacarcinus magister|Kepiting Dungeness|Eastern Pacific|clams, shrimp, small fish|It buries itself in the sand with only its eyes out.|Ia mengubur diri di pasir dan hanya matanya yang tampak.
Snow crab|Chionoecetes opilio|Kepiting salju|cold northern seas|clams, worms, brittle stars|Its long legs help it walk over soft mud in icy water.|Kaki panjangnya membantu berjalan di lumpur lembut di air yang sangat dingin.
Yellowline arrow crab|Stenorhynchus seticornis|Kepiting panah|Caribbean and western Atlantic|worms, food scraps|It has a head like an arrow and legs like a spider.|Kepalanya seperti anak panah dan kakinya seperti laba-laba.
Light-blue soldier crab|Mictyris longicarpus|Kepiting prajurit biru|Australia|bits of food in the mud|It walks forwards, not sideways, in big armies.|Ia berjalan maju, bukan menyamping, dalam pasukan besar.
European green crab|Carcinus maenas|Kepiting hijau Eropa|Mediterranean and eastern Atlantic|clams, snails, worms|It has travelled by ship to many parts of the world.|Ia ikut kapal sampai ke banyak bagian dunia.
Banded coral shrimp|Stenopus hispidus|Udang boxer|warm seas worldwide|parasites on other fish, food scraps|It waves its long white feelers to say: cleaning station open!|Ia melambaikan sungut putih panjangnya untuk berkata: tempat cuci buka!
Squat shrimp|Thor amboinensis|Udang penari|warm seas worldwide|food scraps, plankton|It lifts its tail and wiggles as if it is dancing; it is named after Ambon.|Ia mengangkat ekor dan bergoyang seperti menari; namanya berasal dari Ambon.
Emperor shrimp|Zenopontonia rex|Udang kaisar|Indo-Pacific|food scraps, algae|It rides on sea cucumbers and sea slugs like a tiny taxi passenger.|Ia menumpang teripang dan siput laut seperti penumpang taksi mungil.
Barrel jellyfish|Rhizostoma pulmo|Ubur-ubur tong|Mediterranean and eastern Atlantic|plankton|It can grow as big as a dustbin lid.|Ia bisa tumbuh sebesar tutup tong sampah.
White-spotted jellyfish|Phyllorhiza punctata|Ubur-ubur bintik putih|Indo-Pacific|plankton, fish eggs|It filters a whole swimming pool of water in a few days.|Dalam beberapa hari ia menyaring air sebanyak satu kolam renang.
Blue blubber jelly|Catostylus mosaicus|Ubur-ubur biru gendut|Australia|plankton|It swims in big groups near river mouths.|Ia berenang berkelompok besar di dekat muara sungai.
Black sea nettle|Chrysaora achlyos|Ubur-ubur jelatang hitam|Eastern Pacific|plankton, jellyfish|It got its scientific name only in 1997.|Ia baru mendapat nama ilmiah pada tahun 1997.
Purple-striped jelly|Chrysaora colorata|Ubur-ubur garis ungu|Eastern Pacific|plankton, jellyfish|Young crabs ride along inside its bell.|Kepiting muda menumpang di dalam payungnya.
Flower hat jelly|Olindias formosus|Ubur-ubur topi bunga|Japan|small fish|Its curly arms have bright pink tips.|Lengan keritingnya punya ujung merah muda cerah.
Helmet jelly|Periphylla periphylla|Ubur-ubur helm|oceans worldwide|tiny crustaceans|Light hurts it, so it stays in the dark deep sea.|Cahaya membahayakannya, jadi ia tinggal di laut dalam yang gelap.
Nomura's jellyfish|Nemopilema nomurai|Ubur-ubur Nomura|East Asia|plankton|It can be bigger than a grown-up person.|Ia bisa lebih besar daripada orang dewasa.
Warty comb jelly|Mnemiopsis leidyi|Ubur-ubur sisir berkutil|Caribbean and western Atlantic|plankton, fish eggs|It has no sting, and it glows when touched.|Ia tidak menyengat, dan menyala saat disentuh.
Cigar comb jelly|Beroe forskalii|Ubur-ubur sisir cerutu|warm seas worldwide|jellyfish|It opens its huge mouth and swallows other comb jellies whole.|Ia membuka mulut besarnya dan menelan ubur-ubur sisir lain bulat-bulat.
Rainbow trout|Oncorhynchus mykiss|Trout pelangi|North America|insects, small fish|A pink stripe runs along its side like a ribbon.|Ada garis merah muda di sisinya, seperti pita.
Brown trout|Salmo trutta|Trout cokelat|Europe|insects, small fish, snails|It hides under stones by day and hunts at dusk.|Siang hari ia bersembunyi di bawah batu dan berburu saat senja.
Brook trout|Salvelinus fontinalis|Trout sungai kecil|North America|insects, small fish, worms|In autumn the male's belly turns bright orange.|Pada musim gugur perut jantannya menjadi oranye terang.
Golden trout|Oncorhynchus aguabonita|Trout emas|North America|insects, tiny crustaceans|It comes from high mountain streams in California.|Ia berasal dari sungai pegunungan tinggi di California.
Cutthroat trout|Oncorhynchus clarkii|Trout leher merah|North America|insects, small fish|It is named after the red line under its chin.|Namanya berasal dari garis merah di bawah dagunya.
Bull trout|Salvelinus confluentus|Trout banteng|North America|fish, insects|It can only live in very cold and very clean water.|Ia hanya bisa hidup di air yang sangat dingin dan sangat bersih.
Marble trout|Salmo marmoratus|Trout marmer|Europe|fish, insects|Its skin has a pattern like marble stone.|Kulitnya berpola seperti batu marmer.
Cherry salmon|Oncorhynchus masou|Salmon ceri|Japan|insects, small fish|In Japan it returns to the rivers when the cherry trees bloom.|Di Jepang ia kembali ke sungai saat bunga sakura mekar.
European grayling|Thymallus thymallus|Grayling Eropa|Europe|insects, tiny crustaceans|It raises its big fin like a sail.|Ia menegakkan sirip besarnya seperti layar.
Huchen|Hucho hucho|Salmon Donau|Europe|fish|It is one of the biggest salmon and lives in the Danube and its side rivers.|Ia salah satu salmon terbesar dan hidup di Sungai Donau dan anak-anak sungainya.
Sockeye salmon|Oncorhynchus nerka|Salmon merah|North Pacific|plankton, small fish|It is silver in the sea and turns red when it swims home to lay eggs.|Di laut warnanya perak, lalu menjadi merah saat pulang ke sungai untuk bertelur.
Mountain whitefish|Prosopium williamsoni|Ikan putih gunung|North America|insect larvae, insects|It picks food from the stones with its small mouth.|Ia memunguti makanan dari batu dengan mulut kecilnya.
European bullhead|Cottus gobio|Ikan kepala besar Eropa|Europe|insect larvae, tiny crustaceans|The father guards the eggs under a stone.|Sang ayah menjaga telur di bawah batu.
Stone loach|Barbatula barbatula|Uceng batu|Europe|insect larvae, tiny crustaceans|It finds food in the dark with its six whiskers.|Ia mencari makan dalam gelap dengan enam sungutnya.
Eurasian minnow|Phoxinus phoxinus|Ikan minnow Eurasia|Europe|insects, algae|When one is hurt, its skin gives off a smell that warns the others.|Saat satu terluka, kulitnya mengeluarkan bau yang memperingatkan teman-temannya.
Gudgeon|Gobio gobio|Ikan gudgeon|Europe|insect larvae, worms, snails|It makes little squeaking sounds to talk with others.|Ia mengeluarkan bunyi cicit kecil untuk berbicara dengan temannya.
Common nase|Chondrostoma nasus|Ikan hidung|Europe|algae|It scrapes algae off the stones with its hard lower lip.|Ia mengikis alga dari batu dengan bibir bawahnya yang keras.
Common barbel|Barbus barbus|Ikan barbel|Europe|insect larvae, worms, snails|Its body is made to stay on the bottom in fast water.|Tubuhnya cocok untuk tetap di dasar saat air mengalir deras.
Golden mahseer|Tor putitora|Mahseer emas|Himalayas|fish, algae, insects|It is so big and strong that people call it the tiger of the river.|Ia begitu besar dan kuat sampai dijuluki harimau sungai.
Soro brook carp|Neolissochilus soro|Ikan batak|Southeast Asia|fruit, insects, algae|In Kuningan it is called ikan dewa, the fish of the gods, and nobody harms it there.|Di Kuningan ia disebut ikan dewa, dan di sana tidak ada yang mengganggunya.
Rainbow darter|Etheostoma caeruleum|Darter pelangi|North America|insect larvae, tiny crustaceans|It has no air bladder to float, so it hops along the bottom.|Ia tidak punya gelembung renang untuk mengapung, jadi ia melompat-lompat di dasar.
European brook lamprey|Lampetra planeri|Lamprey sungai kecil|Europe|algae, bits of food in the mud|It has a round mouth without a jaw, and grown-ups do not eat at all.|Mulutnya bulat tanpa rahang, dan yang dewasa tidak makan sama sekali.
European eel|Anguilla anguilla|Sidat Eropa|Europe|worms, fish, insects, snails|It swims thousands of kilometres to the Sargasso Sea to lay its eggs.|Ia berenang ribuan kilometer ke Laut Sargasso untuk bertelur.
Hellbender|Cryptobranchus alleganiensis|Salamander hellbender|North America|crayfish, small fish|It breathes through the wrinkly skin on its sides.|Ia bernapas lewat kulit keriput di sisi tubuhnya.
Japanese giant salamander|Andrias japonicus|Salamander raksasa Jepang|Japan|fish, crabs, insects|It is one of the biggest salamanders in the world.|Ia salah satu salamander terbesar di dunia.
Alpine newt|Mesotriton alpestris|Kadal air Alpen|Europe|insect larvae, worms, tiny crustaceans|Its orange belly warns hunters that it tastes bad.|Perut oranyenya memperingatkan pemangsa bahwa rasanya tidak enak.
Coastal tailed frog|Ascaphus truei|Katak berekor|North America|insects|Its tadpoles hold on to the rocks with a sucker mouth.|Kecebongnya menempel di batu dengan mulut pengisap.
White-throated dipper|Cinclus cinclus|Burung dipper|Europe|insect larvae, small fish, tiny crustaceans|It is a small songbird that dives and walks on the stream bed.|Ia burung kecil penyanyi yang menyelam dan berjalan di dasar sungai.
Torrent duck|Merganetta armata|Bebek jeram|Andes mountains|insect larvae|Even its chicks swim in wild white water.|Anaknya pun sudah berenang di jeram yang deras.
Water shrew|Neomys fodiens|Celurut air|Europe|insect larvae, small fish, snails|Air bubbles in its fur make it look silver under water.|Gelembung udara di bulunya membuatnya tampak perak di dalam air.
Eurasian otter|Lutra lutra|Berang-berang Eurasia|Europe and Asia|fish, frogs, crayfish|It closes its ears and nose when it dives.|Ia menutup telinga dan hidungnya saat menyelam.
North American beaver|Castor canadensis|Berang-berang Amerika|North America|tree bark, leaves, water plants|It builds dams from branches and slaps its tail to warn the family.|Ia membuat bendungan dari ranting dan memukulkan ekornya untuk memperingatkan keluarga.
Freshwater shrimp|Gammarus pulex|Udang sungai kecil|Europe|leaves, food scraps|It eats fallen leaves and helps keep the stream clean.|Ia memakan daun yang jatuh dan membantu menjaga sungai tetap bersih.
Golden-ringed dragonfly nymph|Cordulegaster boltonii|Nimfa capung cincin emas|Europe|insect larvae, small fish|It lives in the water for years before it flies.|Ia hidup di air selama bertahun-tahun sebelum bisa terbang.
Mayfly nymph|Ephemera danica|Nimfa lalat sehari|Europe|algae, bits of food in the mud|After growing in the water, it flies for only a few days.|Setelah besar di dalam air, ia hanya terbang beberapa hari.
Reticulated hillstream loach|Sewellia lineolata|Uceng jeram|Vietnam|algae, tiny crustaceans|Its fins work like a suction cup, so fast water cannot wash it away.|Siripnya bekerja seperti pengisap, jadi ia tidak hanyut oleh arus deras.
Platypus|Ornithorhynchus anatinus|Platipus|Australia|insect larvae, crayfish, worms|It is a mammal that lays eggs and finds food by feeling electricity with its bill.|Ia mamalia yang bertelur dan mencari makan dengan merasakan listrik lewat paruhnya.
White-clawed crayfish|Austropotamobius pallipes|Lobster air tawar capit putih|Europe|water plants, insects, snails|It lives only in clean streams and hides under stones by day.|Ia hanya hidup di sungai bersih dan bersembunyi di bawah batu pada siang hari.
Tasmanian giant crayfish|Astacopsis gouldi|Lobster air tawar raksasa Tasmania|Australia|leaves, insects, small fish|It is the biggest freshwater crayfish in the world.|Ia lobster air tawar terbesar di dunia.
Asian arowana|Scleropages formosus|Arwana Asia|Borneo and Sumatra|insects, small fish, frogs|The father carries the eggs and babies in his mouth.|Sang ayah membawa telur dan anak-anaknya di dalam mulut.
Clown featherback|Chitala ornata|Ikan belida|Southeast Asia|small fish, shrimp, insects|It has one long fin under its body, and ripples it to swim forwards and backwards.|Sirip panjang di bawah tubuhnya bergelombang untuk berenang maju dan mundur.
Giant snakehead|Channa micropeltes|Ikan toman|Southeast Asia|fish, frogs|Both parents guard their red babies.|Kedua induknya menjaga anak-anaknya yang merah.
Wallago|Wallago attu|Ikan tapah|Southeast Asia|fish, shrimp, frogs|It has a very wide mouth and hunts at night.|Mulutnya sangat lebar dan ia berburu pada malam hari.
Bala shark|Balantiocheilos melanopterus|Ikan balashark|Borneo and Sumatra|algae, tiny crustaceans, insect larvae|It is not a shark at all; only its fin looks like one.|Ia bukan hiu sama sekali; hanya siripnya yang mirip.
Clown loach|Chromobotia macracanthus|Ikan botia|Borneo and Sumatra|snails, worms, tiny crustaceans|It clicks when it is happy and sometimes sleeps lying on its side.|Ia berbunyi klik dan kadang tidur sambil berbaring miring.
Tiger barb|Puntigrus tetrazona|Ikan sumatra|Borneo and Sumatra|worms, algae, tiny crustaceans|Its black stripes look like those of a tiger.|Garis hitamnya mirip belang harimau.
Banded archerfish|Toxotes jaculatrix|Ikan sumpit|Southeast Asia|insects|It shoots insects off the leaves with a jet of water from its mouth.|Ia menembak serangga di daun dengan semburan air dari mulutnya.
Indonesian tigerfish|Datnioides microlepis|Ikan ringau|Borneo and Sumatra|small fish, shrimp|It hides among sunken wood and waits without moving.|Ia bersembunyi di antara kayu tenggelam dan menunggu tanpa bergerak.
Giant freshwater stingray|Urogymnus polylepis|Pari air tawar raksasa|Southeast Asia|fish, clams, crabs|One caught in the Mekong weighed 300 kilograms.|Seekor yang ditangkap di Sungai Mekong beratnya 300 kilogram.
False gharial|Tomistoma schlegelii|Buaya senyulong|Borneo and Sumatra|fish, small mammals|It has a long, thin snout, good for catching fish.|Moncongnya panjang dan ramping, cocok untuk menangkap ikan.
Asian water monitor|Varanus salvator|Biawak air|Southeast Asia|fish, frogs, crabs, birds|It smells with its forked tongue and swims by waving its tail.|Ia mencium bau dengan lidah bercabangnya dan berenang dengan mengayunkan ekor.
Asian small-clawed otter|Lutra cinerea|Berang-berang cakar kecil|Southeast Asia|crabs, snails, small fish|It is the smallest otter and feels for food with its little fingers.|Ia berang-berang terkecil dan meraba makanan dengan jari-jari kecilnya.
Painted terrapin|Batagur borneoensis|Tuntong laut|Borneo and Sumatra|water plants, crabs, snails|In the breeding season the male gets a white head with a red stripe.|Saat musim kawin kepala jantannya menjadi putih dengan garis merah.
Pig-nosed turtle|Carettochelys insculpta|Labi-labi moncong babi|Papua and northern Australia|fruit, leaves, snails|It has flippers like a sea turtle, but it lives in rivers.|Ia punya sirip seperti penyu, tetapi hidup di sungai.
Giant river prawn|Macrobrachium rosenbergii|Udang galah|Southeast Asia|worms, snails, food scraps|The male has long blue claws.|Jantannya punya capit biru yang panjang.
Reticulated python|Malayopython reticulatus|Ular sanca kembang|Southeast Asia|small mammals, birds|It is the longest snake in the world and a very good swimmer.|Ia ular terpanjang di dunia dan pandai berenang.
Arapaima|Arapaima gigas|Ikan arapaima|Amazon|fish, insects, fruit|It must come up to breathe air every few minutes.|Ia harus naik menghirup udara setiap beberapa menit.
Silver arowana|Osteoglossum bicirrhosum|Arwana perak|Amazon|insects, small fish, birds|It jumps out of the water to catch insects from the branches.|Ia melompat dari air untuk menangkap serangga di dahan.
Amazon river dolphin|Inia geoffrensis|Lumba-lumba merah muda Amazon|Amazon|fish, crabs|It turns pinker as it grows up and swims between the trees when the forest floods.|Makin dewasa makin merah muda, dan ia berenang di antara pohon saat hutan banjir.
Tucuxi|Sotalia fluviatilis|Lumba-lumba tucuxi|Amazon|fish|It is a small grey dolphin that lives its whole life in the river.|Ia lumba-lumba kecil abu-abu yang seumur hidup tinggal di sungai.
Redtail catfish|Phractocephalus hemioliopterus|Lele ekor merah|Amazon|fish, crabs, fruit|It grunts loudly when it is disturbed.|Ia mendengus keras saat diganggu.
Tiger shovelnose catfish|Pseudoplatystoma fasciatum|Lele sekop belang|South America|fish, crabs|Its head is as flat as a shovel.|Kepalanya pipih seperti sekop.
Tambaqui|Colossoma macropomum|Ikan bawal air tawar|Amazon|fruit, seeds, plankton|It eats fallen fruit and carries the seeds to new places.|Ia memakan buah yang jatuh dan membawa bijinya ke tempat baru.
Peacock bass|Cichla ocellaris|Ikan peacock bass|South America|fish|The spot on its tail looks like an eye.|Bintik di ekornya mirip mata.
Payara|Hydrolycus scomberoides|Ikan vampir|Amazon|fish|Two long teeth fit into holes in its upper jaw.|Dua gigi panjangnya masuk ke lubang di rahang atasnya.
Ocellate river stingray|Potamotrygon motoro|Pari motoro|South America|snails, worms, crabs|Its orange spots look like little eyes.|Bintik oranyenya mirip mata kecil.
Giant otter|Pteronura brasiliensis|Berang-berang raksasa|Amazon|fish, crabs|Every one has its own pattern on the throat.|Setiap ekor punya pola sendiri di lehernya.
Green anaconda|Eunectes murinus|Anakonda hijau|South America|fish, birds, small mammals|It is the heaviest snake in the world.|Ia ular terberat di dunia.
Black caiman|Melanosuchus niger|Kaiman hitam|Amazon|fish, birds, small mammals|Its dark skin helps it warm up in the sun.|Kulit gelapnya membantunya menghangat di bawah matahari.
Yellow-spotted river turtle|Podocnemis unifilis|Kura-kura bintik kuning|Amazon|fruit, leaves, water plants|Butterflies come to drink the salty tears from its eyes.|Kupu-kupu datang meminum air mata asin dari matanya.
Mata mata|Chelus fimbriata|Kura-kura matamata|Amazon|fish|It looks like a heap of leaves and sucks in fish that swim too close.|Ia mirip tumpukan daun dan mengisap ikan yang lewat terlalu dekat.
Surinam toad|Pipa pipa|Kodok pipa|Amazon|insects, worms, small fish|The babies grow inside little pockets on their mother's back.|Anak-anaknya tumbuh di kantong kecil pada punggung induknya.
Goliath tigerfish|Hydrocynus goliath|Ikan harimau goliat|Congo|fish|It has sharp teeth that show even when its mouth is closed.|Giginya yang tajam tetap terlihat walaupun mulutnya tertutup.
Freshwater butterflyfish|Pantodon buchholzi|Ikan kupu-kupu air tawar|Congo|insects|It waits just under the surface and leaps with fins like wings.|Ia menunggu tepat di bawah permukaan lalu melompat dengan sirip mirip sayap.
Elephantnose fish|Gnathonemus petersii|Ikan hidung gajah|Congo|worms, insect larvae|It feels its way in the dark with weak electricity.|Ia mencari jalan dalam gelap dengan listrik lemah.
Red-bellied piranha|Pygocentrus nattereri|Piranha perut merah|Amazon|fish, insects, fruit|It swims in groups to feel safe, and it barks when it is caught.|Ia berenang berkelompok supaya aman, dan menggonggong saat ditangkap.
Electric eel|Electrophorus electricus|Belut listrik|South America|fish, frogs|It makes electricity, but it is not a real eel.|Ia menghasilkan listrik, tetapi bukan belut sungguhan.
Amazonian manatee|Trichechus inunguis|Manatee Amazon|Amazon|water plants|It is the only manatee that lives only in fresh water.|Ia satu-satunya manatee yang hanya hidup di air tawar.
Barred bichir|Polypterus delhezi|Ikan polypterus belang|Congo|fish, worms, insects|It has a row of little fins on its back and can breathe air.|Ia punya deretan sirip kecil di punggung dan bisa menghirup udara.
Koi|Cyprinus rubrofuscus|Ikan koi|Japan|algae, worms, insects|It can learn to eat from your hand and may live for decades.|Ia bisa belajar makan dari tanganmu dan dapat hidup puluhan tahun.
Goldfish|Carassius auratus|Ikan mas koki|China|algae, insects, worms|People have kept it for about a thousand years, and it can remember things for months.|Manusia sudah memeliharanya sekitar seribu tahun, dan ingatannya bertahan berbulan-bulan.
Black moor goldfish|Carassius auratus|Mas koki mata teleskop hitam|China|algae, insects, worms|It is a goldfish that people bred to have big round eyes.|Ia mas koki yang dibiakkan manusia sampai bermata bulat besar.
Oranda goldfish|Carassius auratus|Mas koki oranda|China|algae, insects, worms|It is a goldfish with a bumpy cap that grows as it gets older.|Ia mas koki dengan jambul yang makin besar saat bertambah tua.
Siamese fighting fish|Betta splendens|Ikan cupang|Thailand|mosquito larvae, tiny crustaceans|The father builds a nest of bubbles for the eggs.|Sang ayah membuat sarang gelembung untuk telurnya.
Guppy|Poecilia reticulata|Ikan guppy|South America|mosquito larvae, algae|It gives birth to live babies, and no two males look the same.|Ia melahirkan anak, dan tidak ada dua jantan yang sama persis.
Southern platyfish|Xiphophorus maculatus|Ikan platy|Central America|algae, insects, worms|It has babies instead of laying eggs.|Ia beranak, bukan bertelur.
Green swordtail|Xiphophorus hellerii|Ikan ekor pedang|Central America|algae, insects, worms|Only the male has a sword on his tail.|Hanya jantannya yang punya pedang di ekor.
Sailfin molly|Poecilia latipinna|Ikan molly layar|North America|algae|The male raises his big fin to show off.|Jantannya menegakkan sirip besarnya untuk pamer.
Neon tetra|Paracheirodon innesi|Ikan neon tetra|Amazon|tiny crustaceans, insect larvae|Its blue stripe shines and grows pale when it sleeps.|Garis birunya berkilau dan memudar saat ia tidur.
Rummy-nose tetra|Petitella bleheri|Tetra hidung merah|Amazon|tiny crustaceans, insect larvae|Its nose is reddest when it is healthy and calm.|Hidungnya paling merah saat ia sehat dan tenang.
Congo tetra|Phenacogrammus interruptus|Tetra Kongo|Congo|insects, algae|Its scales shine in rainbow colours.|Sisiknya berkilau dengan warna pelangi.
Blue discus|Symphysodon aequifasciatus|Ikan diskus|Amazon|tiny crustaceans, insect larvae, algae|It is as round as a plate and feeds its babies with slime from its skin.|Tubuhnya bundar seperti piring, dan anaknya memakan lendir dari kulit induknya.
Oscar|Astronotus ocellatus|Ikan oscar|Amazon|small fish, insects, crabs|It can learn to know the person who feeds it.|Ia bisa mengenali orang yang memberinya makan.
Ram cichlid|Mikrogeophagus ramirezi|Ikan ramirezi|South America|tiny crustaceans, insect larvae|Father and mother look after the eggs together.|Ayah dan ibu menjaga telurnya bersama.
Electric yellow cichlid|Labidochromis caeruleus|Ikan lemon|Lake Malawi|insect larvae, snails, algae|The mother keeps her babies safe in her mouth.|Induknya menjaga anak-anaknya di dalam mulut.
Zebrafish|Danio rerio|Ikan zebra|South Asia|insects, tiny crustaceans|It can grow back parts of its heart, so scientists study it.|Ia bisa menumbuhkan kembali bagian jantungnya, jadi dipelajari para ilmuwan.
Cherry barb|Rohanella titteya|Ikan barbir ceri|Sri Lanka|algae, insects, tiny crustaceans|The male turns as red as a cherry.|Jantannya menjadi semerah buah ceri.
Harlequin rasbora|Trigonostigma heteromorpha|Ikan rasbora segitiga|Southeast Asia|tiny crustaceans, insect larvae|It has a black triangle on its side and lays eggs under leaves.|Ada segitiga hitam di sisinya, dan ia bertelur di bawah daun.
Red-tailed black shark|Epalzeorhynchos bicolor|Ikan redtail shark|Thailand|algae, insect larvae|It is not a shark but a cousin of the carp, and very rare in the wild.|Ia bukan hiu melainkan kerabat ikan mas, dan sangat langka di alam.
Pearl gourami|Trichopodus leerii|Sepat mutiara|Borneo and Sumatra|algae, insects, tiny crustaceans|White dots cover it like pearls.|Titik-titik putih menutupi tubuhnya seperti mutiara.
Dwarf gourami|Trichogaster lalius|Gurami kerdil|South Asia|algae, insects|It touches things with two long fins that work like feelers.|Ia meraba benda dengan dua sirip panjang seperti sungut.
Giant gourami|Osphronemus goramy|Ikan gurame|Southeast Asia|leaves, water plants, worms|It can breathe air, and it builds a nest from plants.|Ia bisa menghirup udara, dan membuat sarang dari tumbuhan.
Kissing gourami|Helostoma temminckii|Ikan tambakan|Southeast Asia|algae, plankton|When two of them kiss, they are really having a pushing contest.|Saat dua ekor berciuman, sebenarnya mereka sedang adu dorong.
Nile tilapia|Oreochromis niloticus|Ikan nila|Africa|algae, plankton|The mother carries her eggs in her mouth.|Induknya membawa telur di dalam mulut.
Walking catfish|Clarias batrachus|Ikan lele|Java|worms, insects, small fish|On rainy nights it can wriggle over land to another pond.|Pada malam hujan ia bisa merayap di darat ke kolam lain.
Striped snakehead|Channa striata|Ikan gabus|Southeast Asia|fish, frogs, insects|It breathes air and can wait in the mud until the rain comes.|Ia menghirup udara dan bisa menunggu di lumpur sampai hujan datang.
Boeseman's rainbowfish|Melanotaenia boesemani|Ikan pelangi Boeseman|Papua|insects, algae, tiny crustaceans|It is blue in front and orange behind, and comes from lakes in West Papua.|Bagian depannya biru dan belakangnya oranye; asalnya dari danau di Papua Barat.
Threadfin rainbowfish|Iriatherina werneri|Ikan pelangi sirip benang|Papua and northern Australia|plankton, insect larvae|The male waves his long thin fins like ribbons.|Jantannya melambaikan sirip panjang tipisnya seperti pita.
Suckermouth catfish|Pterygoplichthys pardalis|Ikan sapu-sapu|Amazon|algae, food scraps|It holds on to stones and glass with its mouth. Never let it go in a river here!|Ia menempel di batu dan kaca dengan mulutnya. Jangan dilepas ke sungai kita!
Bronze corydoras|Osteogaster aenea|Ikan corydoras perunggu|South America|worms, insect larvae, food scraps|It can roll its eyes, so it looks as if it winks.|Ia bisa memutar matanya sehingga tampak mengedipkan mata.
Ghost catfish|Kryptopterus vitreolus|Ikan lele kaca|Thailand|tiny crustaceans, insect larvae|You can look right through it and see its bones.|Tubuhnya tembus pandang sampai tulangnya kelihatan.
Kuhli loach|Pangio kuhlii|Ikan kuhli|Southeast Asia|worms, tiny crustaceans, food scraps|It wriggles like a tiny snake and likes to sleep under leaves.|Ia meliuk seperti ular mungil dan suka tidur di bawah daun.
Pea puffer|Carinotetraodon travancoricus|Buntal kacang|South Asia|snails, worms|It is one of the smallest puffers, no longer than your fingertip.|Ia salah satu buntal terkecil, hanya sepanjang ujung jarimu.
African clawed frog|Xenopus laevis|Katak cakar Afrika|Southern Africa|insects, worms, small fish|It has no tongue, so it pushes food into its mouth with its hands.|Ia tidak punya lidah, jadi ia mendorong makanan ke mulut dengan tangannya.
Crab-eating frog|Fejervarya cancrivora|Katak sawah|Southeast Asia|insects, crabs|It is one of the few frogs that can live in salty water.|Ia salah satu dari sedikit katak yang bisa hidup di air asin.
Red-eared slider|Trachemys scripta|Kura-kura brazil|North America|water plants, insects, small fish|It has red ears and comes from America, not from Brazil.|Telinganya merah, dan asalnya dari Amerika Serikat, bukan Brasil.
Asian softshell turtle|Amyda cartilaginea|Bulus|Southeast Asia|fish, snails, frogs, water plants|Its shell is soft like leather, and its nose works like a snorkel.|Cangkangnya lunak seperti kulit, dan hidungnya bekerja seperti snorkel.
Cherry shrimp|Neocaridina davidi|Udang hias ceri|East Asia|algae, food scraps|It cleans the water plants all day long.|Ia membersihkan tumbuhan air sepanjang hari.
Freshwater angelfish|Pterophyllum scalare|Ikan manfish|Amazon|tiny crustaceans, insect larvae|It is thin and striped, so it hides well among plants.|Tubuhnya pipih dan bergaris, jadi mudah bersembunyi di antara tumbuhan.
Axolotl|Ambystoma mexicanum|Aksolotl|Mexico|worms, insect larvae, small fish|It can grow a new leg when it loses one.|Ia bisa menumbuhkan kaki baru jika kehilangan satu.
""".strip().splitlines())}


def info(name, places):
    """The sticker's text: Latin name, then for each language [name, habitat, food, fun fact]."""
    latin, nama, region, food, fact, fakta = FACTS[name]
    where = dict.fromkeys(PLANTS[p][0] if name in PLANTS.get(p, ((), ()))[1] else HABITAT[p] for p in places)
    foods = [f.strip() for f in food.split(",")]
    sentence = lambda parts: ", ".join(parts)[0].upper() + ", ".join(parts)[1:]  # noqa: E731
    return {"latin": latin, "en": [name, f"{sentence([en for en, _ in where])} ({region})", sentence(foods), fact],
            "id": [nama, f"{sentence([idn for _, idn in where])} ({REGION[region]})", sentence([FOOD[f] for f in foods]), fakta]}
