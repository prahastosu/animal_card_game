"""Every animal of the game, one line each. art.py checks the table.
drawing (card, or name in draw.py; several = forms, "card*0.4" = rare) | movement | name | length of the whole picture in metres | places | page | tap | voice | Latin | nama | region | food | fact | fakta
Movement "perch .8": the branch is .8 down the picture; "climb .95": the trunk is .95 across it."""

PLACES = {"savanna": ("savanna", "sabana"), "river": ("rivers and wetlands", "sungai dan rawa"), "jungle": ("rainforest", "hutan hujan"),
          "desert": ("dry land", "daerah kering"), "bush": ("Australian bush", "alam liar Australia"), "forest": ("woodland", "hutan"),
          "mountain": ("mountains", "pegunungan"), "steppe": ("open grassland", "padang rumput"), "arctic": ("Arctic tundra and ice", "tundra dan es Arktika"), "antarctic": ("Antarctic ice and islands", "es dan pulau Antarktika"),
          "coast": ("seashore", "pantai"), "garden": ("gardens and meadows", "kebun dan padang bunga"),
          "night": ("the night", "malam hari"), "cave": ("caves", "gua"),
          "farm": ("farms", "peternakan"), "city": ("cities and homes", "kota dan rumah")}
PAGES = "hunter", "hoof", "monkey", "small", "bird", "reptile", "bug"
REGION = dict(line.split("=") for line in """Africa=Afrika
West and Central Africa=Afrika Barat dan Tengah
East Africa=Afrika Timur
Southern Africa=Afrika bagian selatan
North Africa=Afrika Utara
Africa and Asia=Afrika dan Asia
Madagascar=Madagaskar
Aldabra, Indian Ocean=Aldabra, Samudra Hindia
Asia=Asia
East Asia=Asia Timur
South Asia=Asia Selatan
Himalayas=Himalaya
China=Tiongkok
Southeast Asia=Asia Tenggara
Indonesia=Indonesia
Sumatra=Sumatra
Java=Jawa
Borneo=Kalimantan
Philippines=Filipina
New Guinea=Papua
Australia=Australia
Australia and New Guinea=Australia dan Papua
New Zealand=Selandia Baru
Europe=Eropa
Europe and Africa=Eropa dan Afrika
Europe and Asia=Eropa dan Asia
Southwest Europe=Eropa Barat Daya
North America=Amerika Utara
Mexico=Meksiko
Cuba=Kuba
the Americas=Benua Amerika
Central America=Amerika Tengah
Central and South America=Amerika Tengah dan Selatan
South America=Amerika Selatan
northern lands=belahan bumi utara
Middle East=Timur Tengah
Central Africa=Afrika Tengah
Arctic=Arktika
North Atlantic=Atlantik Utara
Southern Ocean=Samudra Selatan
Eastern Pacific=Pasifik Timur
West Africa=Afrika Barat
Bali=Bali
Sulawesi=Sulawesi
almost worldwide=hampir seluruh dunia""".splitlines())
FOOD = dict(line.split("=") for line in """grass=rumput
leaves=daun
bark=kulit kayu
fruit=buah
seeds=biji
nuts=kacang
acorns=biji ek
roots=akar
flowers=bunga
nectar=nektar
water plants=tumbuhan air
bamboo=bambu
mushrooms=jamur
cactus=kaktus
insects=serangga
ants=semut
termites=rayap
beetles=kumbang
moths=ngengat
scorpions=kalajengking
spiders=laba-laba
worms=cacing
snails=siput
crabs=kepiting
crayfish=udang karang
shrimp=udang
algae=alga
fish=ikan
lungfish=ikan paru
frogs=katak
lizards=kadal
snakes=ular
eggs=telur
birds=burung
mice=tikus
rabbits=kelinci
squirrels=bajing
deer=rusa
wild pigs=babi hutan
antelopes=antelop
zebras=zebra
lemurs=lemur
small mammals=mamalia kecil
small animals=hewan kecil
dead animals=bangkai hewan
blood=darah
tree sap=getah pohon
honey=madu
crickets=jangkrik
ant eggs=telur semut
clams=kerang
wild sheep=domba liar
monkeys=monyet
seals=anjing laut
lichen=lumut kerak
squid=cumi-cumi
small fish=ikan kecil
dead leaves=daun kering
soil=tanah
wood=kayu
dead wood=kayu lapuk
pollen=serbuk sari
small insects=serangga kecil
dung=kotoran hewan
nothing=tidak makan
lemmings=lemming
berries=buah beri
moss=lumut
capybaras=kapibara
ticks=kutu
prairie dogs=anjing padang rumput
plants=tumbuhan
flying fish=ikan terbang
sloths=kungkang
bees=lebah
hay=jerami
meat=daging
mulberry leaves=daun murbei""".splitlines())

TABLE = """
lion,lioness | walk | Lion | 2.8 | savanna | hunter |  | roar | Panthera leo | Singa | Africa and Asia | zebras, antelopes | Its roar can be heard eight kilometres away. | Aumannya terdengar sampai delapan kilometer jauhnya.
leopard,leopard*.1 | walk | Leopard | 2.2 | savanna, jungle, night | hunter |  | roar | Panthera pardus | Macan tutul | Africa and Asia | antelopes, small animals | It carries its food up into a tree. | Ia membawa makanannya naik ke atas pohon.
pantherinae | walk | Sumatran tiger | 2.3 | jungle | hunter |  | roar | Panthera tigris sondaica | Harimau sumatra | Sumatra | deer, wild pigs | Every tiger has its own stripes, and it loves to swim. | Setiap harimau punya loreng sendiri, dan ia suka berenang.
felinae | run | Cheetah | 2 | savanna | hunter |  | squeak | Acinonyx jubatus | Cheetah | Africa | antelopes, rabbits | It is the fastest runner on land, and it chirps like a bird. | Ia pelari tercepat di darat, dan suaranya mencicit seperti burung.
hyaenidae | walk | Spotted hyena | 1.6 | savanna | hunter |  | laugh | Crocuta crocuta | Hyena tutul | Africa | antelopes, zebras | It makes a sound like laughing. | Suaranya seperti orang tertawa.
herpestidae | waddle | Meerkat | .5 | desert, savanna | hunter |  | squeak | Suricata suricatta | Meerkat | Southern Africa | insects, scorpions | One stands guard while the others look for food. | Satu ekor berjaga saat yang lain mencari makan.
viverridae | walk | Common genet | .95 | savanna, forest, night | hunter |  | squeak | Genetta genetta | Genet biasa | Europe and Africa | mice, birds, insects | Its tail is almost as long as its body. | Ekornya hampir sepanjang tubuhnya.
eupleridae | run | Fossa | 1.5 | jungle | hunter |  | squeak | Cryptoprocta ferox | Fossa | Madagascar | lemurs, small animals | It is the biggest hunter on Madagascar. | Ia pemangsa terbesar di Madagaskar.
caninae,caninae*.4 | waddle | Grey wolf | 1.5 | forest, mountain, steppe, arctic, night | hunter |  | howl | Canis lupus | Serigala abu-abu | northern lands | deer, small animals | Wolves howl to find their family. | Serigala melolong untuk mencari keluarganya.
fennec | walk | Fennec fox | .6 | desert, night | hunter |  | squeak | Vulpes zerda | Rubah fennec | North Africa | insects, mice, fruit | Its huge ears help it stay cool. | Telinga besarnya membantu tubuhnya tetap sejuk.
ursidae | waddle | Brown bear | 2.2 | forest, mountain, cave | hunter |  | roar | Ursus arctos | Beruang cokelat | northern lands | fish, fruit, roots | It sleeps through most of the winter. | Ia tidur hampir sepanjang musim dingin.
basal-mustelidae | walk | European badger | .9 | forest, night | hunter |  | squeak | Meles meles | Luak eropa | Europe | worms, fruit, insects | Families share a big home with many tunnels. | Satu keluarga berbagi rumah besar dengan banyak terowongan.
mustelinae | run | Stoat | .35 | forest, mountain, arctic, farm | hunter |  | squeak | Mustela erminea | Cerpelai | northern lands | rabbits, mice | In snowy places its coat turns white in winter. | Di tempat bersalju bulunya menjadi putih saat musim dingin.
procyonidae | waddle | Raccoon | .85 | forest, river, coast, night, city | hunter |  | squeak | Procyon lotor | Rakun | North America | crayfish, fruit, eggs | It feels for food in the water with its front paws. | Ia meraba-raba mencari makanan di air dengan kaki depannya.
mephitidae | walk | Striped skunk | .65 | forest, steppe, night, city | hunter | stink | squeak | Mephitis mephitis | Sigung belang | North America | insects, mice, fruit | It sprays a very bad smell when it is scared. | Ia menyemprotkan bau yang sangat busuk saat ketakutan.
ailuridae | perch .45 | Red panda | 1 | forest, mountain | hunter |  | squeak | Ailurus fulgens | Panda merah | Himalayas | bamboo, fruit | It sleeps on branches with its legs hanging down. | Ia tidur di dahan dengan kaki menjuntai.
elephantidae | walk | African elephant | 7 | savanna | hoof | spray | trumpet | Loxodonta africana | Gajah afrika | Africa | grass, leaves, bark | It is the biggest animal on land. | Ia hewan darat terbesar.
giraffe | walk | Giraffe | 5 | savanna | hoof |  | hum | Giraffa camelopardalis | Jerapah | Africa | leaves | It is the tallest animal in the world. | Ia hewan tertinggi di dunia.
hippo | walk | Hippopotamus | 3.8 | river, savanna | hoof | spray | roar | Hippopotamus amphibius | Kuda nil | Africa | grass | It stays in the water all day and eats grass at night. | Ia berendam sepanjang hari dan makan rumput di malam hari.
rhinocerotidae | walk | White rhinoceros | 4 | savanna | hoof |  | hum | Ceratotherium simum | Badak putih | Africa | grass | It loves to roll in the mud to keep cool. | Ia suka berguling di lumpur agar sejuk.
equidae | run | Plains zebra | 2.6 | savanna | hoof |  | laugh | Equus quagga | Zebra dataran | Africa | grass | No two zebras have the same stripes. | Tidak ada dua zebra yang belangnya sama.
buffalo | walk | African buffalo | 3.2 | savanna | hoof |  | hum | Syncerus caffer | Kerbau afrika | Africa | grass | The whole herd helps when one is in danger. | Seluruh kawanan menolong bila satu ekor dalam bahaya.
alcelaphinae | walk | Blue wildebeest | 2.3 | savanna | hoof |  | hum | Connochaetes taurinus | Wildebeest biru | Africa | grass | A calf can run soon after it is born. | Anaknya bisa berlari tidak lama setelah lahir.
antilopinae | run | Thomson's gazelle | 1.1 | savanna | hoof |  |  | Eudorcas thomsonii | Gazel Thomson | East Africa | grass, leaves | When excited it bounces high on stiff legs. | Saat bersemangat ia melompat tinggi dengan kaki kaku.
hippotraginae | walk | Gemsbok | 1.9 | desert, savanna | hoof |  | hum | Oryx gazella | Gemsbok | Southern Africa | grass, roots | It can live a long time without drinking. | Ia bisa hidup lama tanpa minum.
suina | walk | Common warthog | 1.5 | savanna | hoof |  | hum | Phacochoerus africanus | Babi kutil | Africa | grass, roots | It kneels down to eat, and runs with its tail straight up. | Ia berlutut saat makan, dan berlari dengan ekor tegak.
camel | walk | Dromedary camel | 3 | desert, farm | hoof |  | hum | Camelus dromedarius | Unta arab | North Africa | leaves, grass | Its hump is full of fat, not water. | Punuknya berisi lemak, bukan air.
caprinae | walk | Nubian ibex | 1.3 | desert, mountain | hoof |  | hum | Capra nubiana | Ibeks nubia | Middle East | grass, leaves | It climbs steep cliffs without falling. | Ia memanjat tebing curam tanpa jatuh.
antilocapridae | run | Pronghorn | 1.4 | desert, steppe | hoof |  |  | Antilocapra americana | Pronghorn | North America | leaves, grass, cactus | It is the fastest land animal in the Americas. | Ia hewan darat tercepat di Benua Amerika.
tapiridae | walk | Malayan tapir | 2 | jungle, river | hoof |  | squeak | Tapirus indicus | Tapir asia | Southeast Asia | leaves, fruit, water plants | It uses its nose like a snorkel when it swims. | Hidungnya dipakai seperti pipa selam saat berenang.
tragulidae | walk | Java mouse-deer | .45 | jungle | hoof |  | squeak | Tragulus javanicus | Kancil | Java | leaves, fruit | This is Kancil, the clever hero of Indonesian stories. | Inilah si Kancil yang cerdik dalam dongeng.
cervidae | walk | Red deer | 2.2 | forest | hoof |  | roar | Cervus elaphus | Rusa merah | Europe | grass, leaves, bark | Its antlers fall off and grow again every year. | Tanduknya lepas dan tumbuh lagi setiap tahun.
bovinae | walk | American bison | 3.2 | forest, steppe | hoof |  | hum | Bison bison | Bison amerika | North America | grass | It pushes snow away with its big head to find grass. | Ia menyingkirkan salju dengan kepala besarnya untuk mencari rumput.
ponginae | waddle | Bornean orangutan | 1.4 | jungle | monkey |  | hoo | Pongo pygmaeus | Orangutan kalimantan | Borneo | fruit, leaves, bark | It builds a new bed in the trees every night. | Setiap malam ia membuat tempat tidur baru di atas pohon.
gorillini | walk | Western gorilla | 1.7 | jungle | monkey |  | hoo | Gorilla gorilla | Gorila barat | West and Central Africa | fruit, leaves | The father has silver hair on his back. | Punggung sang ayah berbulu perak.
panina | waddle | Chimpanzee | 1.1 | jungle | monkey |  | hoo | Pan troglodytes | Simpanse | Africa | fruit, leaves, termites | It uses a stick to catch termites. | Ia memakai ranting untuk menangkap rayap.
hylobatidae | hang | Lar gibbon | 1.1 | jungle | monkey |  | hoo | Hylobates lar | Owa lengan putih | Southeast Asia | fruit, leaves, flowers | It swings through the trees and sings in the morning. | Ia berayun di pepohonan dan bernyanyi di pagi hari.
cercopithecinae | walk | Mandrill | .9 | jungle | monkey |  | hoo | Mandrillus sphinx | Mandril | West and Central Africa | fruit, seeds, insects | It is the most colourful monkey, and the largest. | Ia monyet paling berwarna-warni, dan yang terbesar.
colobinae | perch .62 | Mantled guereza | 1.3 | jungle | monkey |  | hoo | Colobus guereza | Kolobus hitam putih | Africa | leaves, fruit | Its babies are born all white. | Bayinya lahir berbulu putih semua.
platyrrhini | waddle | Panamanian white-faced capuchin | .8 | jungle | monkey |  | hoo | Cebus imitator | Kapusin muka putih | Central America | fruit, insects | It is very clever, and some use stones to open nuts. | Ia sangat cerdas, dan ada yang memakai batu untuk membuka kacang.
lemuriformes | walk | Ring-tailed lemur | 1 | jungle, desert | monkey |  | squeak | Lemur catta | Lemur ekor cincin | Madagascar | fruit, leaves | It sits facing the sun to warm its tummy. | Ia duduk menghadap matahari untuk menghangatkan perutnya.
lorisiformes | walk | Javan slow loris | .3 | jungle, night | monkey |  | squeak | Nycticebus javanicus | Kukang jawa | Java | tree sap, nectar, insects | It is wild, not a pet: it moves slowly and has a venomous bite. | Ia hewan liar, bukan peliharaan: geraknya lambat dan gigitannya berbisa.
tarsiiformes | climb .95 | Philippine tarsier | .35 | jungle, night | monkey |  | squeak | Carlito syrichta | Tarsius filipina | Philippines | insects, spiders, lizards | Each of its eyes is as big as its brain. | Setiap matanya sebesar otaknya.
folivora | hang | Brown-throated sloth | .6 | jungle | small |  |  | Bradypus variegatus | Kungkang leher cokelat | Central and South America | leaves | It is so slow that tiny plants grow in its fur. | Ia begitu lambat sampai tumbuhan kecil hidup di bulunya.
vermilingua | walk | Giant anteater | 2 | jungle, steppe | small |  |  | Myrmecophaga tridactyla | Trenggiling semut raksasa | Central and South America | ants, termites | Its tongue is longer than a school ruler: about 60 cm. | Lidahnya lebih panjang dari penggaris sekolah: sekitar 60 cm.
tubulidentata | walk | Aardvark | 1.7 | savanna, night | small |  |  | Orycteropus afer | Aardvark | Africa | ants, termites | It digs a hole faster than people with shovels. | Ia menggali lubang lebih cepat daripada orang dengan sekop.
pholidota | waddle | Ground pangolin | 1 | savanna, night | small | curl |  | Smutsia temminckii | Trenggiling tanah | Africa | ants, termites | It rolls into a ball that even lions cannot open. | Ia menggulung seperti bola yang bahkan singa sulit membukanya.
cingulata | walk | Nine-banded armadillo | .75 | jungle, forest, steppe | small | leap |  | Dasypus novemcinctus | Armadilo sembilan pita | the Americas | insects, worms | When scared it jumps straight up into the air. | Saat kaget ia melompat tegak ke udara.
hystricidae | walk | Crested porcupine | .9 | savanna, night, cave | small | shake | rattle | Hystrix cristata | Landak jambul | Africa | roots, bark, fruit | It shakes its quills to make a rattling noise. | Ia menggetarkan durinya sampai berbunyi gemeretak.
erethizontidae | walk | North American porcupine | .9 | forest | small | shake | rattle | Erethizon dorsatum | Landak amerika utara | North America | bark, leaves, fruit | It has about 30,000 quills. | Durinya ada sekitar 30.000.
hyracoidea | walk | Rock hyrax | .5 | savanna, desert | small |  | squeak | Procavia capensis | Hiraks batu | Africa | grass, leaves | It is small, but elephants are among its closest relatives. | Tubuhnya kecil, tetapi gajah termasuk kerabat terdekatnya.
macroscelidea | walk | Golden-rumped sengi | .55 | jungle | small |  | squeak | Rhynchocyon chrysopygus | Sengi pantat emas | East Africa | insects, spiders, worms | It is not a mouse: its relatives are elephants and aardvarks. | Ia bukan tikus: kerabatnya adalah gajah dan aardvark.
afrosoricida | walk | Lowland streaked tenrec | .17 | jungle | small | shake | squeak | Hemicentetes semispinosus | Tenrek belang | Madagascar | worms | It rubs its spines together to talk to its family. | Ia menggesekkan durinya untuk berbicara dengan keluarganya.
eulipotyphla | walk | European hedgehog | .25 | forest, garden, night, farm, city | small | curl |  | Erinaceus europaeus | Landak susu eropa | Europe | beetles, worms, snails | It rolls into a spiky ball to stay safe. | Ia menggulung menjadi bola berduri agar aman.
caviidae | walk | Capybara | 1.2 | river, jungle | small |  | squeak | Hydrochoerus hydrochaeris | Kapibara | South America | grass, water plants | It is the biggest rodent, and birds like to sit on it. | Ia hewan pengerat terbesar, dan burung suka hinggap di punggungnya.
castorimorpha | waddle | American beaver | 1.1 | river, forest | small |  |  | Castor canadensis | Berang-berang amerika | North America | bark, leaves, water plants | It cuts down trees with its teeth to build dams. | Ia menebang pohon dengan giginya untuk membuat bendungan.
sciuridae | hop | Red squirrel | .4 | forest | small |  | squeak | Sciurus vulgaris | Bajing merah | Europe and Asia | seeds, nuts, mushrooms | It hides nuts for the winter and forgets some of them. | Ia menyimpan kacang untuk musim dingin dan lupa sebagian.
lagomorpha | hop | European rabbit | .45 | forest, steppe | small |  |  | Oryctolagus cuniculus | Kelinci eropa | Europe | grass, leaves | A happy rabbit jumps and twists in the air. | Kelinci yang senang melompat dan berputar di udara.
myomorpha | hop | House mouse | .17 | forest, garden, night, farm, city | small |  | squeak | Mus musculus | Mencit rumah | almost worldwide | seeds, fruit, insects | It sings songs too high for people to hear. | Ia bernyanyi dengan nada terlalu tinggi untuk didengar manusia.
chinchilloidea | hop | Long-tailed chinchilla | .4 | desert, mountain | small |  | squeak | Chinchilla lanigera | Cincila ekor panjang | South America | grass, seeds, cactus | It cleans its thick fur by rolling in dust. | Ia membersihkan bulu tebalnya dengan berguling di debu.
scandentia | walk | Common treeshrew | .35 | jungle | small |  | squeak | Tupaia glis | Tupai akar | Southeast Asia | insects, fruit | It looks like a squirrel but is not one. | Ia mirip bajing, padahal bukan.
pteropodidae | hang | Large flying fox | .35 | jungle, night | small |  | squeak | Pteropus vampyrus | Kalong besar | Southeast Asia | fruit, nectar, flowers | It is a big bat that sleeps upside down. | Ia kelelawar besar yang tidur terbalik.
rhinolophidae | fly | Greater horseshoe bat | .38 | forest, night, cave | small |  | squeak | Rhinolophus ferrumequinum | Kelelawar ladam besar | Europe and Asia | moths, beetles | It finds its way in the dark by listening to echoes. | Ia mencari jalan dalam gelap dengan mendengar gema.
yangochiroptera | walk | Common vampire bat | .1 | jungle, night, cave | small |  | squeak | Desmodus rotundus | Kelelawar vampir | Central and South America | blood | It can walk and jump on the ground, and shares food with friends. | Ia bisa berjalan dan melompat di tanah, serta berbagi makanan dengan teman.
dermoptera | glide | Sunda colugo | .7 | jungle, night | small |  |  | Galeopterus variegatus | Kubung sunda | Southeast Asia | leaves, flowers | It glides from tree to tree like a kite. | Ia melayang dari pohon ke pohon seperti layang-layang.
monotremata | swim | Platypus | .5 | river | small |  |  | Ornithorhynchus anatinus | Platipus | Australia | worms, shrimp, insects | It is a mammal that lays eggs. | Ia mamalia yang bertelur.
didelphimorphia | walk | Virginia opossum | .8 | forest, night, city | small |  |  | Didelphis virginiana | Oposum virginia | North America | fruit, insects, small animals | The mother carries her babies on her back. | Induknya menggendong anak-anaknya di punggung.
macropodidae | hop | Red kangaroo | 2 | bush, desert | small |  |  | Osphranter rufus | Kanguru merah | Australia | grass, leaves | The baby rides in its mother's pouch. | Bayinya naik di kantong induknya.
vombatiformes | climb .97 | Koala | .8 | bush | small |  | hum | Phascolarctos cinereus | Koala | Australia | leaves | It sleeps about 20 hours a day. | Ia tidur sekitar 20 jam sehari.
dasyuromorphia | walk | Tasmanian devil | .8 | bush, night | small |  | roar | Sarcophilus harrisii | Setan tasmania | Australia | dead animals, small animals | It is small, but it screams very loudly. | Tubuhnya kecil, tetapi teriakannya sangat keras.
peramelemorphia | hop | Greater bilby | .7 | bush, desert, night | small |  | squeak | Macrotis lagotis | Bilbi besar | Australia | seeds, insects | In Australia, chocolate bilbies are sold at Easter. | Di Australia, ada cokelat berbentuk bilbi saat Paskah.
phalangeriformes | glide | Sugar glider | .35 | bush, night | small |  | squeak | Petaurus breviceps | Wupih sirsik | Australia | tree sap, nectar, insects | It glides on the skin between its legs. | Ia melayang dengan kulit di antara kakinya.
struthioniformes | run | Common ostrich | 2.4 | savanna, desert | bird |  | hum | Struthio camelus | Burung unta | Africa | leaves, seeds, insects | It is the biggest bird, and it lays the biggest eggs. | Ia burung terbesar, dan telurnya paling besar.
sagittariidae | walk | Secretarybird | 1.3 | savanna | bird |  | tweet | Sagittarius serpentarius | Burung sekretaris | Africa | insects, mice, snakes | It stamps on snakes with its long legs. | Ia menginjak ular dengan kaki panjangnya.
ciconiiformes | walk | Marabou stork | 1.4 | savanna, river, city | bird |  |  | Leptoptilos crumenifer | Bangau marabu | Africa | dead animals, fish, frogs | It helps keep the savanna clean. | Ia ikut menjaga sabana tetap bersih.
balaenicipitidae | walk | Shoebill | 1.2 | river | bird |  | rattle | Balaeniceps rex | Burung paruh sepatu | Africa | lungfish, frogs, fish | It stands still like a statue, then claps its beak. | Ia berdiri diam seperti patung, lalu mengatupkan paruhnya keras-keras.
mirandornithes | stay | Greater flamingo | 1.4 | river | bird |  | tweet | Phoenicopterus roseus | Flamingo besar | Africa and Asia | algae, shrimp | It turns pink because of the food it eats. | Warnanya merah muda karena makanannya.
gruiformes | waddle | Red-crowned crane | 1.8 | river | bird | leap | trumpet | Grus japonensis | Jenjang mahkota merah | East Asia | fish, insects, seeds | Pairs dance together with jumps and bows. | Pasangannya menari bersama dengan melompat dan membungkuk.
ardeidae | stay | Grey heron | .95 | river, coast | bird |  |  | Ardea cinerea | Cangak abu | Africa and Asia | fish, frogs | It waits quietly, then catches a fish in a flash. | Ia menunggu dengan tenang, lalu menangkap ikan secepat kilat.
scolopacidae | stay | Eurasian curlew | .55 | river, steppe, coast | bird |  | tweet | Numenius arquata | Gajahan besar | Europe and Asia | worms, crabs, snails | It uses its long bill to find worms in the mud. | Paruh panjangnya dipakai mencari cacing di lumpur.
charadriidae | walk | Northern lapwing | .3 | river, steppe | bird |  | tweet | Vanellus vanellus | Trulek utara | Europe and Asia | insects, worms | It pats the ground with its foot to find worms. | Ia menepuk tanah dengan kakinya untuk mencari cacing.
pelecanidae | swim | Great white pelican | 1.6 | river | bird |  |  | Pelecanus onocrotalus | Pelikan putih besar | Africa and Asia | fish | Pelicans work as a team to catch fish. | Pelikan bekerja sama untuk menangkap ikan.
anseriformes | swim | Mallard | .58 | river | bird |  | quack | Anas platyrhynchos | Itik kalung | northern lands | water plants, seeds, insects | It tips upside down in the water to eat. | Ia menungging di air untuk makan.
gaviiformes | swim | Common loon | .8 | river, arctic | bird |  | howl | Gavia immer | Loon biasa | North America | fish | The chicks ride on their parent's back. | Anak-anaknya naik di punggung induknya.
threskiornithidae | wing | Scarlet ibis | .9 | river, jungle | bird |  |  | Eudocimus ruber | Ibis merah | South America | crabs, shrimp, insects | Its chicks are grey-brown and turn red later. | Anaknya cokelat keabu-abuan dan menjadi merah saat besar.
pandionidae | wing | Osprey | 1.6 | river, coast | bird |  | tweet | Pandion haliaetus | Elang tiram | almost worldwide | fish | It dives feet first to catch fish. | Ia menyelam dengan kaki lebih dulu untuk menangkap ikan.
coraciiformes | glide | Common kingfisher | .24 | river | bird |  | tweet | Alcedo atthis | Raja udang erasia | Europe and Asia | fish, insects | It dives into the water like a tiny blue rocket. | Ia menyelam ke air seperti roket biru mungil.
cathartiformes | fly | Andean condor | 3 | desert, mountain | bird |  |  | Vultur gryphus | Kondor andes | South America | dead animals | It can fly for hours without flapping. | Ia bisa terbang berjam-jam tanpa mengepakkan sayap.
accipitridae | fly | Golden eagle | 2.1 | forest, desert, mountain, steppe | bird |  | tweet | Aquila chrysaetos | Elang emas | northern lands | rabbits, squirrels | It can see a rabbit from very far away. | Ia bisa melihat kelinci dari tempat yang sangat jauh.
falconiformes | glide | Peregrine falcon | .5 | forest, desert, mountain, arctic, coast, city | bird |  | tweet | Falco peregrinus | Alap-alap kawah | almost worldwide | birds | It is the fastest animal in the world when it dives. | Ia hewan tercepat di dunia saat menukik.
cuculiformes | run | Greater roadrunner | .56 | desert | bird |  | hoo | Geococcyx californianus | Roadrunner besar | North America | lizards, insects, snakes | It would rather run than fly. | Ia lebih suka berlari daripada terbang.
tytonidae | fly | Barn owl | .9 | savanna, forest, steppe, night, cave, farm | bird |  | hiss | Tyto alba | Serak | Europe and Africa | mice | It flies without a sound. | Ia terbang tanpa suara.
strigidae | perch .84 | Great horned owl | .55 | forest, night | bird |  | hoot | Bubo virginianus | Burung hantu tanduk besar | the Americas | rabbits, mice, birds | Its horns are only feathers. | Tanduknya hanyalah bulu.
galliformes | waddle | Indian peafowl | 2 | jungle, farm | bird | shake | trumpet | Pavo cristatus | Merak biru | South Asia | seeds, insects, fruit | The father shakes his feathers to impress the mother. | Si jantan menggetarkan bulunya untuk memikat betina.
casuariiformes | walk | Southern cassowary | 1.6 | jungle, bush | bird |  | hum | Casuarius casuarius | Kasuari gelambir ganda | Australia and New Guinea | fruit, mushrooms | The father sits on the green eggs and raises the chicks. | Sang ayah mengerami telur hijau dan mengasuh anaknya.
bucerotiformes | perch .9 | Great hornbill | 1 | jungle | bird |  | trumpet | Buceros bicornis | Rangkong papan | Asia | fruit, lizards | The father feeds the mother through a hole in the tree. | Sang ayah menyuapi sang ibu lewat lubang di pohon.
psittacoidea | fly | Scarlet macaw | .95 | jungle | bird |  | laugh | Ara macao | Makaw merah | Central and South America | fruit, nuts, seeds | It often stays with the same partner for life. | Ia sering hidup dengan pasangan yang sama seumur hidup.
paradisaeidae | perch .82 | Lesser bird-of-paradise | .45 | jungle | bird | shake | tweet | Paradisaea minor | Cenderawasih kecil | New Guinea | fruit, insects | The father dances to show his golden feathers. | Si jantan menari untuk memamerkan bulu emasnya.
trochilidae | glide | Bee hummingbird | .06 | jungle | bird |  | tweet | Mellisuga helenae | Kolibri lebah | Cuba | nectar, insects | It is the smallest bird in the world. | Ia burung terkecil di dunia.
tyranni | hop | Indian pitta | .19 | jungle | bird |  | tweet | Pitta brachyura | Paok india | South Asia | insects, worms | It has so many colours that some call it nine-coloured bird. | Warnanya banyak sekali sampai disebut burung sembilan warna.
thraupidae | perch .92 | Paradise tanager | .14 | jungle | bird |  | tweet | Tangara chilensis | Tanager surga | South America | fruit, insects | It wears almost every colour of the rainbow. | Ia memakai hampir semua warna pelangi.
cacatuidae | perch .85 | Sulphur-crested cockatoo | .5 | bush | bird |  | laugh | Cacatua galerita | Kakatua koki | Australia and New Guinea | seeds, nuts, roots | It lifts its yellow crest when it is excited. | Ia menegakkan jambul kuningnya saat bersemangat.
caprimulgiformes | perch .82 | Tawny frogmouth | .45 | bush, night | bird |  | hoot | Podargus strigoides | Paruh-kodok cokelat | Australia | insects, frogs, snails | It sits so still that it looks like a broken branch. | Ia duduk sangat diam sehingga mirip dahan patah.
menuridae | walk | Superb lyrebird | 1 | bush | bird |  | tweet | Menura novaehollandiae | Burung lira besar | Australia | insects, worms | It can copy other birds, and even a camera. | Ia bisa meniru burung lain, bahkan suara kamera.
apterygiformes-aepyornithiformes | walk | North Island brown kiwi | .5 | forest, night | bird |  | tweet | Apteryx mantelli | Kiwi cokelat pulau utara | New Zealand | worms, insects | It cannot fly, and it finds food by smell. | Ia tidak bisa terbang, dan mencari makan dengan penciuman.
apodidae | wing | Common swift | .42 | savanna, forest, city | bird |  | tweet | Apus apus | Kapinis biasa | Europe and Africa | insects | It eats and even sleeps while flying. | Ia makan bahkan tidur sambil terbang.
hirundinidae | wing | Barn swallow | .32 | savanna, forest, steppe, farm, city | bird |  | tweet | Hirundo rustica | Layang-layang api | almost worldwide | insects | It builds a cup of mud for its eggs. | Ia membuat mangkuk dari lumpur untuk telurnya.
piciformes | climb .97 | Great spotted woodpecker | .24 | forest | bird |  | rattle | Dendrocopos major | Pelatuk tutul besar | Europe and Asia | insects, seeds, nuts | It drums on trees with its beak. | Ia menabuh pohon dengan paruhnya.
corvidae | hop | Blue jay | .28 | forest | bird |  | laugh | Cyanocitta cristata | Jay biru | North America | acorns, seeds, insects | It hides acorns that later grow into trees. | Ia menyembunyikan biji ek yang kelak tumbuh jadi pohon.
muscicapoidea | hop | European robin | .14 | forest, garden, city | bird |  | tweet | Erithacus rubecula | Robin eropa | Europe | insects, worms, fruit | It sings even in winter. | Ia bernyanyi bahkan di musim dingin.
paridae | hang | Great tit | .14 | forest, garden | bird |  | tweet | Parus major | Gelatik-batu eropa | Europe | insects, seeds | It often hangs upside down to reach its food. | Ia sering bergantung terbalik untuk meraih makanan.
fringillidae | hop | European goldfinch | .13 | forest | bird |  | tweet | Carduelis carduelis | Finch emas eropa | Europe | seeds | Its thin beak pulls seeds out of prickly thistles. | Paruh tipisnya mencabut biji dari tanaman berduri.
sturnidae | hop | Common starling | .21 | forest, farm, city | bird |  | tweet | Sturnus vulgaris | Jalak eropa | Europe and Asia | insects, fruit | Thousands fly together like a dancing cloud. | Ribuan ekor terbang bersama seperti awan menari.
passeridae | wing | House sparrow | .24 | forest, garden, farm, city | bird |  | tweet | Passer domesticus | Burung gereja rumah | almost worldwide | seeds, insects | It lives close to people almost everywhere. | Ia hidup dekat manusia hampir di mana saja.
alligatoridae | walk | Nile crocodile | 4.2 | river | reptile |  | roar | Crocodylus niloticus | Buaya nil | Africa | fish, zebras, antelopes | The mother carries her babies gently in her mouth. | Induknya membawa bayinya dengan lembut di dalam mulut.
alligatoridae | walk | American alligator | 3.4 | river | reptile |  | roar | Alligator mississippiensis | Aligator amerika | North America | fish, birds, small animals | It digs ponds that help other animals in dry times. | Ia menggali kolam yang menolong hewan lain saat kering.
gavialidae | walk | Gharial | 4.5 | river | reptile |  | hum | Gavialis gangeticus | Gavial | South Asia | fish | The male has a bump on his nose for blowing bubbles. | Jantan punya benjolan di hidung untuk meniup gelembung.
varanidae | walk | Komodo dragon | 2.6 | savanna | reptile |  | hiss | Varanus komodoensis | Komodo | Indonesia | deer, wild pigs, dead animals | It is the biggest lizard in the world. | Ia kadal terbesar di dunia.
chamaeleonidae | perch .84 | Panther chameleon | .45 | jungle | reptile |  | hiss | Furcifer pardalis | Bunglon panter | Madagascar | insects | Its two eyes can look in different directions. | Kedua matanya bisa melihat ke arah berbeda.
iguanidae | walk | Green iguana | 1.5 | jungle | reptile |  | hiss | Iguana iguana | Iguana hijau | Central and South America | leaves, flowers, fruit | It can drop from a tall tree and walk away unhurt. | Ia bisa jatuh dari pohon tinggi tanpa terluka.
gekkota | climb .5 | Tokay gecko | .3 | jungle, night, city | reptile |  | croak | Gekko gecko | Tokek | Southeast Asia | insects, spiders | It says its own name: to-kay! | Ia menyebut namanya sendiri: to-kek!
agamidae | walk | Frilled lizard | .85 | bush | reptile | shake | hiss | Chlamydosaurus kingii | Kadal berjumbai | Australia and New Guinea | insects, spiders | It opens its frill like an umbrella to look bigger. | Ia membuka jumbainya seperti payung agar tampak lebih besar.
scincoidea | walk | Eastern blue-tongued skink | .5 | bush | reptile |  | hiss | Tiliqua scincoides | Kadal lidah biru | Australia | snails, flowers, fruit | It sticks out its blue tongue to scare others. | Ia menjulurkan lidah birunya untuk menakuti yang lain.
lacertoidea | walk | Ocellated lizard | .5 | forest | reptile |  | hiss | Timon lepidus | Kadal permata | Southwest Europe | beetles, fruit | It has blue spots along its sides. | Ada bintik-bintik biru di sisi tubuhnya.
helodermatidae | walk | Gila monster | .5 | desert | reptile |  | hiss | Heloderma suspectum | Monster gila | North America | eggs, small animals | It stores food as fat in its thick tail. | Ia menyimpan cadangan makanan di ekor gemuknya.
viperidae | stay | Western diamondback rattlesnake | 1.2 | desert | reptile | shake | rattle | Crotalus atrox | Ular derik berlian barat | North America | small mammals | It shakes its tail to say: stay away! | Ia menggetarkan ekornya untuk berkata: jangan dekat-dekat!
elapidae | stay | Indian cobra | 1.4 | jungle | reptile |  | hiss | Naja naja | Kobra india | South Asia | mice, frogs, snakes | It spreads its neck into a hood when it is afraid. | Ia melebarkan lehernya saat takut.
booidea | slither | Boa constrictor | 2.5 | jungle | reptile |  | hiss | Boa constrictor | Boa pembelit | Central and South America | small mammals, birds | It squeezes its food before swallowing it whole. | Ia melilit makanannya sebelum menelannya utuh.
colubridae | slither | Common garter snake | .8 | river, forest | reptile |  | hiss | Thamnophis sirtalis | Ular garter | North America | frogs, worms, fish | Many sleep together in one den in winter. | Banyak ekor tidur bersama dalam satu sarang saat musim dingin.
anguidae | slither | Slow worm | .45 | forest, garden | reptile |  | hiss | Anguis fragilis | Kadal kaca | Europe | snails, worms | It looks like a snake, but it is a lizard without legs. | Ia mirip ular, padahal kadal tanpa kaki.
testudinidae | walk | Aldabra giant tortoise | 1.2 | savanna | reptile |  | hum | Aldabrachelys gigantea | Kura-kura raksasa aldabra | Aldabra, Indian Ocean | grass, leaves | It can live for more than a hundred years. | Ia bisa hidup lebih dari seratus tahun.
chelydridae | walk | Alligator snapping turtle | .9 | river | reptile |  | hiss | Macrochelys temminckii | Kura-kura aligator | North America | fish, clams, water plants | Its tongue looks like a worm to attract fish. | Lidahnya mirip cacing untuk memancing ikan.
emydidae | walk | Red-eared slider | .28 | river, city | reptile |  |  | Trachemys scripta elegans | Kura-kura telinga merah | North America | water plants, insects, fish | It loves to lie in the sun with its friends. | Ia suka berjemur bersama teman-temannya.
pleurodira | walk | Mata mata | .5 | river | reptile |  |  | Chelus fimbriata | Kura-kura matamata | South America | fish | It looks like a pile of old leaves. | Ia mirip tumpukan daun tua.
trionychidae | swim | Chinese softshell turtle | .3 | river | reptile |  |  | Pelodiscus sinensis | Bulus cina | East Asia | fish, crabs, insects | It breathes through its long nose like a snorkel. | Ia bernapas lewat hidung panjangnya seperti pipa selam.
hylidae | hop | Red-eyed tree frog | .06 | jungle, night | reptile |  | croak | Agalychnis callidryas | Katak pohon mata merah | Central America | insects | It opens its red eyes suddenly to surprise others. | Ia tiba-tiba membuka mata merahnya untuk mengagetkan yang lain.
dendrobatidae | hop | Strawberry poison frog | .022 | jungle | reptile |  | croak | Oophaga pumilio | Katak panah stroberi | Central America | ants | The mother carries her tadpoles on her back. | Induknya menggendong berudu di punggungnya.
ranidae | hop | Edible frog | .1 | river | reptile |  | croak | Pelophylax kl. esculentus | Katak hijau eropa | Europe | insects, worms | It sings by filling two balloons beside its mouth. | Ia bernyanyi dengan menggembungkan dua kantong di sisi mulutnya.
bufonidae | hop | Common toad | .1 | forest, garden, night, farm | reptile |  | croak | Bufo bufo | Kodok eropa | Europe | insects, worms, snails | It walks back to the same pond every spring. | Setiap musim semi ia berjalan kembali ke kolam yang sama.
cryptobranchoidea | walk | Chinese giant salamander | 1.2 | river | reptile |  |  | Andrias davidianus | Salamander raksasa cina | China | fish, crabs, frogs | It is one of the biggest amphibians in the world. | Ia salah satu amfibi terbesar di dunia.
salamandroidea | swim | Axolotl | .25 | river | reptile |  |  | Ambystoma mexicanum | Aksolotl | Mexico | worms, insects, small animals | It can grow a new leg if it loses one. | Kakinya bisa tumbuh lagi bila putus.
jaguar | walk | Jaguar | 2 | jungle, river | hunter | shake | roar | Panthera onca | Jaguar | Central and South America | deer, small animals, fish | It is a strong swimmer and likes to hunt beside water. | Ia perenang kuat dan suka berburu di dekat air.
snow-leopard | walk | Snow leopard | 2.1 | mountain | hunter | leap | squeak | Panthera uncia | Macan tutul salju | Himalayas | wild sheep, small animals | It wraps its long furry tail around itself like a scarf. | Ia melilitkan ekor panjangnya yang tebal seperti syal.
puma | walk | Puma | 2.1 | mountain, desert, steppe | hunter | leap | squeak | Puma concolor | Puma | the Americas | deer, small animals | It is a champion jumper, but it cannot roar. | Ia juara melompat, tetapi tidak bisa mengaum.
clouded-leopard | walk | Clouded leopard | 1.6 | jungle | hunter | leap | hum | Neofelis nebulosa | Macan dahan | Asia | birds, monkeys, small animals | It can climb down a tree head first. | Ia bisa menuruni pohon dengan kepala lebih dulu.
caracal | walk | Caracal | 1 | savanna, desert | hunter | leap | hiss | Caracal caracal | Karakal | Africa and Asia | birds, small animals | It jumps up and catches birds in the air. | Ia melompat dan menangkap burung di udara.
lynx | walk | Eurasian lynx | 1.1 | forest, mountain | hunter | leap | hiss | Lynx lynx | Lynx eurasia | Europe and Asia | rabbits, deer | Its wide furry feet work like snow shoes. | Kakinya yang lebar dan berbulu berfungsi seperti sepatu salju.
serval | walk | Serval | 1.2 | savanna | hunter | leap | hiss | Leptailurus serval | Serval | Africa | mice, birds, frogs | Its big ears hear mice moving under the ground. | Telinga besarnya mendengar tikus bergerak di bawah tanah.
red-fox | walk | Red fox | 1.1 | forest, steppe, night, farm, city | hunter | leap | howl | Vulpes vulpes | Rubah merah | northern lands | mice, birds, fruit | It dives into the snow nose first to catch mice. | Ia menukik ke salju dengan hidung lebih dulu untuk menangkap tikus.
arctic-fox | walk | Arctic fox | .85 | arctic | hunter |  | howl | Vulpes lagopus | Rubah arktik | Arctic | mice, birds, eggs | Its coat is white in winter and brown in summer. | Bulunya putih di musim dingin dan cokelat di musim panas.
jackal | walk | Black-backed jackal | 1 | savanna, desert | hunter |  | howl | Lupulella mesomelas | Serigala punggung hitam | Africa | small animals, insects, fruit | A pair stays together, and older children help to raise the pups. | Pasangannya hidup bersama, dan anak yang lebih tua ikut merawat adiknya.
wild-dog | walk | African wild dog | 1.3 | savanna | hunter |  | squeak | Lycaon pictus | Anjing liar afrika | Africa | antelopes | Every dog has its own pattern of patches. | Setiap anjing punya pola bercak sendiri.
dingo | walk | Dingo | 1.2 | bush, desert | hunter |  | howl | Canis familiaris (dingo) | Dingo | Australia | small animals, birds | It howls more than it barks. | Ia lebih sering melolong daripada menggonggong.
coyote | walk | Coyote | 1.2 | steppe, desert, city | hunter |  | howl | Canis latrans | Koyote | North America | rabbits, mice, fruit | Two singing coyotes can sound like a big group. | Dua koyote yang bernyanyi bisa terdengar seperti kelompok besar.
maned-wolf | walk | Maned wolf | 1.4 | steppe | hunter |  | hum | Chrysocyon brachyurus | Serigala bersurai | South America | fruit, small animals | It is not a fox or a wolf, and it eats a lot of fruit. | Ia bukan rubah atau serigala, dan ia banyak makan buah.
dhole | walk | Dhole | 1.2 | jungle | hunter |  | squeak | Cuon alpinus | Ajak | Asia | deer, wild pigs | It whistles to call its friends. | Ia bersiul untuk memanggil teman-temannya.
polar-bear | walk | Polar bear | 2.4 | arctic | hunter |  | roar | Ursus maritimus | Beruang kutub | Arctic | seals | Under its white fur its skin is black. | Di bawah bulu putihnya, kulitnya berwarna hitam.
black-bear | walk | American black bear | 1.7 | forest, mountain | hunter |  | roar | Ursus americanus | Beruang hitam amerika | North America | fruit, nuts, insects | It climbs trees very well. | Ia sangat pandai memanjat pohon.
panda | walk | Giant panda | 1.6 | mountain | hunter |  | squeak | Ailuropoda melanoleuca | Panda raksasa | China | bamboo | It eats bamboo for most of the day. | Ia makan bambu hampir sepanjang hari.
sun-bear | walk | Sun bear | 1.3 | jungle | hunter |  | hum | Helarctos malayanus | Beruang madu | Southeast Asia | honey, insects, fruit | It has a very long tongue for licking honey. | Lidahnya sangat panjang untuk menjilat madu.
moon-bear | walk | Asian black bear | 1.6 | mountain, forest | hunter |  | roar | Ursus thibetanus | Beruang hitam asia | Asia | nuts, fruit, insects | It has a white moon on its chest. | Di dadanya ada bulan sabit putih.
impala | run | Impala | 1.4 | savanna | hoof | leap | squeak | Aepyceros melampus | Impala | Africa | grass, leaves | It jumps high in all directions to confuse hunters. | Ia melompat tinggi ke segala arah untuk membingungkan pemburu.
kudu | walk | Greater kudu | 2.2 | savanna | hoof | leap | hum | Tragelaphus strepsiceros | Kudu besar | Africa | leaves, fruit | The horns of the male twist like a corkscrew. | Tanduk jantannya berpilin seperti pembuka botol.
eland | walk | Common eland | 2.9 | savanna | hoof |  | hum | Taurotragus oryx | Eland | Africa | leaves, grass | Its front legs click when it walks. | Kaki depannya berbunyi klik saat ia berjalan.
sable | walk | Sable antelope | 2.2 | savanna | hoof |  | hum | Hippotragus niger | Antelop sable | Africa | grass, leaves | Its horns curve backwards like a moon. | Tanduknya melengkung ke belakang seperti bulan.
okapi | walk | Okapi | 2.2 | jungle | hoof |  | hum | Okapia johnstoni | Okapi | Central Africa | leaves, fruit | It has zebra stripes, but its cousin is the giraffe. | Ia bergaris seperti zebra, tetapi kerabatnya jerapah.
wild-horse | run | Przewalski's horse | 2.2 | steppe | hoof |  | laugh | Equus przewalskii | Kuda Przewalski | Asia | grass | It almost disappeared, but people brought it back to the wild. | Ia hampir punah, tetapi manusia mengembalikannya ke alam.
wild-ass | walk | African wild ass | 2 | desert | hoof |  | laugh | Equus africanus | Keledai liar afrika | East Africa | grass, leaves | All donkeys come from this animal. | Semua keledai berasal dari hewan ini.
guanaco | walk | Guanaco | 1.9 | mountain, steppe | hoof | spray | hum | Lama guanicoe | Guanako | South America | grass, leaves | It spits when it is angry. | Ia meludah saat marah.
moose | walk | Moose | 2.9 | forest, river | hoof |  | hum | Alces alces | Rusa besar (moose) | northern lands | leaves, water plants | It is the biggest deer, and it can dive for water plants. | Ia rusa terbesar, dan bisa menyelam mencari tumbuhan air.
reindeer | walk | Reindeer | 2 | arctic | hoof |  | hum | Rangifer tarandus | Rusa kutub | Arctic | lichen, grass, leaves | Both mothers and fathers grow antlers. | Baik induk maupun jantannya punya tanduk.
musk-ox | walk | Muskox | 2.2 | arctic | hoof |  | roar | Ovibos moschatus | Lembu kesturi | Arctic | grass, leaves | The herd makes a circle around its babies to protect them. | Kawanannya membentuk lingkaran untuk melindungi anak-anaknya.
yak | walk | Wild yak | 3 | mountain | hoof |  | hum | Bos mutus | Yak liar | Himalayas | grass | Its long hair keeps it warm on the highest mountains. | Rambut panjangnya menghangatkannya di gunung tertinggi.
banteng | walk | Banteng | 2.3 | jungle | hoof |  | hum | Bos javanicus | Banteng | Southeast Asia | grass, leaves | It looks as if it wears white socks. | Ia tampak seperti memakai kaus kaki putih.
mountain-goat | walk | Mountain goat | 1.6 | mountain | hoof | leap | laugh | Oreamnos americanus | Kambing gunung amerika | North America | grass, leaves | Its rubbery hooves hold on to steep rocks. | Kukunya yang kesat menempel kuat di batu curam.
bighorn | walk | Bighorn sheep | 1.7 | mountain, desert | hoof | leap | laugh | Ovis canadensis | Domba tanduk besar | North America | grass, leaves | Males run and bump their heads together. | Jantannya berlari dan saling membenturkan kepala.
saiga | run | Saiga | 1.3 | steppe | hoof |  | hum | Saiga tatarica | Saiga | Asia | grass, leaves | Its funny big nose warms the cold air. | Hidung besarnya yang lucu menghangatkan udara dingin.
asian-elephant | walk | Asian elephant | 5.5 | jungle | hoof | spray | trumpet | Elephas maximus | Gajah asia | Asia | grass, leaves, fruit | Its ears are smaller than those of its African cousin. | Telinganya lebih kecil daripada telinga gajah afrika.
pipidae | swim | African clawed frog | .11 | river | reptile |  | rattle | Xenopus laevis | Katak bercakar afrika | Southern Africa | insects, worms | It has no tongue, so it pushes food into its mouth with its hands. | Ia tidak punya lidah, jadi ia mendorong makanan dengan tangannya.
gymnophiona | slither | Ringed caecilian | .4 | jungle | reptile |  |  | Siphonops annulatus | Sesilia cincin | South America | worms, insects | It looks like a worm, but it is a cousin of the frogs. | Ia mirip cacing, tetapi kerabat katak.
gliridae | stay | Hazel dormouse | .1 | forest, night | small | shake | squeak | Muscardinus avellanarius | Dormouse hazel | Europe | nuts, flowers, insects | It sleeps all winter, curled up in a ball. | Ia tidur sepanjang musim dingin, meringkuk seperti bola.
lagomorpha | hop | Arctic hare | .6 | arctic | small | leap |  | Lepus arcticus | Terwelu arktik | Arctic | leaves, bark, roots | It is white like snow, so nobody sees it. | Ia putih seperti salju, jadi sulit terlihat.
rhynchocephalia | walk | Tuatara | .6 | coast | reptile |  | croak | Sphenodon punctatus | Tuatara | New Zealand | insects, worms, lizards | It is not a lizard, and it can live for a hundred years. | Ia bukan kadal, dan bisa hidup seratus tahun.
dactyloidae | perch .72 | Green anole | .18 | forest | reptile |  |  | Anolis carolinensis | Anol hijau | North America | insects, spiders | The male opens a pink fan under his chin. | Jantannya membuka kipas merah muda di bawah dagunya.
pythonidae | stay | Ball python | .5 | savanna | reptile | shake | hiss | Python regius | Ular piton bola | West and Central Africa | mice, birds | The mother coils around her eggs to guard them. | Induknya melingkari telurnya untuk menjaganya.
rheiformes | run | Greater rhea | 1.4 | steppe | bird |  | hum | Rhea americana | Rhea besar | South America | leaves, seeds, insects | The father sits on the eggs and raises the chicks. | Sang ayah mengerami telur dan merawat anaknya.
columbiformes | waddle | Rock dove | .33 | mountain, coast, city | bird |  | hoo | Columba livia | Merpati batu | Europe and Asia | seeds | City pigeons come from this bird of the cliffs. | Merpati kota berasal dari burung tebing ini.
laridae | waddle | Herring gull | .6 | coast | bird |  | laugh | Larus argentatus | Camar hering | Europe | fish, crabs, clams | It drops shells on the rocks to break them open. | Ia menjatuhkan kerang ke batu supaya pecah.
alcidae | waddle | Atlantic puffin | .28 | coast, arctic | bird |  | hum | Fratercula arctica | Puffin atlantik | North Atlantic | small fish | It can carry many fish in its beak at once. | Ia bisa membawa banyak ikan sekaligus di paruhnya.
procellariiformes | glide | Wandering albatross | 1.3 | antarctic | bird |  | squeak | Diomedea exulans | Albatros kelana | Southern Ocean | squid, fish | It has the widest wings of all birds. | Sayapnya paling lebar di antara semua burung.
suliformes | waddle | Blue-footed booby | .8 | coast | bird |  | hoot | Sula nebouxii | Angsa-batu kaki biru | Eastern Pacific | fish | It dances and shows its blue feet. | Ia menari sambil memamerkan kaki birunya.
cariamiformes | run | Red-legged seriema | .9 | steppe | bird |  | laugh | Cariama cristata | Seriema kaki merah | South America | insects, lizards, mice | It would rather run than fly. | Ia lebih suka berlari daripada terbang.
strigopoidea | waddle | Kea | .48 | mountain | bird |  | laugh | Nestor notabilis | Kea | New Zealand | leaves, fruit, insects | It is a clever parrot that plays in the snow. | Ia kakatua pintar yang suka bermain di salju.
clitellata | slither | Common earthworm | .2 | garden, farm | bug |  |  | Lumbricus terrestris | Cacing tanah | Europe | dead leaves, soil | It makes the soil good for plants. | Ia membuat tanah menjadi subur.
stylommatophora | slither | Garden snail | .07 | garden, night, city | bug | shake |  | Cornu aspersum | Siput kebun | Europe | leaves, flowers | It carries its home on its back. | Ia membawa rumahnya di punggung.
scorpiones | walk | Emperor scorpion | .2 | jungle, savanna, night | bug |  | rattle | Pandinus imperator | Kalajengking kaisar | West and Central Africa | insects, termites | It glows blue-green under ultraviolet light. | Ia bersinar biru kehijauan di bawah sinar ultraviolet.
mygalomorphae | waddle | Mexican redknee tarantula | .14 | desert | bug |  | hiss | Brachypelma hamorii | Tarantula lutut merah | Mexico | insects, small animals | Females can live for more than twenty years. | Betinanya bisa hidup lebih dari dua puluh tahun.
araneidae | waddle | Yellow garden spider | .06 | garden | bug | shake |  | Argiope aurantia | Laba-laba kebun kuning | North America | insects | It weaves a zigzag into its round web. | Ia menenun garis zigzag di jaring bundarnya.
theridiidae | waddle | Southern black widow | .035 | desert | bug | shake |  | Latrodectus mactans | Laba-laba janda hitam | North America | insects | The red mark on its belly says: do not touch! | Tanda merah di perutnya berarti: jangan sentuh!
lycosidae | run | Wolf spider | .03 | garden, steppe, night | bug |  |  | Pardosa sp. | Laba-laba serigala | almost worldwide | insects | The mother carries her babies on her back. | Induknya menggendong anak-anaknya di punggung.
salticidae | hop | Peacock spider | .005 | bush | bug | shake |  | Maratus volans | Laba-laba merak | Australia | insects | The tiny male dances with a colourful fan. | Jantannya yang mungil menari dengan kipas warna-warni.
opiliones | waddle | Harvestman | .06 | garden, forest, cave | bug |  |  | Phalangium opilio | Opilion | Europe and Asia | insects, dead animals, fruit | It has eight long legs, but it is not a spider. | Kakinya delapan dan panjang, tetapi ia bukan laba-laba.
solifugae | run | Camel spider | .12 | desert | bug |  | hiss | Galeodes arabs | Laba-laba unta | Middle East | insects, lizards | It runs very fast and loves the shade. | Ia berlari sangat cepat dan suka tempat teduh.
chilopoda | slither | Giant centipede | .28 | jungle, cave | bug |  | hiss | Scolopendra gigantea | Kelabang raksasa | South America | insects, frogs, mice | It never has exactly one hundred legs. | Jumlah kakinya tidak pernah tepat seratus.
diplopoda | slither | Giant African millipede | .25 | jungle, savanna | bug | curl |  | Archispirostreptus gigas | Kaki seribu raksasa | East Africa | dead leaves, fruit | It rolls up into a spiral when it is scared. | Ia menggulung menjadi spiral saat takut.
isopoda | walk | Pill woodlouse | .015 | garden | bug | curl |  | Armadillidium vulgare | Kutu kayu bola | Europe | dead leaves, wood | It rolls up into a ball, and it is a cousin of the crabs. | Ia menggulung menjadi bola, dan kerabat kepiting.
odonata | glide | Emperor dragonfly | .1 | river, garden | bug |  | hum | Anax imperator | Capung kaisar | Europe and Africa | insects | It can fly backwards and stand still in the air. | Ia bisa terbang mundur dan diam di udara.
caelifera | hop | Desert locust | .07 | desert, savanna | bug | leap | rattle | Schistocerca gregaria | Belalang gurun | Africa and Asia | grass, leaves | Millions of them can fly together. | Jutaan ekor bisa terbang bersama.
ensifera | hop | Field cricket | .03 | garden, steppe, night | bug | leap | tweet | Gryllus campestris | Jangkrik padang | Europe | grass, leaves | The male sings by rubbing his wings together. | Jantannya bernyanyi dengan menggesekkan sayapnya.
phasmatodea | walk | Northern walkingstick | .1 | forest | bug | shake |  | Diapheromera femorata | Belalang ranting | North America | leaves | It looks just like a twig. | Ia mirip sekali dengan ranting.
mantodea | walk | Praying mantis | .07 | garden, steppe | bug | shake |  | Mantis religiosa | Belalang sembah | Europe and Asia | insects | It can turn its head to look behind it. | Ia bisa memutar kepalanya untuk melihat ke belakang.
dermaptera | run | Common earwig | .015 | garden | bug |  |  | Forficula auricularia | Cocopet | Europe | leaves, insects, fruit | The mother cleans her eggs and guards them. | Induknya membersihkan dan menjaga telurnya.
auchenorrhyncha | climb .5 | Green cicada | .04 | jungle | bug | shake | rattle | Dundubia sp. | Tonggeret hijau | Southeast Asia | tree sap | It is one of the loudest insects. | Ia salah satu serangga paling berisik.
heteroptera | waddle | Striped shield bug | .012 | garden | bug | stink |  | Graphosoma italicum | Kepik perisai bergaris | Europe | tree sap, seeds | It makes a bad smell to keep birds away. | Ia mengeluarkan bau busuk untuk mengusir burung.
formicidae | walk | Leafcutter ant | .012 | jungle | bug |  |  | Atta cephalotes | Semut pemotong daun | Central and South America | mushrooms | It cuts leaves and grows its own mushrooms on them. | Ia memotong daun dan menanam jamur sendiri di atasnya.
vespidae | glide | Common wasp | .017 | garden | bug |  | hum | Vespula vulgaris | Tawon biasa | Europe and Asia | insects, fruit, nectar | It chews wood to build a nest of paper. | Ia mengunyah kayu untuk membuat sarang dari kertas.
anthophila | glide | Buff-tailed bumblebee | .022 | garden, steppe, farm | bug |  | hum | Bombus terrestris | Lebah gendut | Europe | nectar, pollen | It shakes flowers so that the pollen falls out. | Ia menggetarkan bunga supaya serbuk sarinya jatuh.
neuropterida | glide | Green lacewing | .02 | garden | bug |  |  | Chrysoperla carnea | Lalat jala hijau | Europe | nectar, pollen | Its young eats the little bugs that harm plants. | Anaknya memakan kutu kecil yang merusak tanaman.
adephaga | run | Green tiger beetle | .015 | steppe | bug |  |  | Cicindela campestris | Kumbang macan hijau | Europe | insects, spiders | It is one of the fastest running insects. | Ia salah satu serangga pelari tercepat.
scarabaeoidea | waddle | Dung beetle | .06 | savanna | bug |  |  | Scarabaeus sp. | Kumbang kotoran | Africa | dung | It rolls its ball backwards and can steer by the stars. | Ia menggelindingkan bolanya mundur dan bisa menentukan arah dari bintang.
curculionoidea | walk | Giraffe weevil | .025 | jungle | bug |  |  | Trachelophorus giraffa | Kumbang jerapah | Madagascar | leaves | The male uses his long neck to push other males. | Jantannya memakai leher panjangnya untuk mendorong jantan lain.
coccinellidae | waddle | Seven-spot ladybird | .008 | garden | bug |  |  | Coccinella septempunctata | Kepik tujuh titik | Europe and Asia | small insects | It eats many of the little bugs that harm plants. | Ia memakan banyak kutu kecil yang merusak tanaman.
lampyridae | glide | Common eastern firefly | .013 | garden, forest, night | bug |  |  | Photinus pyralis | Kunang-kunang | North America | small insects, worms | It blinks its light to find a friend. | Ia mengedipkan cahayanya untuk mencari pasangan.
cerambycidae | waddle | Rosalia longicorn | .08 | forest | bug |  | squeak | Rosalia alpina | Kumbang tanduk panjang alpen | Europe | dead wood, tree sap | Its feelers are longer than its body. | Antenanya lebih panjang daripada badannya.
muscidae-calliphoridae | glide | Bluebottle fly | .013 | garden | bug |  | hum | Calliphora vomitoria | Lalat biru | almost worldwide | nectar, dead animals | It tastes its food with its feet. | Ia mencicipi makanan dengan kakinya.
syrphidae | glide | Marmalade hoverfly | .012 | garden | bug |  | hum | Episyrphus balteatus | Lalat bunga marmalade | Europe and Asia | nectar, pollen | It looks like a wasp, but it cannot sting. | Ia mirip tawon, tetapi tidak bisa menyengat.
bombycoidea | flutter | Atlas moth | .24 | jungle, night | bug |  |  | Attacus atlas | Ngengat atlas | Southeast Asia | nothing | It never eats, because the grown-up moth has no real mouth. | Ia tidak pernah makan, karena ngengat dewasanya tidak punya mulut yang berfungsi.
noctuoidea | flutter | Garden tiger moth | .06 | garden, forest, night | bug |  |  | Arctia caja | Ngengat macan kebun | northern lands | nothing | It shows its orange wings to scare birds away. | Ia memamerkan sayap oranyenya untuk menakuti burung.
papilionidae | flutter | Old World swallowtail | .08 | garden, steppe | bug |  |  | Papilio machaon | Kupu-kupu ekor layang | Europe and Asia | nectar | Its wing tails look like the tail of a swallow. | Ekor sayapnya mirip ekor burung layang-layang.
pieridae | flutter | Cabbage white | .05 | garden, steppe | bug |  |  | Pieris brassicae | Kupu-kupu kubis | Europe and Asia | nectar | Its caterpillars love to eat cabbage. | Ulatnya suka makan kubis.
lycaenidae | glide | Common blue | .03 | garden, steppe | bug |  |  | Polyommatus icarus | Kupu-kupu biru | Europe and Asia | nectar | Closed wings are grey-brown, but the open wings of the male are blue. | Sayap tertutupnya cokelat keabuan, tetapi sayap terbuka jantannya biru.
nymphalidae | flutter | Monarch butterfly | .1 | garden, steppe | bug |  |  | Danaus plexippus | Kupu-kupu raja | North America | nectar | It flies thousands of kilometres to spend the winter in warm forests. | Ia terbang ribuan kilometer untuk melewati musim dingin di hutan yang hangat.
sheathbill | waddle | Snowy sheathbill | .4 | antarctic | bird |  | squeak | Chionis albus | Burung seludang salju | Antarctica | krill, eggs, dead animals | It walks among penguins to steal their food. | Ia berjalan di antara penguin untuk mencuri makanannya.
skua | waddle | Brown skua | .6 | antarctic | bird |  | laugh | Stercorarius antarcticus | Skua cokelat | Southern Ocean | fish, eggs, birds | It chases other birds until they drop their food. | Ia mengejar burung lain sampai makanannya jatuh.
snow-petrel | waddle | Snow petrel | .35 | antarctic | bird |  | squeak | Pagodroma nivea | Petrel salju | Antarctica | krill, fish, squid | It is one of the few birds that nest near the South Pole. | Ia salah satu dari sedikit burung yang bersarang dekat Kutub Selatan.
shag | waddle | Antarctic shag | .75 | antarctic | bird |  | croak | Leucocarbo bransfieldensis | Kormoran antarktika | Antarctica | fish | It has bright blue skin around its eyes. | Kulit di sekitar matanya biru cerah.
antarctic-tern | hop | Antarctic tern | .38 | antarctic | bird |  | squeak | Sterna vittata | Dara laut antarktika | Southern Ocean | small fish, krill | It dives into the sea to catch little fish. | Ia menukik ke laut untuk menangkap ikan kecil.
giant-petrel | waddle | Southern giant petrel | .9 | antarctic | bird |  | croak | Macronectes giganteus | Petrel raksasa selatan | Southern Ocean | dead animals, krill, squid | It spits smelly oil when something comes too close. | Ia menyemburkan minyak bau jika didekati.
otariidae | waddle | Antarctic fur seal | 1.8 | antarctic | hunter |  | hoot | Arctocephalus gazella | Anjing laut bulu antarktika | Southern Ocean | krill, fish, squid | It has little ears and can run on its flippers. | Ia punya telinga kecil dan bisa berlari dengan siripnya.
snowy-owl | stay | Snowy owl | .6 | arctic | bird |  | hoot | Bubo scandiacus | Burung hantu salju | Arctic | lemmings, birds | It often hunts in the daytime. | Ia sering berburu di siang hari.
ptarmigan | waddle | Rock ptarmigan | .35 | arctic, mountain | bird |  | croak | Lagopus muta | Ptarmigan batu | northern lands | leaves, seeds, berries | It has feathers on its feet, and it turns white in winter. | Kakinya berbulu, dan ia menjadi putih di musim dingin.
arctic-tern | hop | Arctic tern | .36 | arctic, coast | bird |  | squeak | Sterna paradisaea | Dara laut arktik | Arctic | small fish, insects | It flies from the Arctic to Antarctica and back every year. | Setiap tahun ia terbang dari Arktika ke Antarktika lalu kembali.
snow-bunting | hop | Snow bunting | .16 | arctic | bird |  | tweet | Plectrophenax nivalis | Bunting salju | Arctic | seeds, insects | It lines its nest with warm fur and feathers. | Ia melapisi sarangnya dengan bulu yang hangat.
snow-goose | waddle | Snow goose | .75 | arctic | bird |  | quack | Anser caerulescens | Angsa salju | North America | grass, roots, seeds | Thousands of them fly south together in autumn. | Ribuan ekor terbang ke selatan bersama di musim gugur.
eider | swim | Common eider | .6 | arctic | bird |  | hoo | Somateria mollissima | Itik eider | northern lands | clams, crabs | Its soft down keeps the eggs warm. | Bulu halusnya menghangatkan telur-telurnya.
lemming | walk | Norway lemming | .15 | arctic | small |  | squeak | Lemmus lemmus | Lemming norwegia | Europe | grass, moss | It digs tunnels under the snow. | Ia menggali terowongan di bawah salju.
ground-squirrel | run | Arctic ground squirrel | .38 | arctic | small |  | squeak | Urocitellus parryii | Tupai tanah arktik | Arctic | seeds, leaves, roots | In its long winter sleep its body gets as cold as ice. | Saat tidur musim dingin, tubuhnya menjadi sedingin es.
wolverine | walk | Wolverine | 1 | arctic, forest | hunter |  | roar | Gulo gulo | Wolverine | northern lands | small animals, dead animals | It is small for its strength: it can chase away a wolf. | Ia kecil tetapi kuat: ia bisa mengusir serigala.
macropodidae | hop | Eastern grey kangaroo | 1.6 | bush | small | leap |  | Macropus giganteus | Kanguru abu-abu timur | Australia | grass | A newborn baby is as small as a bean. | Bayi yang baru lahir sekecil kacang.
rheiformes | run | Emu | 1.7 | bush, desert | bird |  | hum | Dromaius novaehollandiae | Emu | Australia | seeds, fruit, insects | The father sits on dark green eggs. | Sang ayah mengerami telur berwarna hijau tua.
wombat | walk | Common wombat | 1 | bush | small |  | hum | Vombatus ursinus | Wombat | Australia | grass, roots | Its droppings are shaped like cubes. | Kotorannya berbentuk kubus.
quokka | hop | Quokka | .75 | bush | small | leap |  | Setonix brachyurus | Quokka | Australia | leaves, grass | It looks as if it is always smiling. | Wajahnya tampak selalu tersenyum.
numbat | walk | Numbat | .42 | bush | small |  |  | Myrmecobius fasciatus | Numbat | Australia | termites | It licks up thousands of termites every day. | Ia menjilati ribuan rayap setiap hari.
quoll | run | Eastern quoll | .6 | bush | small |  | hiss | Dasyurus viverrinus | Quoll timur | Australia | insects, small animals, fruit | It sleeps in the day and comes out at night. | Ia tidur di siang hari dan keluar di malam hari.
echidna | walk | Short-beaked echidna | .42 | bush, desert | small | curl |  | Tachyglossus aculeatus | Ekidna paruh pendek | Australia and New Guinea | ants, termites | It has fur and spines, and it lays an egg. | Ia berbulu dan berduri, dan ia bertelur.
kookaburra | hop | Laughing kookaburra | .43 | bush | bird |  | laugh | Dacelo novaeguineae | Kukabura tertawa | Australia | insects, lizards, snakes | Its call sounds like a person laughing. | Suaranya seperti orang tertawa.
galah | hop | Galah | .35 | bush | bird |  | squeak | Eolophus roseicapilla | Kakatua galah | Australia | seeds, roots | It loves to play in the rain. | Ia suka bermain di tengah hujan.
lorikeet | hop | Rainbow lorikeet | .3 | bush, city | bird |  | squeak | Trichoglossus moluccanus | Perkici pelangi | Australia | nectar, pollen, fruit | Its tongue has a little brush for licking nectar. | Lidahnya seperti sikat kecil untuk menjilat nektar.
budgerigar | hop | Budgerigar | .19 | bush, desert, city | bird |  | tweet | Melopsittacus undulatus | Parkit | Australia | seeds | Wild ones are green and yellow and fly in huge flocks. | Yang liar berwarna hijau dan kuning, dan terbang dalam kawanan besar.
fairywren | hop | Superb fairywren | .15 | bush | bird |  | tweet | Malurus cyaneus | Cikrak peri biru | Australia | insects | The male brings flower petals to his friend. | Jantannya membawakan kelopak bunga untuk pasangannya.
magpie-au | waddle | Australian magpie | .4 | bush, city | bird |  | tweet | Gymnorhina tibicen | Murai australia | Australia and New Guinea | insects, worms, lizards | It sings beautifully and remembers faces. | Nyanyiannya indah dan ia ingat wajah orang.
thorny-devil | walk | Thorny devil | .18 | desert, bush | reptile | shake |  | Moloch horridus | Kadal iblis berduri | Australia | ants | It drinks with its skin: water runs along it to its mouth. | Ia minum lewat kulit: air mengalir di kulitnya sampai ke mulut.
perentie | walk | Perentie | 2 | desert, bush | reptile |  | hiss | Varanus giganteus | Biawak perentie | Australia | lizards, snakes, birds | It is the biggest lizard of Australia. | Ia kadal terbesar di Australia.
carpet-python | slither | Carpet python | 2 | bush | reptile |  | hiss | Morelia spilota | Sanca karpet | Australia and New Guinea | small animals, birds | Its pattern looks like a carpet. | Polanya mirip karpet.
taipan | slither | Inland taipan | 1.8 | desert, bush | reptile |  | hiss | Oxyuranus microlepidotus | Taipan pedalaman | Australia | mice | It has the strongest venom of all snakes, but it is shy. | Bisanya paling kuat di antara semua ular, tetapi ia pemalu.
marmot | walk | Alpine marmot | .65 | mountain | small |  | squeak | Marmota marmota | Marmut alpen | Europe | grass, flowers | It whistles loudly to warn its family. | Ia bersiul keras untuk memperingatkan keluarganya.
pika | hop | American pika | .18 | mountain | small |  | squeak | Ochotona princeps | Pika amerika | North America | grass, flowers | It dries flowers in the sun and stores them for winter. | Ia menjemur bunga dan menyimpannya untuk musim dingin.
monal | waddle | Himalayan monal | .7 | mountain | bird |  | squeak | Lophophorus impejanus | Kuau himalaya | Himalayas | roots, insects, seeds | It digs in the snow with its beak. | Ia menggali salju dengan paruhnya.
golden-pheasant | waddle | Golden pheasant | 1 | mountain, forest | bird |  | squeak | Chrysolophus pictus | Kuau emas | China | seeds, leaves, insects | The male spreads his collar like a fan. | Jantannya membuka kerahnya seperti kipas.
chough | hop | Alpine chough | .38 | mountain | bird |  | squeak | Pyrrhocorax graculus | Gagak alpen | Europe and Asia | insects, fruit, seeds | It nests higher than almost any other bird. | Ia bersarang lebih tinggi daripada hampir semua burung.
wallcreeper | hop | Wallcreeper | .16 | mountain | bird |  | tweet | Tichodroma muraria | Perayap tebing | Europe and Asia | insects, spiders | It climbs up steep rock walls. | Ia memanjat dinding batu yang curam.
spectacled-bear | walk | Spectacled bear | 1.6 | mountain | hunter |  | hum | Tremarctos ornatus | Beruang berkacamata | South America | fruit, leaves, bark | It looks as if it wears glasses. | Ia tampak seperti memakai kacamata.
snow-monkey | waddle | Japanese macaque | .6 | mountain, forest | monkey |  | hoo | Macaca fuscata | Monyet salju | Japan | fruit, bark, leaves | In winter it takes a warm bath in hot springs. | Di musim dingin ia mandi di mata air panas.
golden-monkey | waddle | Golden snub-nosed monkey | 1 | mountain | monkey |  | hoo | Rhinopithecus roxellana | Monyet emas berhidung pesek | China | lichen, leaves, bark | Its blue face has almost no nose. | Wajahnya biru dan hidungnya hampir tidak ada.
gelada | waddle | Gelada | .9 | mountain | monkey |  | hum | Theropithecus gelada | Gelada | East Africa | grass | It is the only monkey that eats mostly grass. | Ia satu-satunya monyet yang makanan utamanya rumput.
markhor | walk | Markhor | 1.7 | mountain | hoof | leap | laugh | Capra falconeri | Markhor | Asia | grass, leaves | Its long horns twist like a screw. | Tanduk panjangnya berpilin seperti sekrup.
chamois | walk | Alpine chamois | 1.2 | mountain | hoof | leap | squeak | Rupicapra rupicapra | Chamois alpen | Europe | grass, leaves | It can jump two metres high on steep rocks. | Ia bisa melompat dua meter di batu curam.
sand-cat | walk | Sand cat | .8 | desert | hunter |  | hiss | Felis margarita | Kucing pasir | Africa and Asia | mice, lizards, insects | It has furry feet, so the hot sand does not hurt. | Kakinya berbulu, jadi pasir panas tidak menyakitinya.
horned-lizard | walk | Texas horned lizard | .1 | desert | reptile | spray |  | Phrynosoma cornutum | Kadal bertanduk texas | North America | ants | It can squirt blood from its eyes to scare enemies. | Ia bisa menyemprotkan darah dari matanya untuk menakuti musuh.
collared-lizard | run | Common collared lizard | .3 | desert | reptile |  |  | Crotaphytus collaris | Kadal berkalung | North America | insects, lizards | It can run on its back legs. | Ia bisa berlari dengan kaki belakangnya.
sidewinder | slither | Sidewinder | .6 | desert | reptile | shake | rattle | Crotalus cerastes | Ular sidewinder | North America | mice, lizards | It moves sideways over the hot sand. | Ia bergerak menyamping di atas pasir panas.
elf-owl | stay | Elf owl | .14 | desert | bird |  | hoot | Micrathene whitneyi | Burung hantu peri | North America | insects, scorpions | It is one of the smallest owls and sleeps in a cactus. | Ia salah satu burung hantu terkecil dan tidur di dalam kaktus.
quail | run | Gambel's quail | .26 | desert | bird |  | hoo | Callipepla gambelii | Puyuh gambel | North America | seeds, leaves | The chicks run behind their parents in a line. | Anak-anaknya berlari berbaris di belakang induknya.
addax | walk | Addax | 1.7 | desert | hoof |  | hum | Addax nasomaculatus | Addax | North Africa | grass, leaves | It almost never drinks: it gets water from plants. | Ia hampir tidak pernah minum: airnya didapat dari tumbuhan.
peccary | walk | Collared peccary | 1 | desert, jungle | hoof | stink | hum | Dicotyles tajacu | Pekari berkalung | the Americas | cactus, roots, fruit | It eats cactus, spines and all. | Ia makan kaktus beserta durinya.
oystercatcher | walk | Eurasian oystercatcher | .43 | coast | bird |  | squeak | Haematopus ostralegus | Kedidir belang | Europe and Asia | clams, worms | Its strong beak opens shells. | Paruhnya yang kuat bisa membuka kerang.
cormorant | waddle | Great cormorant | .9 | coast, river | bird |  | croak | Phalacrocorax carbo | Pecuk padi besar | almost worldwide | fish | It holds its wings open to dry them. | Ia membentangkan sayapnya untuk mengeringkannya.
razorbill | waddle | Razorbill | .4 | coast | bird |  | croak | Alca torda | Alca paruh pisau | North Atlantic | small fish | Its egg is laid on bare rock. | Telurnya diletakkan langsung di atas batu.
turnstone | run | Ruddy turnstone | .24 | coast | bird |  | squeak | Arenaria interpres | Trinil pembalik batu | almost worldwide | insects, crabs, snails | It turns stones over to find food. | Ia membalik batu untuk mencari makanan.
black-headed-gull | waddle | Black-headed gull | .38 | coast, river, city | bird |  | laugh | Chroicocephalus ridibundus | Camar kepala hitam | Europe and Asia | insects, worms, fish | Its head is brown in summer and white in winter. | Kepalanya cokelat di musim panas dan putih di musim dingin.
pelecanidae | swim | Brown pelican | 1.2 | coast | bird |  |  | Pelecanus occidentalis | Pelikan cokelat | the Americas | fish | It dives into the sea from high in the air. | Ia menukik ke laut dari tempat tinggi.
mute-swan | swim | Mute swan | 1.5 | river | bird |  | hiss | Cygnus olor | Angsa putih | Europe and Asia | water plants, grass | Small babies ride on their mother's back. | Anak-anaknya yang kecil naik di punggung induknya.
black-swan | swim | Black swan | 1.3 | river | bird |  | trumpet | Cygnus atratus | Angsa hitam | Australia | water plants | It is black all over, but its wing tips are white. | Seluruh tubuhnya hitam, tetapi ujung sayapnya putih.
canada-goose | waddle | Canada goose | 1 | river, steppe, city | bird |  | trumpet | Branta canadensis | Angsa kanada | North America | grass, seeds | A flock flies in the shape of a V. | Kawanannya terbang membentuk huruf V.
mandarin-duck | swim | Mandarin duck | .45 | river | bird |  | quack | Aix galericulata | Bebek mandarin | East Asia | seeds, acorns, insects | Babies jump from their nest high in a tree. | Anak-anaknya melompat dari sarang yang tinggi di pohon.
moorhen | walk | Common moorhen | .34 | river | bird |  | squeak | Gallinula chloropus | Mandar batu | Europe and Africa | water plants, insects, snails | Older chicks help to feed the new babies. | Anak yang lebih tua ikut memberi makan adiknya.
jacana | walk | Northern jacana | .24 | river | bird |  | squeak | Jacana spinosa | Jacana utara | Central America | insects, seeds | It walks on floating leaves with its long toes. | Ia berjalan di atas daun terapung dengan jari kakinya yang panjang.
white-stork | walk | White stork | 1.05 | river, steppe, farm, city | bird |  | rattle | Ciconia ciconia | Bangau putih | Europe and Africa | frogs, insects, mice | It says hello by clapping its beak. | Ia menyapa dengan mengetukkan paruhnya.
great-egret | walk | Great egret | .95 | river, coast, farm | bird |  | croak | Ardea alba | Kuntul besar | almost worldwide | fish, frogs, insects | It stands very still and then catches a fish quickly. | Ia berdiri diam lalu menangkap ikan dengan cepat.
spoonbill | walk | Roseate spoonbill | .8 | river, coast | bird |  | croak | Platalea ajaja | Ibis sendok merah muda | the Americas | shrimp, small fish, insects | It swings its spoon beak from side to side in the water. | Ia mengayunkan paruh sendoknya ke kiri dan kanan di air.
otter | run | Eurasian otter | 1.1 | river | hunter |  | squeak | Lutra lutra | Berang-berang eurasia | Europe and Asia | fish, frogs, crayfish | It closes its ears and nose under water. | Ia menutup telinga dan hidungnya di dalam air.
giant-otter | run | Giant otter | 1.6 | river | hunter |  | squeak | Pteronura brasiliensis | Berang-berang raksasa | South America | fish, crabs | Every one has its own white patch on its throat. | Setiap ekor punya bercak putih sendiri di lehernya.
coypu | walk | Coypu | .85 | river | small |  | hum | Myocastor coypus | Nutria | South America | water plants, roots | It has bright orange front teeth. | Gigi depannya berwarna oranye cerah.
anaconda | slither | Green anaconda | 5 | river, jungle | reptile |  | hiss | Eunectes murinus | Anakonda hijau | South America | fish, birds, capybaras | It is the heaviest snake in the world. | Ia ular terberat di dunia.
hippo | walk | Pygmy hippopotamus | 1.7 | jungle, river | hoof |  | hum | Choeropsis liberiensis | Kuda nil kerdil | West Africa | leaves, fruit | Its skin makes a pink juice that protects it. | Kulitnya mengeluarkan cairan merah muda yang melindunginya.
toucan | hop | Toco toucan | .6 | jungle | bird |  | croak | Ramphastos toco | Tukan toco | South America | fruit, insects, eggs | Its huge beak is light and helps it to stay cool. | Paruh besarnya ringan dan membantunya tetap sejuk.
quetzal | hop | Resplendent quetzal | .95 | jungle, mountain | bird |  | hoo | Pharomachrus mocinno | Quetzal | Central America | fruit, insects, frogs | The tail feathers of the male are longer than his body. | Bulu ekor jantannya lebih panjang daripada badannya.
psittacoidea | fly | Blue-and-yellow macaw | .85 | jungle | bird |  | squeak | Ara ararauna | Makaw biru-kuning | South America | nuts, seeds, fruit | A pair stays together for life. | Pasangannya hidup bersama seumur hidup.
psittacoidea | fly | Hyacinth macaw | 1 | jungle | bird |  | squeak | Anodorhynchus hyacinthinus | Makaw hyacinth | South America | nuts, fruit | It is the longest parrot, and it can crack a coconut. | Ia burung nuri terpanjang, dan bisa memecahkan kelapa.
hoatzin | hop | Hoatzin | .65 | jungle, river | bird | stink | croak | Opisthocomus hoazin | Hoatzin | South America | leaves | Its chicks have claws on their wings for climbing. | Anaknya punya cakar di sayap untuk memanjat.
cock-of-the-rock | hop | Guianan cock-of-the-rock | .3 | jungle | bird |  | croak | Rupicola rupicola | Burung batu guyana | South America | fruit | The males dance together on the forest floor. | Para jantan menari bersama di lantai hutan.
crowned-pigeon | waddle | Victoria crowned pigeon | .74 | jungle | bird |  | hoo | Goura victoria | Mambruk victoria | New Guinea | fruit, seeds | It is as big as a turkey and wears a lace crown. | Ia sebesar kalkun dan memakai mahkota seperti renda.
bali-myna | hop | Bali myna | .25 | jungle | bird |  | tweet | Leucopsar rothschildi | Jalak bali | Bali | fruit, insects | In nature it lives only on Bali. | Di alam, ia hanya hidup di Bali.
junglefowl | waddle | Red junglefowl | .7 | jungle | bird |  | trumpet | Gallus gallus | Ayam hutan merah | Southeast Asia | seeds, insects, fruit | All chickens come from this bird. | Semua ayam kampung berasal dari burung ini.
grey-parrot | hop | Grey parrot | .33 | jungle | bird |  | squeak | Psittacus erithacus | Nuri abu-abu afrika | Central Africa | nuts, fruit, seeds | It is very clever and can copy words. | Ia sangat pintar dan bisa menirukan kata.
tamarin | hop | Golden lion tamarin | .6 | jungle | monkey |  | squeak | Leontopithecus rosalia | Tamarin singa emas | South America | fruit, insects | The father carries the babies on his back. | Sang ayah menggendong bayinya di punggung.
squirrel-monkey | hop | Common squirrel monkey | .7 | jungle | monkey |  | squeak | Saimiri sciureus | Monyet tupai | South America | insects, fruit | It lives in big, noisy groups. | Ia hidup dalam kelompok besar yang ramai.
howler | waddle | Red howler monkey | 1.1 | jungle | monkey |  | roar | Alouatta seniculus | Monyet pelolong merah | South America | leaves, fruit | Its call can be heard kilometres away. | Suaranya terdengar sampai berkilo-kilometer.
proboscis-monkey | waddle | Proboscis monkey | 1.4 | jungle | monkey |  | trumpet | Nasalis larvatus | Bekantan | Borneo | leaves, fruit, seeds | It has a very big nose and swims well. | Hidungnya sangat besar dan ia pandai berenang.
crested-macaque | waddle | Celebes crested macaque | .55 | jungle | monkey |  | hoo | Macaca nigra | Yaki | Sulawesi | fruit, insects, leaves | It smacks its lips to say: let us be friends. | Ia mengecapkan bibir untuk berkata: mari berteman.
tree-python | slither | Green tree python | 1.6 | jungle | reptile |  | hiss | Morelia viridis | Sanca hijau | New Guinea | small animals, lizards | Babies are yellow or red and turn green later. | Anaknya kuning atau merah, lalu berubah hijau.
reticulated-python | slither | Reticulated python | 5.5 | jungle, cave | reptile |  | hiss | Malayopython reticulatus | Sanca kembang | Southeast Asia | small animals, wild pigs, birds | It is the longest snake in the world. | Ia ular terpanjang di dunia.
coral-snake | slither | Eastern coral snake | .7 | forest | reptile |  | hiss | Micrurus fulvius | Ular cabai timur | North America | snakes, lizards | Its bright rings say: I am venomous! | Gelang cerahnya berkata: aku berbisa!
king-cobra | slither | King cobra | 4 | jungle | reptile |  | hiss | Ophiophagus hannah | King kobra | Asia | snakes | It is the only snake that builds a nest of leaves. | Ia satu-satunya ular yang membuat sarang dari daun.
basilisk | run | Green basilisk | .7 | jungle, river | reptile |  |  | Basiliscus plumifrons | Basilisk hijau | Central America | insects, fruit, small animals | It can run across water. | Ia bisa berlari di atas air.
dendrobatidae | hop | Blue poison dart frog | .04 | jungle | reptile |  | tweet | Dendrobates tinctorius "azureus" | Katak panah beracun biru | South America | ants, insects | The father carries the tadpoles on his back. | Sang ayah menggendong berudunya di punggung.
dendrobatidae | hop | Golden poison frog | .05 | jungle | reptile |  | tweet | Phyllobates terribilis | Katak panah emas | South America | ants, insects | It is one of the most poisonous animals. | Ia salah satu hewan paling beracun.
coati | walk | South American coati | 1.1 | jungle, forest | hunter |  | squeak | Nasua nasua | Koati amerika selatan | South America | fruit, insects | It holds its tail up like a flag. | Ia mengangkat ekornya seperti bendera.
agouti | run | Central American agouti | .5 | jungle | small |  | squeak | Dasyprocta punctata | Aguti | Central America | fruit, nuts, seeds | It buries nuts, and some of them grow into trees. | Ia mengubur kacang, dan sebagian tumbuh menjadi pohon.
binturong | walk | Binturong | 1.5 | jungle, night | hunter |  | hum | Arctictis binturong | Binturong | Southeast Asia | fruit, small animals | It smells like popcorn. | Baunya seperti berondong jagung.
ocelot | walk | Ocelot | 1.2 | jungle, night | hunter | leap | hiss | Leopardus pardalis | Oselot | the Americas | mice, birds, lizards | Every ocelot has its own pattern. | Setiap oselot punya pola sendiri.
nymphalidae | flutter | Common blue morpho | .13 | jungle | bug |  |  | Morpho peleides | Kupu-kupu morpho biru | Central and South America | fruit, tree sap | Its wings have no blue colour: tiny scales make the light blue. | Sayapnya tidak berpigmen biru: sisik kecilnya memantulkan cahaya biru.
papilionidae | flutter | Common green birdwing | .17 | jungle | bug |  |  | Ornithoptera priamus | Kupu-kupu sayap burung hijau | Australia and New Guinea | nectar | It flies high among the trees like a small bird. | Ia terbang tinggi di antara pohon seperti burung kecil.
hercules-beetle | waddle | Hercules beetle | .16 | jungle | bug |  | hiss | Dynastes hercules | Kumbang hercules | Central and South America | fruit, tree sap | The males fight with their long horns. | Para jantan bertarung dengan tanduk panjangnya.
jewel-beetle | waddle | Japanese jewel beetle | .04 | forest, garden | bug |  |  | Chrysochroa fulgidissima | Kumbang permata jepang | East Asia | leaves | Long ago people decorated a shrine with its shiny wings. | Dahulu orang menghias kuil kecil dengan sayapnya yang berkilau.
vervet | hop | Vervet monkey | .9 | savanna | monkey |  | squeak | Chlorocebus pygerythrus | Monyet vervet | Africa | fruit, leaves, seeds | It has different calls for eagles, snakes and leopards. | Ia punya suara berbeda untuk elang, ular, dan macan tutul.
baboon | waddle | Olive baboon | 1.2 | savanna | monkey |  | hoo | Papio anubis | Babun zaitun | Africa | grass, fruit, insects | Friends clean each other's fur. | Sesama teman saling membersihkan bulu.
roller | hop | Lilac-breasted roller | .37 | savanna | bird |  | croak | Coracias caudatus | Tiong-lampu dada ungu | Africa | insects, lizards | It rolls and tumbles in the air to impress. | Ia berguling di udara untuk memikat pasangan.
guineafowl | run | Helmeted guineafowl | .55 | savanna, farm | bird |  | rattle | Numida meleagris | Ayam mutiara | Africa | seeds, insects, roots | A bone on its head looks like a helmet. | Tulang di kepalanya mirip helm.
crowned-crane | walk | Grey crowned crane | 1.05 | savanna, river | bird |  | trumpet | Balearica regulorum | Jenjang mahkota kelabu | Africa | seeds, insects, frogs | It dances, bows and jumps with its friends. | Ia menari, membungkuk, dan melompat bersama temannya.
superb-starling | hop | Superb starling | .19 | savanna | bird |  | tweet | Lamprotornis superbus | Jalak superba | East Africa | insects, fruit | The whole family helps to feed the chicks. | Seluruh keluarga ikut memberi makan anaknya.
oxpecker | hop | Red-billed oxpecker | .2 | savanna | bird |  | tweet | Buphagus erythrorynchus | Jalak kerbau paruh merah | Africa | ticks, insects | It rides on big animals and eats their ticks. | Ia menumpang di hewan besar dan memakan kutunya.
ground-hornbill | walk | Southern ground hornbill | 1.1 | savanna | bird |  | hoo | Bucorvus leadbeateri | Rangkong tanah selatan | Southern Africa | insects, snakes, lizards | It has long eyelashes and a deep, booming voice. | Bulu matanya panjang dan suaranya dalam bergema.
black-mamba | slither | Black mamba | 2.8 | savanna | reptile |  | hiss | Dendroaspis polylepis | Mamba hitam | Africa | small animals, birds | Its skin is grey, but its mouth is black inside. | Kulitnya kelabu, tetapi bagian dalam mulutnya hitam.
rainbow-agama | run | Red-headed agama | .3 | savanna | reptile |  |  | Agama agama | Agama kepala merah | Africa | insects | The male does push-ups to show how strong he is. | Jantannya melakukan push-up untuk memamerkan kekuatannya.
honey-badger | walk | Honey badger | .9 | savanna, desert | hunter | stink | rattle | Mellivora capensis | Musang madu (ratel) | Africa and Asia | honey, small animals, snakes | It is very brave, and its skin is thick. | Ia sangat berani, dan kulitnya tebal.
banded-mongoose | run | Banded mongoose | .6 | savanna | hunter |  | squeak | Mungos mungo | Garangan belang | Africa | beetles, insects, eggs | It throws eggs against a stone to break them. | Ia melempar telur ke batu supaya pecah.
bat-eared-fox | run | Bat-eared fox | .8 | savanna, desert | hunter |  | howl | Otocyon megalotis | Rubah telinga kelelawar | Africa | termites, beetles | Its huge ears hear insects under the ground. | Telinga besarnya mendengar serangga di bawah tanah.
dikdik | run | Kirk's dik-dik | .65 | savanna | hoof | leap | squeak | Madoqua kirkii | Dik-dik kirk | East Africa | leaves, fruit | It is a tiny antelope, no taller than a small dog. | Ia antelop mungil, tidak lebih tinggi daripada anjing kecil.
burrowing-owl | stay | Burrowing owl | .24 | steppe, desert | bird |  | hiss | Athene cunicularia | Burung hantu liang | the Americas | insects, mice | It lives in a hole in the ground. | Ia tinggal di dalam lubang di tanah.
prairie-dog | walk | Black-tailed prairie dog | .4 | steppe | small |  | squeak | Cynomys ludovicianus | Anjing padang rumput | North America | grass, seeds | It greets its family with a kiss. | Ia menyapa keluarganya dengan ciuman.
hamster | walk | European hamster | .28 | steppe | small |  | squeak | Cricetus cricetus | Hamster eropa | Europe and Asia | seeds, roots, insects | It carries food home in its cheeks. | Ia membawa pulang makanan di pipinya.
ferret | run | Black-footed ferret | .55 | steppe | hunter |  | squeak | Mustela nigripes | Ferret kaki hitam | North America | prairie dogs | It almost disappeared, but people saved it. | Ia hampir punah, tetapi manusia menyelamatkannya.
pallas-cat | walk | Pallas's cat | .8 | steppe, mountain | hunter |  | hiss | Otocolobus manul | Kucing pallas | Asia | small mammals, birds | It has round pupils and very thick fur. | Pupil matanya bulat dan bulunya sangat tebal.
hoopoe | hop | Eurasian hoopoe | .28 | steppe, savanna | bird | stink | hoo | Upupa epops | Hupo | Africa and Asia | insects, worms | It opens its crown like a fan. | Ia membuka mahkotanya seperti kipas.
bustard | walk | Great bustard | 1 | steppe | bird |  | hum | Otis tarda | Kalkun padang besar | Europe and Asia | leaves, seeds, insects | It is one of the heaviest birds that can fly. | Ia salah satu burung terberat yang bisa terbang.
skylark | hop | Eurasian skylark | .18 | steppe, garden | bird |  | tweet | Alauda arvensis | Branjangan langit | Europe and Asia | seeds, insects | It sings while it flies high in the sky. | Ia bernyanyi sambil terbang tinggi di langit.
prairie-chicken | waddle | Greater prairie chicken | .43 | steppe | bird |  | hoo | Tympanuchus cupido | Ayam prairie besar | North America | seeds, leaves, insects | The male blows up orange balloons on his neck. | Jantannya menggembungkan balon oranye di lehernya.
corn-snake | slither | Corn snake | 1.2 | forest, steppe | reptile |  | hiss | Pantherophis guttatus | Ular jagung | North America | mice, lizards | It has no venom: it hugs its food tightly. | Ia tidak berbisa: ia melilit makanannya erat-erat.
cavy | run | Brazilian guinea pig | .27 | steppe | small |  | squeak | Cavia aperea | Marmut liar brasil | South America | grass | It is a close cousin of the guinea pig at home. | Ia kerabat dekat marmut peliharaan.
chipmunk | hop | Eastern chipmunk | .26 | forest, garden | small |  | squeak | Tamias striatus | Tupai belang timur | North America | nuts, seeds, mushrooms | It fills its cheeks until they are as big as its head. | Ia mengisi pipinya sampai sebesar kepalanya.
pine-marten | run | European pine marten | .75 | forest | hunter |  | squeak | Martes martes | Marten pinus | Europe | small animals, berries, birds | It jumps from tree to tree. | Ia melompat dari pohon ke pohon.
wild-turkey | walk | Wild turkey | 1.1 | forest | bird |  | laugh | Meleagris gallopavo | Kalkun liar | North America | nuts, seeds, insects | It can fly, and it sleeps in trees. | Ia bisa terbang, dan tidur di atas pohon.
cardinal | hop | Northern cardinal | .22 | forest, garden | bird |  | tweet | Cardinalis cardinalis | Kardinal merah | North America | seeds, fruit, insects | The male is red, and the female is soft brown. | Jantannya merah, dan betinanya cokelat lembut.
bald-eagle | waddle | Bald eagle | .9 | river, coast, forest | bird |  | squeak | Haliaeetus leucocephalus | Elang botak | North America | fish, birds | It is not bald: its head has white feathers. | Ia tidak botak: kepalanya berbulu putih.
crossbill | hop | Red crossbill | .17 | forest | bird |  | tweet | Loxia curvirostra | Burung paruh silang | northern lands | seeds | Its crossed beak opens pine cones. | Paruhnya yang bersilang bisa membuka buah pinus.
magpie | hop | Eurasian magpie | .48 | forest, garden, farm, city | bird |  | rattle | Pica pica | Murai eurasia | Europe and Asia | insects, seeds, eggs | It is so clever that it knows itself in a mirror. | Ia sangat pintar sampai mengenali dirinya di cermin.
capercaillie | waddle | Western capercaillie | .85 | forest | bird |  | rattle | Tetrao urogallus | Kaperkaili barat | Europe and Asia | leaves, berries | In winter it eats pine needles. | Di musim dingin ia makan daun jarum pinus.
waxwing | hop | Bohemian waxwing | .2 | forest | bird |  | tweet | Bombycilla garrulus | Burung sayap lilin | northern lands | berries, insects | Red drops on its wings look like wax. | Titik merah di sayapnya mirip tetesan lilin.
bullfinch | hop | Eurasian bullfinch | .16 | forest, garden | bird |  | tweet | Pyrrhula pyrrhula | Bullfinch eurasia | Europe and Asia | seeds, flowers | The male has a rosy red chest. | Dada jantannya merah merona.
raven | hop | Common raven | .63 | forest, mountain, arctic | bird |  | croak | Corvus corax | Gagak raven | northern lands | dead animals, insects, seeds | It is one of the cleverest birds and loves to play. | Ia salah satu burung terpintar dan suka bermain.
tawny-owl | stay | Tawny owl | .4 | forest, night | bird |  | hoot | Strix aluco | Burung hantu kuning kecokelatan | Europe and Asia | mice, birds, frogs | Two owls make the famous sound together: one calls, one answers. | Suara terkenalnya dibuat berdua: satu memanggil, satu menjawab.
grey-squirrel | hop | Eastern grey squirrel | .48 | forest, garden, city | small | leap | squeak | Sciurus carolinensis | Bajing abu-abu timur | North America | nuts, acorns, seeds | It buries thousands of nuts for the winter. | Ia mengubur ribuan kacang untuk musim dingin.
sika | walk | Sika deer | 1.5 | forest | hoof | leap | squeak | Cervus nippon | Rusa sika | East Asia | grass, leaves, bark | Its white spots shine in summer. | Bintik putihnya tampak jelas di musim panas.
roe-deer | walk | European roe deer | 1.2 | forest | hoof | leap | squeak | Capreolus capreolus | Rusa roe | Europe | leaves, grass, berries | It barks like a dog when it is scared. | Ia menyalak seperti anjing saat kaget.
adder | slither | Common adder | .65 | forest | reptile |  | hiss | Vipera berus | Ular beludak eropa | Europe and Asia | mice, lizards | It has a dark zigzag on its back. | Punggungnya bergaris zigzag gelap.
fire-salamander | walk | Fire salamander | .2 | forest, mountain, cave | reptile |  |  | Salamandra salamandra | Salamander api | Europe | worms, insects, snails | Its yellow spots warn that it is poisonous. | Bintik kuningnya memperingatkan bahwa ia beracun.
ranidae | hop | Common frog | .09 | garden, forest | reptile |  | croak | Rana temporaria | Katak rumput eropa | Europe | insects, snails, worms | It lays thousands of eggs that look like jelly. | Ia bertelur ribuan butir yang mirip agar-agar.
blackbird | hop | Common blackbird | .26 | garden, forest, city | bird |  | tweet | Turdus merula | Anis hitam eropa | Europe | worms, insects, berries | It listens and looks for worms on the lawn. | Ia mencari cacing di rumput dengan melihat dan mendengar.
blue-tit | hop | Eurasian blue tit | .12 | garden, forest, city | bird |  | tweet | Cyanistes caeruleus | Gelatik biru | Europe | insects, seeds | It can hang upside down to eat. | Ia bisa makan sambil bergantung terbalik.
wren | hop | Eurasian wren | .1 | garden, forest | bird |  | tweet | Troglodytes troglodytes | Cikrakit eurasia | Europe and Asia | insects, spiders | It is tiny, but its song is very loud. | Ia mungil, tetapi nyanyiannya sangat keras.
mole | walk | European mole | .14 | garden, farm | small |  |  | Talpa europaea | Tikus tanah eropa | Europe | worms, insects | It digs tunnels with hands like shovels. | Ia menggali terowongan dengan tangan seperti sekop.
stag-beetle | waddle | European stag beetle | .075 | forest, garden | bug |  |  | Lucanus cervus | Kumbang rusa eropa | Europe | tree sap | The big jaws of the male are for wrestling. | Rahang besar jantannya dipakai untuk bergulat.
rose-chafer | waddle | Rose chafer | .02 | garden | bug |  |  | Cetonia aurata | Kumbang mawar | Europe | flowers, pollen | It shines like green metal. | Ia berkilau seperti logam hijau.
pieridae | flutter | Common brimstone | .06 | garden, forest | bug |  |  | Gonepteryx rhamni | Kupu-kupu kuning belerang | Europe and Asia | nectar | It sleeps through the winter among the leaves. | Ia tidur sepanjang musim dingin di antara daun.
free-tailed-bat | fly | Mexican free-tailed bat | .3 | cave, night | small |  | squeak | Tadarida brasiliensis | Kelelawar ekor bebas meksiko | the Americas | moths, insects | Millions of them live together in one cave. | Jutaan ekor hidup bersama dalam satu gua.
bumblebee-bat | fly | Bumblebee bat | .15 | cave | small |  | squeak | Craseonycteris thonglongyai | Kelelawar lebah | Southeast Asia | insects | It is one of the smallest mammals, as small as a big bumblebee. | Ia salah satu mamalia terkecil, sekecil lebah besar.
egyptian-bat | hang | Egyptian fruit bat | .15 | cave, night | small |  | squeak | Rousettus aegyptiacus | Codot mesir | Africa and Asia | fruit | It clicks with its tongue to find its way in the dark. | Ia mendecakkan lidah untuk mencari jalan dalam gelap.
ghost-bat | fly | Ghost bat | .5 | cave, bush | small |  | squeak | Macroderma gigas | Kelelawar hantu | Australia | mice, lizards, insects | Its wings are so pale that it looks like a little ghost. | Sayapnya pucat sekali sampai ia tampak seperti hantu kecil.
little-brown-bat | fly | Little brown bat | .25 | cave, night | small |  | squeak | Myotis lucifugus | Kelelawar cokelat kecil | North America | insects | It catches hundreds of insects in one hour. | Ia menangkap ratusan serangga dalam satu jam.
big-eared-bat | fly | Townsend's big-eared bat | .3 | cave, desert | small | curl | squeak | Corynorhinus townsendii | Kelelawar telinga besar townsend | North America | moths | When it sleeps it rolls up its ears like horns. | Saat tidur ia menggulung telinganya seperti tanduk.
long-eared-bat | hang | Brown long-eared bat | .05 | cave, night | small |  | squeak | Plecotus auritus | Kelelawar telinga panjang cokelat | Europe and Asia | moths, insects | It can hear a ladybird walk on a leaf. | Ia bisa mendengar kepik berjalan di atas daun.
spotted-bat | fly | Spotted bat | .35 | night, desert | small |  | squeak | Euderma maculatum | Kelelawar totol | North America | moths | It has pink ears as long as its body. | Telinganya merah muda dan hampir sepanjang badannya.
white-bat | hang | Honduran white bat | .045 | jungle, night | small |  | squeak | Ectophylla alba | Kelelawar putih honduras | Central America | fruit | It folds a big leaf into a tent to sleep in. | Ia melipat daun besar menjadi tenda untuk tidur.
bulldog-bat | fly | Greater bulldog bat | .6 | cave, river, night | small |  | squeak | Noctilio leporinus | Kelelawar pemancing | Central and South America | fish, insects | It catches fish with its long claws. | Ia menangkap ikan dengan cakarnya yang panjang.
straw-bat | fly | Straw-coloured fruit bat | .8 | night, savanna | small |  | squeak | Eidolon helvum | Kalong jerami | Africa | fruit, nectar | Millions of them fly together to find ripe fruit. | Jutaan ekor terbang bersama mencari buah matang.
pipistrelle | fly | Common pipistrelle | .22 | night, garden, city | small |  | squeak | Pipistrellus pipistrellus | Kelelawar pipistrelle | Europe and Asia | insects | It weighs no more than a small coin. | Beratnya tidak lebih dari sekeping koin kecil.
painted-bat | fly | Painted bat | .2 | jungle, night | small |  | squeak | Kerivoula picta | Lenawai batik | Asia | insects, spiders | Its orange and black wings look like dry leaves. | Sayapnya oranye dan hitam, mirip daun kering.
olm | swim | Olm | .28 | cave | reptile |  |  | Proteus anguinus | Olm | Europe | snails, insects | It cannot see, and it can live for years without food. | Ia tidak bisa melihat, dan bisa hidup bertahun-tahun tanpa makan.
texas-salamander | swim | Texas blind salamander | .12 | cave | reptile |  |  | Eurycea rathbuni | Salamander buta texas | North America | snails, shrimp | It breathes with red feathery gills. | Ia bernapas dengan insang merah seperti bulu.
cave-salamander | walk | Cave salamander | .16 | cave, forest | reptile |  |  | Eurycea lucifuga | Salamander gua | North America | insects, spiders | It holds on to wet rocks with its tail. | Ia berpegangan pada batu basah dengan ekornya.
swiftlet | fly | White-nest swiftlet | .28 | cave, jungle | bird |  | tweet | Aerodramus fuciphagus | Walet sarang putih | Southeast Asia | insects | It builds its nest from its own spit. | Ia membuat sarang dari air liurnya sendiri.
oilbird | waddle | Oilbird | .47 | cave, jungle, night | bird |  | rattle | Steatornis caripensis | Burung minyak | South America | fruit | It clicks like a bat to find its way in a dark cave. | Ia berdecak seperti kelelawar untuk mencari jalan di gua gelap.
cave-swallow | fly | Cave swallow | .3 | cave | bird |  | tweet | Petrochelidon fulva | Layang-layang gua | the Americas | insects | It sticks a nest of mud on the cave wall. | Ia menempelkan sarang lumpur di dinding gua.
cave-racer | slither | Beauty rat snake | 1.8 | cave, jungle | reptile |  | hiss | Elaphe taeniura | Ular tikus ekor belang | Asia | small animals, birds | Some of them live in caves and catch bats. | Sebagian hidup di gua dan menangkap kelelawar.
whip-spider | walk | Giant whip spider | .2 | cave, jungle | bug |  |  | Damon diadema | Laba-laba cambuk raksasa | Africa | insects | It feels its way in the dark with two very long front legs. | Ia meraba jalan dalam gelap dengan dua kaki depan yang sangat panjang.
camel-cricket | hop | Camel cricket | .05 | cave, garden | bug | leap |  | Tachycines asynamorus | Jangkrik unta | Asia | plants, small insects | It has a hump like a camel and no wings. | Punggungnya bungkuk seperti unta, dan ia tidak bersayap.
cave-weta | hop | Waitomo cave weta | .15 | cave | bug | leap |  | Pachyrhamma waitomoensis | Weta gua waitomo | New Zealand | plants, small insects | Its legs are so long that it sees with its feelers. | Kakinya sangat panjang, dan ia meraba dunia dengan sungutnya.
cave-spider | walk | European cave spider | .06 | cave | bug |  |  | Meta menardi | Laba-laba gua eropa | Europe | insects, snails | It hangs its eggs in a white silk drop. | Ia menggantung telurnya dalam kantong sutra putih.
fungus-glowworm | hang | New Zealand glowworm | .03 | cave, night | bug |  |  | Arachnocampa luminosa | Ulat cahaya selandia baru | New Zealand | small insects | It makes a cave shine like a sky full of stars. | Ia membuat gua bersinar seperti langit penuh bintang.
astacidea | swim | Blind cave crayfish | .12 | cave | bug |  |  | Orconectes australis | Lobster air tawar buta | North America | leaves, small animals | It has no colour, because nobody sees it in the dark. | Ia tidak berwarna, karena tidak ada yang melihatnya dalam gelap.
cave-beetle | walk | Slender-necked cave beetle | .015 | cave | bug |  |  | Leptodirus hochenwartii | Kumbang gua leher ramping | Europe | dead animals, small insects | It was the first cave insect that people discovered. | Ia serangga gua pertama yang ditemukan manusia.
giant-huntsman | run | Giant huntsman spider | .3 | cave | bug |  |  | Heteropoda maxima | Laba-laba pemburu raksasa | Southeast Asia | insects | With its legs it is as wide as a dinner plate. | Dengan kakinya, ia selebar piring makan.
dragon-millipede | slither | Shocking pink dragon millipede | .03 | jungle | bug | stink |  | Desmoxytes purpurosea | Kaki seribu naga merah muda | Southeast Asia | leaves | Its pink colour says: I taste bad! | Warna merah mudanya berkata: rasaku tidak enak!
cockroach | run | American cockroach | .05 | cave, night, city | bug |  |  | Periplaneta americana | Kecoak amerika | almost worldwide | leaves, dead animals, fruit | It feels the wind of your foot and runs away. | Ia merasakan angin dari kakimu lalu lari.
woodrat | run | Allegheny woodrat | .42 | cave, forest, night | small |  | squeak | Neotoma magister | Tikus hutan allegheny | North America | leaves, nuts, seeds | It loves to collect shiny things. | Ia suka mengumpulkan benda berkilau.
langur | waddle | François' langur | 1.4 | cave, mountain | monkey |  | hoo | Trachypithecus francoisi | Lutung françois | Asia | leaves, fruit | It climbs into a cave to sleep, and its babies are orange. | Ia memanjat ke gua untuk tidur, dan bayinya berwarna oranye.
ringtail | run | Ringtail | .75 | desert, cave, night | hunter |  | squeak | Bassariscus astutus | Kucing ekor cincin | North America | mice, insects, fruit | It can turn its back feet around to climb down. | Ia bisa memutar kaki belakangnya untuk memanjat turun.
eagle-owl | stay | Eurasian eagle-owl | .68 | night, mountain, forest | bird |  | hoot | Bubo bubo | Burung hantu elang eurasia | Europe and Asia | mice, rabbits, birds | It is one of the biggest owls. | Ia salah satu burung hantu terbesar.
barred-owl | stay | Barred owl | .5 | night, forest | bird |  | hoot | Strix varia | Burung hantu garis | North America | mice, frogs, birds | It seems to ask: who cooks for you? | Suaranya seperti pertanyaan dalam bahasa Inggris: who cooks for you?
little-owl | stay | Little owl | .22 | night, garden, steppe, farm | bird |  | squeak | Athene noctua | Burung hantu kecil | Europe and Asia | insects, worms, mice | It bobs up and down when it is curious. | Ia mengangguk naik turun kalau penasaran.
long-eared-owl | stay | Long-eared owl | .36 | night, forest | bird |  | hoot | Asio otus | Burung hantu telinga panjang | northern lands | mice | Its long ears are only feathers. | Telinga panjangnya hanyalah bulu.
great-grey-owl | stay | Great grey owl | .75 | night, forest | bird |  | hoot | Strix nebulosa | Burung hantu kelabu besar | northern lands | mice | It hears a mouse under the deep snow. | Ia mendengar tikus di bawah salju tebal.
screech-owl, screech-owl-red*.5 | stay | Eastern screech owl | .21 | night, forest, garden | bird |  | hoo | Megascops asio | Celepuk timur | North America | insects, mice | Some are grey and some are red. | Ada yang abu-abu dan ada yang merah.
spectacled-owl | stay | Spectacled owl | .46 | night, jungle | bird |  | hoot | Pulsatrix perspicillata | Burung hantu berkacamata | Central and South America | mice, insects | White rings around its eyes look like glasses. | Lingkaran putih di matanya mirip kacamata.
fish-owl | stay | Buffy fish owl | .45 | night, river, jungle | bird |  | hoot | Ketupa ketupu | Beluk ketupa | Southeast Asia | fish, frogs, crabs | It has bare legs, so its feathers stay dry when it fishes. | Kakinya tidak berbulu, jadi bulunya tetap kering saat menangkap ikan.
white-faced-owl | stay | Southern white-faced owl | .25 | night, savanna | bird |  | hoo | Ptilopsis granti | Celepuk muka putih selatan | Africa | insects, mice | It makes itself thin like a branch to hide. | Ia membuat tubuhnya kurus seperti ranting untuk bersembunyi.
bushbaby | hop | Senegal bushbaby | .4 | night, savanna | monkey | leap | squeak | Galago senegalensis | Galago senegal | Africa | insects, tree sap | It cries like a baby and jumps very far. | Suaranya seperti bayi menangis dan ia melompat sangat jauh.
aye-aye | waddle | Aye-aye | .9 | night, jungle | monkey |  | squeak | Daubentonia madagascariensis | Aye-aye | Madagascar | insects, nuts, fruit | It taps on wood and pulls out grubs with one thin finger. | Ia mengetuk kayu dan menarik ulat dengan satu jari yang kurus.
slender-loris | waddle | Red slender loris | .22 | night, jungle | monkey |  | squeak | Loris tardigradus | Kukang ramping merah | South Asia | insects, fruit | It moves slowly and quietly on very thin legs. | Ia bergerak pelan dan diam dengan kaki yang sangat kurus.
mouse-lemur | hop | Grey mouse lemur | .27 | night, jungle | monkey |  | squeak | Microcebus murinus | Lemur tikus kelabu | Madagascar | insects, fruit | It is so small that it fits in your hand. | Ia sangat kecil sampai muat di telapak tanganmu.
night-monkey | waddle | Grey-bellied night monkey | .65 | night, jungle | monkey |  | hoo | Aotus lemurinus | Monyet malam | South America | fruit, insects, leaves | Night monkeys are the only monkeys that are awake at night. | Monyet malam adalah satu-satunya monyet yang bangun di malam hari.
nightjar | waddle | European nightjar | .27 | night, forest | bird |  | croak | Caprimulgus europaeus | Cabak eropa | Europe and Asia | moths, insects | In the day it looks just like a piece of wood. | Di siang hari ia mirip sekali dengan sepotong kayu.
potoo | stay | Great potoo | .55 | night, jungle | bird |  | roar | Nyctibius grandis | Potoo besar | Central and South America | moths, insects | It sits still and looks like a broken branch. | Ia duduk diam dan tampak seperti dahan patah.
kakapo | waddle | Kakapo | .62 | night, forest | bird |  | hum | Strigops habroptilus | Kakapo | New Zealand | leaves, seeds, fruit | It is a parrot that cannot fly, and it smells like honey. | Ia burung nuri yang tidak bisa terbang, dan baunya seperti madu.
luna-moth | flutter | Luna moth | .11 | night, forest | bug |  |  | Actias luna | Ngengat luna | North America | nothing | Its long tails confuse hungry bats. | Ekor panjangnya membingungkan kelelawar lapar.
comet-moth | flutter | Comet moth | .19 | night, jungle | bug |  |  | Argema mittrei | Ngengat komet | Madagascar | nothing | It has some of the longest tails of all moths. | Ekornya termasuk yang terpanjang di antara semua ngengat.
deaths-head | flutter | Death's-head hawkmoth | .12 | night, garden | bug |  | squeak | Acherontia atropos | Ngengat elang tengkorak | Europe and Africa | honey, tree sap | It squeaks when it is disturbed, and it steals honey from bees. | Ia mencicit saat terganggu, dan mencuri madu dari lebah.
elephant-hawkmoth | flutter | Elephant hawkmoth | .065 | night, garden | bug |  |  | Deilephila elpenor | Ngengat elang gajah | Europe and Asia | nectar | It sees colours even in the dark. | Ia bisa melihat warna walau dalam gelap.
emperor-moth | flutter | Emperor moth | .07 | garden, steppe | bug |  |  | Saturnia pavonia | Ngengat kaisar | Europe | nothing | The male smells a female from very far away. | Jantannya bisa mencium betina dari tempat yang sangat jauh.
peppered-moth, peppered-moth-dark*.5 | flutter | Peppered moth | .05 | night, garden | bug |  |  | Biston betularia | Ngengat berbintik | northern lands | nothing | Light ones hide on light bark, and dark ones on dark bark. | Yang terang bersembunyi di kulit pohon terang, yang gelap di kulit pohon gelap.
cecropia | flutter | Cecropia moth | .15 | night, forest | bug |  |  | Hyalophora cecropia | Ngengat cecropia | North America | nothing | It is the biggest moth of North America. | Ia ngengat terbesar di Amerika Utara.
rosy-maple | flutter | Rosy maple moth | .045 | night, forest | bug |  |  | Dryocampa rubicunda | Ngengat maple merah muda | North America | nothing | It is pink and yellow like a sweet. | Warnanya merah muda dan kuning seperti permen.
io-moth | flutter | Io moth | .07 | night, forest | bug |  |  | Automeris io | Ngengat io | North America | nothing | It shows big eyes on its wings to scare birds. | Ia memamerkan gambar mata besar di sayapnya untuk menakuti burung.
springhare | hop | South African springhare | .8 | night, savanna | small | leap |  | Pedetes capensis | Kelinci loncat afrika | Southern Africa | grass, roots | It hops like a little kangaroo. | Ia melompat seperti kanguru kecil.
flying-squirrel | hop | Southern flying squirrel | .24 | night, forest | small | leap | squeak | Glaucomys volans | Bajing terbang selatan | North America | nuts, seeds, insects | It glides from tree to tree with skin like a parachute. | Ia melayang dari pohon ke pohon dengan kulit seperti parasut.
brushtail | walk | Common brushtail possum | .8 | night, bush, city | small |  | hiss | Trichosurus vulpecula | Posum ekor sikat | Australia | leaves, fruit, flowers | The baby rides on its mother's back. | Bayinya naik di punggung induknya.
civet | walk | African civet | 1.2 | night, savanna | hunter | stink | hiss | Civettictis civetta | Musang afrika | Africa | fruit, insects, small animals | Every civet has its own pattern. | Setiap musang ini punya pola sendiri.
striped-hyena | walk | Striped hyena | 1.4 | night, desert, cave | hunter |  | laugh | Hyaena hyaena | Hiena belang | Africa and Asia | dead animals, fruit | It raises its mane to look bigger. | Ia menegakkan surainya supaya tampak lebih besar.
aardwolf | walk | Aardwolf | .9 | night, savanna | hunter |  | howl | Proteles cristatus | Aardwolf | Africa | termites | It licks up thousands of termites in one night. | Ia menjilati ribuan rayap dalam satu malam.
kinkajou | walk | Kinkajou | 1 | night, jungle | hunter |  | squeak | Potos flavus | Kinkajou | Central and South America | fruit, nectar | It holds on to branches with its tail. | Ia berpegangan pada dahan dengan ekornya.
polecat | run | European polecat | .5 | night, forest | hunter | stink | squeak | Mustela putorius | Musang polecat eropa | Europe | mice, frogs, rabbits | It wears a mask like a little robber. | Wajahnya bertopeng seperti pencuri kecil.
garden-dormouse | run | Garden dormouse | .25 | night, garden | small |  | squeak | Eliomys quercinus | Dormouse kebun | Europe | insects, snails, fruit | It sleeps all winter with its tail over its face. | Ia tidur sepanjang musim dingin dengan ekor menutupi wajah.
fat-dormouse | walk | Edible dormouse | .3 | night, forest, cave | small |  | squeak | Glis glis | Dormouse gemuk | Europe | nuts, fruit, seeds | It can sleep for more than half of the year. | Ia bisa tidur lebih dari setengah tahun.
fishing-cat | walk | Fishing cat | 1 | night, river | hunter |  | hiss | Prionailurus viverrinus | Kucing bakau | Asia | fish, frogs, crabs | It taps the water like an insect, and then it catches a fish. | Ia menepuk air seperti serangga, lalu menangkap ikan.
palm-civet | walk | Asian palm civet | 1 | night, jungle, city | hunter |  | hiss | Paradoxurus hermaphroditus | Luwak | Southeast Asia | fruit, insects, small animals | It loves ripe coffee cherries. | Ia suka buah kopi yang matang.
glow-worm | walk | Common glow-worm | .022 | night, garden | bug |  |  | Lampyris noctiluca | Kunang-kunang tanah eropa | Europe and Asia | snails | The female has no wings and shines to call a male. | Betinanya tidak bersayap dan bercahaya untuk memanggil jantan.
mole-cricket | walk | European mole cricket | .045 | night, garden | bug |  | rattle | Gryllotalpa gryllotalpa | Orong-orong eropa | Europe | roots, worms, insects | It digs tunnels that make its song louder. | Ia menggali terowongan yang membuat nyanyiannya lebih keras.
bush-cricket | hop | Great green bush-cricket | .05 | night, garden | bug | leap | rattle | Tettigonia viridissima | Belalang hijau besar | Europe and Asia | insects, leaves | It hears with its front legs. | Ia mendengar dengan kaki depannya.
cockchafer | waddle | Common cockchafer | .03 | night, garden | bug |  |  | Melolontha melolontha | Kumbang mei | Europe | leaves | It flies on warm evenings in May. | Ia terbang pada malam hangat di bulan Mei.
lammergeier | fly | Bearded vulture | 2.7 | mountain | bird |  | squeak | Gypaetus barbatus | Burung nasar berjanggut | Europe and Asia | dead animals | It drops bones on rocks to break them. | Ia menjatuhkan tulang ke batu supaya pecah.
wedge-tailed-eagle | fly | Wedge-tailed eagle | 2.2 | bush, desert | bird |  | squeak | Aquila audax | Elang ekor baji | Australia and New Guinea | rabbits, lizards, dead animals | It is the biggest bird of prey of Australia. | Ia burung pemangsa terbesar di Australia.
bateleur | fly | Bateleur | 1.8 | savanna | bird |  | squeak | Terathopius ecaudatus | Elang akrobat | Africa | small animals, snakes, dead animals | It rocks from side to side in the air like an acrobat. | Ia bergoyang ke kiri dan kanan di udara seperti pemain akrobat.
white-backed-vulture | fly | White-backed vulture | 2.15 | savanna | bird |  | hiss | Gyps africanus | Burung nasar punggung putih | Africa | dead animals | It keeps the savanna clean. | Ia menjaga sabana tetap bersih.
turkey-vulture | fly | Turkey vulture | 1.75 | desert, forest, steppe | bird |  | hiss | Cathartes aura | Burung nasar kalkun | the Americas | dead animals | It finds food with its nose. | Ia mencari makanan dengan hidungnya.
king-vulture | fly | King vulture | 1.85 | jungle | bird |  | croak | Sarcoramphus papa | Burung nasar raja | Central and South America | dead animals | Its bald head has all the colours of a paint box. | Kepalanya yang botak berwarna-warni seperti kotak cat.
harpy-eagle | fly | Harpy eagle | 2 | jungle | bird |  | squeak | Harpia harpyja | Elang harpy | Central and South America | sloths, monkeys | Its claws are as long as the claws of a bear. | Cakarnya sepanjang cakar beruang.
red-kite | fly | Red kite | 1.7 | forest, steppe | bird |  | squeak | Milvus milvus | Elang merah | Europe | dead animals, worms, mice | It steers with its forked tail. | Ia mengemudi dengan ekornya yang bercabang.
brahminy-kite | fly | Brahminy kite | 1.2 | coast, river | bird |  | squeak | Haliastur indus | Elang bondol | Asia | fish, crabs, dead animals | It is the mascot of Jakarta. | Ia maskot kota Jakarta.
frigatebird | fly | Great frigatebird | 2.1 | coast | bird |  | rattle | Fregata minor | Cikalang besar | almost worldwide | flying fish, squid | The male blows up a red balloon on his throat. | Jantannya menggembungkan balon merah di lehernya.
gannet | fly | Northern gannet | 1.7 | coast | bird |  | croak | Morus bassanus | Gannet utara | North Atlantic | fish | It dives into the sea like an arrow. | Ia menukik ke laut seperti anak panah.
gyrfalcon | fly | Gyrfalcon | 1.25 | arctic | bird |  | squeak | Falco rusticolus | Alap-alap arktik | Arctic | birds | It is the biggest falcon in the world. | Ia alap-alap terbesar di dunia.
long-tailed-skua | fly | Long-tailed skua | 1.1 | arctic | bird |  | squeak | Stercorarius longicaudus | Camar kejar ekor panjang | Arctic | lemmings, berries, insects | Two feathers in its tail are very long. | Dua bulu di ekornya sangat panjang.
cape-petrel | fly | Cape petrel | .85 | antarctic | bird |  | squeak | Daption capense | Petrel tanjung | Southern Ocean | krill, fish, squid | It is black and white like a chessboard. | Ia hitam putih seperti papan catur.
storm-petrel | fly | Wilson's storm petrel | .4 | antarctic | bird |  | squeak | Oceanites oceanicus | Petrel badai wilson | Southern Ocean | krill, small fish | It taps its feet on the water as if it walks on the sea. | Ia mengetukkan kakinya di air seolah berjalan di atas laut.
light-mantled-albatross | fly | Light-mantled albatross | 1.2 | antarctic | bird |  | howl | Phoebetria palpebrata | Albatros mantel terang | Southern Ocean | squid, krill, fish | Two friends fly side by side like one shadow. | Sepasang terbang berdampingan seperti satu bayangan.
bee-eater | fly | European bee-eater | .4 | steppe, river | bird |  | tweet | Merops apiaster | Kirik-kirik eropa | Europe and Africa | bees, insects | It rubs the sting off a bee before it eats. | Ia menggosok sengat lebah sampai lepas sebelum makan.
goliath-frog | hop | Goliath frog | .32 | river, jungle | reptile | leap |  | Conraua goliath | Katak goliat | West and Central Africa | insects, crabs, frogs | It is the biggest frog in the world, as heavy as a cat. | Ia katak terbesar di dunia, bisa seberat kucing kecil.
horned-frog | stay | Argentine horned frog | .12 | steppe, river | reptile |  | croak | Ceratophrys ornata | Katak bertanduk argentina | South America | insects, frogs, mice | Its mouth is almost as wide as its body. | Mulutnya hampir selebar badannya.
glass-frog | hop | Fleischmann's glass frog | .03 | jungle | reptile |  | tweet | Hyalinobatrachium fleischmanni | Katak kaca | Central and South America | insects, spiders | You can see its heart through its belly. | Jantungnya terlihat dari balik kulit perutnya.
tomato-frog | hop | Tomato frog | .09 | jungle | reptile |  | croak | Dyscophus antongilii | Katak tomat | Madagascar | insects | It puffs up like a red tomato. | Ia menggembung seperti tomat merah.
green-tree-frog | hop | Australian green tree frog | .1 | bush, night | reptile |  | croak | Ranoidea caerulea | Katak pohon hijau australia | Australia and New Guinea | insects, spiders | It often visits houses and sits in the bathroom. | Ia sering masuk rumah dan duduk di kamar mandi.
corroboree-frog | walk | Corroboree frog | .03 | mountain | reptile |  | croak | Pseudophryne corroboree | Katak corroboree | Australia | ants, insects | It walks instead of hopping. | Ia berjalan, tidak melompat.
cane-toad | hop | Cane toad | .15 | jungle, night | reptile |  | croak | Rhinella marina | Kodok tebu | Central and South America | insects, small animals | Poison in its skin keeps enemies away. | Racun di kulitnya membuat musuh menjauh.
fire-bellied-toad | hop | European fire-bellied toad | .05 | river | reptile |  | hoo | Bombina bombina | Kodok perut api | Europe | insects, worms | It shows its fiery belly when it is in danger. | Ia memperlihatkan perut merahnya saat ada bahaya.
flying-frog | hop | Wallace's flying frog | .09 | jungle, night | reptile | leap | croak | Rhacophorus nigropalmatus | Katak terbang wallace | Southeast Asia | insects | It spreads its big feet and glides down from trees. | Ia membentangkan kakinya yang besar dan melayang turun dari pohon.
bullfrog | hop | American bullfrog | .18 | river | reptile | leap | hum | Lithobates catesbeianus | Katak lembu | North America | insects, frogs, mice | Its deep voice sounds like a cow. | Suaranya dalam seperti sapi.
leopard-tortoise | walk | Leopard tortoise | .5 | savanna | reptile |  |  | Stigmochelys pardalis | Kura-kura macan tutul | Africa | grass, leaves, fruit | Its shell has spots like a leopard. | Tempurungnya bertotol seperti macan tutul.
star-tortoise | walk | Indian star tortoise | .28 | desert, steppe | reptile |  |  | Geochelone elegans | Kura-kura bintang india | South Asia | grass, leaves, fruit | Yellow stars shine on its shell. | Bintang kuning menghiasi tempurungnya.
desert-tortoise | walk | Desert tortoise | .35 | desert | reptile |  |  | Gopherus agassizii | Kura-kura gurun | North America | grass, flowers, cactus | It digs a hole to hide from the heat. | Ia menggali lubang untuk bersembunyi dari panas.
box-turtle | walk | Eastern box turtle | .17 | forest | reptile |  |  | Terrapene carolina | Kura-kura kotak timur | North America | berries, snails, worms | It can close its shell like a box. | Ia bisa menutup tempurungnya seperti kotak.
radiated-tortoise | walk | Radiated tortoise | .4 | desert | reptile |  |  | Astrochelys radiata | Kura-kura radiata | Madagascar | grass, leaves, fruit | It can live for more than a hundred years. | Ia bisa hidup lebih dari seratus tahun.
painted-turtle | walk | Painted turtle | .2 | river | reptile |  |  | Chrysemys picta | Kura-kura lukis | North America | water plants, insects, fish | In winter it sleeps under the ice. | Di musim dingin ia tidur di bawah es.
goliath-birdeater | walk | Goliath birdeater | .28 | jungle, night | bug | shake | hiss | Theraphosa blondi | Tarantula goliat | South America | insects, worms, frogs | It is the heaviest spider in the world. | Ia laba-laba terberat di dunia.
greenbottle-tarantula | walk | Greenbottle blue tarantula | .13 | desert | bug | shake |  | Chromatopelma cyaneopubescens | Tarantula biru botol hijau | South America | insects | It wears three colours: blue, green and orange. | Ia punya tiga warna: biru, hijau, dan oranye.
redback | walk | Redback spider | .03 | bush | bug |  |  | Latrodectus hasselti | Laba-laba punggung merah | Australia | insects | A red stripe warns that it is venomous. | Garis merahnya memperingatkan bahwa ia berbisa.
raft-spider | run | Raft spider | .07 | river | bug |  |  | Dolomedes fimbriatus | Laba-laba rakit | Europe and Asia | insects, small fish | It can walk on water. | Ia bisa berjalan di atas air.
crab-spider, crab-spider-white | walk | Goldenrod crab spider | .025 | garden | bug |  |  | Misumena vatia | Laba-laba kepiting bunga | northern lands | bees, insects | It changes from white to yellow to match its flower. | Ia berubah dari putih menjadi kuning supaya cocok dengan bunganya.
zebra-spider | hop | Zebra jumping spider | .012 | garden | bug | leap |  | Salticus scenicus | Laba-laba loncat zebra | northern lands | small insects | It has big eyes and jumps on its food. | Matanya besar dan ia menerkam makanannya.
peacock | flutter | European peacock butterfly | .06 | garden, forest | bug |  |  | Aglais io | Kupu-kupu merak eropa | Europe and Asia | nectar | It opens its wings to show four big eyes. | Ia membuka sayapnya untuk memamerkan empat gambar mata besar.
painted-lady | flutter | Painted lady | .06 | garden, steppe | bug |  |  | Vanessa cardui | Kupu-kupu vanessa | almost worldwide | nectar | It flies from Africa to Europe, and its children fly back. | Ia terbang dari Afrika ke Eropa, dan keturunannya terbang kembali.
red-admiral | flutter | Red admiral | .06 | garden, forest | bug |  |  | Vanessa atalanta | Kupu-kupu laksamana merah | northern lands | nectar, fruit | It likes sweet fallen fruit. | Ia suka buah manis yang jatuh.
apollo | flutter | Apollo butterfly | .08 | mountain | bug |  |  | Parnassius apollo | Kupu-kupu apollo | Europe and Asia | nectar | It lives high in the mountains and warms up in the sun. | Ia hidup tinggi di gunung dan menghangatkan diri di bawah matahari.
glasswing | flutter | Glasswing butterfly | .06 | jungle | bug |  |  | Greta oto | Kupu-kupu sayap kaca | Central and South America | nectar | You can look right through its wings. | Sayapnya bening, kamu bisa melihat menembusnya.
owl-butterfly | flutter | Forest giant owl butterfly | .15 | jungle | bug |  |  | Caligo eurilochus | Kupu-kupu burung hantu | Central and South America | fruit | Its wings look like the eyes of an owl. | Sayapnya mirip mata burung hantu.
zebra-longwing | flutter | Zebra longwing | .08 | jungle, garden | bug |  |  | Heliconius charithonia | Kupu-kupu zebra | the Americas | nectar, pollen | Many of them sleep together on one branch. | Banyak yang tidur bersama di satu ranting.
demoiselle | glide | Banded demoiselle | .07 | river | bug |  |  | Calopteryx splendens | Capung jarum biru | Europe and Asia | insects | It flutters over the water like a butterfly. | Ia terbang di atas air seperti kupu-kupu.
scarlet-skimmer | glide | Scarlet skimmer | .07 | river, garden | bug |  |  | Crocothemis servilia | Capung sambar merah | Asia | insects | The male turns bright red when he grows up. | Jantannya menjadi merah terang saat dewasa.
globe-skimmer | glide | Globe skimmer | .08 | river, savanna | bug |  |  | Pantala flavescens | Capung kembara | almost worldwide | insects | It is a small insect that can fly across an ocean. | Ia serangga kecil yang bisa terbang menyeberangi samudra.
cockatiel | hop | Cockatiel | .32 | bush, desert | bird |  | tweet | Nymphicus hollandicus | Kakatua falk | Australia | seeds | Its crown goes up when it is surprised. | Jambulnya naik kalau ia kaget.
black-cockatoo | hop | Red-tailed black cockatoo | .6 | bush | bird |  | trumpet | Calyptorhynchus banksii | Kakatua hitam ekor merah | Australia | seeds, nuts | It holds its food with one foot, mostly the left. | Ia memegang makanan dengan satu kaki, biasanya kaki kiri.
gouldian-finch | hop | Gouldian finch | .14 | bush | bird |  | tweet | Chloebia gouldiae | Pipit gould | Australia | seeds | Its head can be red, black or yellow. | Kepalanya bisa merah, hitam, atau kuning.
zebra-finch | hop | Australian zebra finch | .1 | bush, desert | bird |  | tweet | Taeniopygia castanotis | Pipit zebra | Australia | seeds, insects | It sings to its eggs before they hatch. | Ia bernyanyi untuk telurnya sebelum menetas.
brolga | walk | Brolga | 1.3 | bush, river | bird |  | trumpet | Grus rubicunda | Jenjang brolga | Australia and New Guinea | roots, insects, frogs | It dances and throws grass into the air. | Ia menari dan melempar rumput ke udara.
king-eider | swim | King eider | .57 | arctic | bird |  | hoo | Somateria spectabilis | Itik eider raja | Arctic | clams, crabs | The male has an orange shield on his beak. | Jantannya punya perisai oranye di paruhnya.
ethiopian-wolf | walk | Ethiopian wolf | 1.25 | mountain | hunter |  | howl | Canis simensis | Serigala etiopia | East Africa | mice | It lives high in the mountains and is very rare. | Ia hidup di pegunungan tinggi dan sangat langka.
vicuna | walk | Vicuña | 1.5 | mountain, steppe | hoof |  | hum | Lama vicugna | Vicuña | South America | grass | Its wool is one of the finest in the world. | Wolnya termasuk yang paling halus di dunia.
tahr | walk | Himalayan tahr | 1.5 | mountain | hoof | leap | hum | Hemitragus jemlahicus | Tahr himalaya | Himalayas | grass, leaves | Its thick coat grows warmer in winter. | Bulunya yang tebal menjadi lebih hangat di musim dingin.
bandicoot | hop | Eastern barred bandicoot | .42 | bush, night | small |  | squeak | Perameles gunnii | Bandikut belang timur | Australia | insects, worms, berries | It pokes its long nose into the ground to find food. | Ia menusukkan hidung panjangnya ke tanah untuk mencari makan.
shingleback | walk | Shingleback lizard | .35 | bush, desert | reptile |  | hiss | Tiliqua rugosa | Kadal sirap | Australia | flowers, snails, berries | It sticks out its blue tongue, and pairs meet again every year. | Ia menjulurkan lidah birunya, dan pasangannya bertemu lagi setiap tahun.
cow-pied, cow-brown, cow-cream | walk | Cow | 2.4 | farm | hoof |  | moo | Bos taurus | Sapi | almost worldwide | grass, hay | A cow chews its food twice. | Sapi mengunyah makanannya dua kali.
zebu | walk | Zebu | 2.3 | farm | hoof |  | moo | Bos indicus | Sapi zebu | Asia | grass, hay | Its hump stores fat for hard times. | Punuknya menyimpan lemak untuk masa sulit.
bali-cattle | walk | Bali cattle | 2.1 | farm | hoof |  | moo | Bos javanicus domesticus | Sapi bali | Indonesia | grass, hay | Its wild cousin is the banteng. It looks as if it wears white socks. | Kerabat liarnya adalah banteng. Ia tampak seperti memakai kaus kaki putih.
water-buffalo | walk | Water buffalo | 2.7 | farm | hoof |  | moo | Bubalus bubalis | Kerbau | Asia | grass, water plants | It loves a mud bath, and it helps to plough rice fields. | Ia suka mandi lumpur, dan membantu membajak sawah.
yak-pied | walk | Domestic yak | 2.3 | farm, mountain | hoof |  | hum | Bos grunniens | Yak ternak | Himalayas | grass | It carries loads over high mountains, and it grunts. | Ia membawa barang melewati gunung tinggi, dan suaranya seperti mendengkur.
horse-bay, horse-grey, horse-black, horse-gold, horse-pinto | run | Horse | 2.4 | farm | hoof | leap | laugh | Equus caballus | Kuda | almost worldwide | grass, hay | It can sleep standing up. | Ia bisa tidur sambil berdiri.
donkey | walk | Donkey | 1.9 | farm | hoof |  | laugh | Equus asinus | Keledai | almost worldwide | grass, hay | Its loud call can be heard from very far away. | Suaranya yang keras terdengar dari jauh sekali.
sheep-white, sheep-cream, sheep-brown*.5 | walk | Sheep | 1.3 | farm | hoof |  | baa | Ovis aries | Domba | almost worldwide | grass, hay | Its wool becomes warm jumpers. | Bulunya dijadikan baju hangat.
goat-white, goat-brown, goat-pied | walk | Goat | 1.25 | farm | hoof | leap | baa | Capra hircus | Kambing | almost worldwide | leaves, grass, hay | It loves to climb, sometimes even into trees. | Ia suka memanjat, kadang sampai ke atas pohon.
pig-pink, pig-spotted, pig-black | walk | Pig | 1.5 | farm | hoof |  | oink | Sus domesticus | Babi | almost worldwide | roots, fruit, seeds | It is very clever, and it cools down in mud. | Ia sangat pintar, dan mendinginkan badan di lumpur.
alpaca-white, alpaca-brown | walk | Alpaca | 1.4 | farm, mountain | hoof |  | hum | Lama pacos | Alpaka | South America | grass, hay | Its wool is as soft as a cloud. | Bulunya selembut awan.
llama, llama-brown | walk | Llama | 1.8 | farm, mountain | hoof | spray | hum | Lama glama | Llama | South America | grass, hay | It spits when it is angry. | Ia meludah kalau marah.
bactrian | walk | Bactrian camel | 3 | farm, desert, steppe | hoof |  | hum | Camelus bactrianus | Unta berpunuk dua | Asia | grass, leaves | It has two humps, and thick fur against the cold. | Ia punya dua punuk, dan bulu tebal untuk melawan dingin.
lagomorpha, lagomorpha, lagomorpha | hop | Pet rabbit | .4 | farm, city | small | leap |  | Oryctolagus cuniculus domesticus | Kelinci peliharaan | almost worldwide | hay, grass, leaves | When it is happy it jumps and twists in the air. | Saat senang ia melompat dan berputar di udara.
guinea-pig-pied, guinea-pig-gold | walk | Guinea pig | .25 | farm, city | small |  | squeak | Cavia porcellus | Marmut | South America | hay, grass, leaves | It whistles when it hears food coming. | Ia bersiul saat mendengar makanan datang.
golden-hamster, grey-hamster | run | Golden hamster | .15 | city | small |  | squeak | Mesocricetus auratus | Hamster emas | Middle East | seeds, nuts, insects | It carries food in its big cheeks. | Ia membawa makanan di pipinya yang besar.
gerbil | hop | Mongolian gerbil | .22 | city, steppe | small | leap | squeak | Meriones unguiculatus | Gerbil mongolia | East Asia | seeds, leaves | It drums on the ground with its feet when it is afraid. | Ia mengentakkan kakinya ke tanah saat takut.
dog-golden, dog-dalmatian, dog-husky, dog-black | run | Dog | 1.1 | farm, city | hunter | shake | bark | Canis familiaris | Anjing | almost worldwide | meat, food scraps | It was the first animal that became our friend. | Ia hewan pertama yang menjadi sahabat manusia.
cat-orange, cat-grey, cat-black, cat-calico | walk | Cat | .75 | farm, city | hunter |  | meow | Felis catus | Kucing | almost worldwide | mice, meat, fish | It sleeps for more than half of the day. | Ia tidur lebih dari setengah hari.
pet-ferret, white-ferret*.5 | run | Ferret | .5 | farm, city | hunter | leap | squeak | Mustela furo | Feret | Europe | meat, eggs | When it is happy it dances sideways. | Saat senang ia menari menyamping.
rooster, hen-white, hen-brown, rooster-black*.4 | waddle | Chicken | .55 | farm | bird |  | crow | Gallus gallus domesticus | Ayam | almost worldwide | seeds, worms, insects | A hen talks to her chicks while they are still in the egg. | Induk ayam berbicara dengan anaknya saat mereka masih di dalam telur.
duck-white, duck-brown | waddle | Domestic duck | .55 | farm | bird |  | quack | Anas platyrhynchos domesticus | Bebek | almost worldwide | water plants, snails, seeds | Its feathers stay dry in the water. | Bulunya tetap kering di dalam air.
muscovy | waddle | Muscovy duck | .75 | farm, river | bird |  | hiss | Cairina moschata | Entok | Central and South America | water plants, seeds, insects | It has a red bumpy face, and it does not quack but hisses. | Wajahnya merah berbintil, dan ia mendesis, bukan berkuak.
goose-white | waddle | Domestic goose | .85 | farm | bird |  | trumpet | Anser anser domesticus | Angsa | almost worldwide | grass, seeds | It guards the farm and calls loudly at strangers. | Ia menjaga peternakan dan berteriak keras pada orang asing.
chinese-goose | waddle | Chinese goose | .9 | farm | bird |  | trumpet | Anser cygnoides domesticus | Angsa cina | China | grass, seeds | It has a round knob above its beak. | Ia punya benjolan bulat di atas paruhnya.
white-turkey | waddle | Domestic turkey | 1 | farm | bird |  | laugh | Meleagris gallopavo domesticus | Kalkun | almost worldwide | seeds, insects | The male spreads his tail like a fan. | Jantannya membuka ekornya seperti kipas.
fantail | waddle | Fantail pigeon | .3 | farm, city | bird |  | hoo | Columba livia domestica | Merpati kipas | almost worldwide | seeds | Pigeons find their way home from far away. | Merpati bisa menemukan jalan pulang dari tempat yang jauh.
ring-dove | waddle | Barbary dove | .28 | farm, city | bird |  | hoo | Streptopelia risoria | Burung puter | almost worldwide | seeds | It wears a black ring around its neck, and it bows when it sings. | Ia memakai kalung hitam di leher, dan membungkuk saat bernyanyi.
japanese-quail | run | Japanese quail | .19 | farm, steppe | bird |  | tweet | Coturnix japonica | Puyuh | East Asia | seeds, insects | Its small eggs have brown spots. | Telurnya kecil dan berbintik cokelat.
canary-yellow, canary-orange*.4 | hop | Canary | .13 | city | bird |  | tweet | Serinus canaria domestica | Burung kenari | almost worldwide | seeds, fruit | The male learns new songs every year. | Jantannya belajar lagu baru setiap tahun.
silk-moth | flutter | Silk moth | .045 | farm | bug |  |  | Bombyx mori | Ngengat sutra | China | mulberry leaves | Its caterpillar spins one silk thread that is almost a kilometre long. | Ulatnya memintal satu benang sutra yang panjangnya hampir satu kilometer.
honey-bee | glide | Western honey bee | .015 | farm, garden, city | bug |  | hum | Apis mellifera | Lebah madu | almost worldwide | nectar, pollen | It dances to tell its sisters where the flowers are. | Ia menari untuk memberi tahu saudarinya di mana ada bunga.
brown-rat, hooded-rat*.4 | run | Brown rat | .42 | city, farm, night | small |  | squeak | Rattus norvegicus | Tikus got | almost worldwide | food scraps, seeds, small animals | It swims very well, and it laughs too high for us to hear. | Ia pandai berenang, dan tertawa dengan suara terlalu tinggi untuk kita dengar.
house-gecko | climb .5 | Common house gecko | .11 | city, night | reptile |  | croak | Hemidactylus frenatus | Cicak | Asia | insects, spiders | It walks on the ceiling, and it can drop its tail and grow a new one. | Ia berjalan di langit-langit, dan bisa melepas ekornya lalu menumbuhkan yang baru.
myna | walk | Common myna | .25 | city, farm | bird |  | tweet | Acridotheres tristis | Kerak ungu | Asia | insects, fruit, food scraps | It can copy the voices of people. | Ia bisa meniru suara manusia.
house-crow | walk | House crow | .42 | city | bird |  | croak | Corvus splendens | Gagak rumah | Asia | food scraps, insects, fruit | It is very clever, and it lives wherever people live. | Ia sangat pintar, dan hidup di tempat manusia tinggal.
tree-sparrow | hop | Eurasian tree sparrow | .14 | city, farm | bird |  | tweet | Passer montanus | Burung gereja erasia | Europe and Asia | seeds, insects | It has a black spot on each cheek. | Ia punya bintik hitam di kedua pipinya.
zebra-dove | waddle | Zebra dove | .22 | city, farm | bird |  | hoo | Geopelia striata | Perkutut | Southeast Asia | seeds, insects | It has stripes like a zebra and a soft voice. | Tubuhnya bergaris seperti zebra dan suaranya lembut.
parakeet | hop | Rose-ringed parakeet | .4 | city, savanna | bird |  | squeak | Psittacula krameri | Parkit ringneck | Africa and Asia | fruit, seeds, nuts | Big green flocks live in the parks of many cities. | Kawanan hijau yang besar hidup di taman banyak kota.
lovebird | hop | Rosy-faced lovebird | .17 | city, desert | bird |  | squeak | Agapornis roseicollis | Lovebird muka salem | Southern Africa | seeds, berries | Pairs sit close together all day long. | Sepasang lovebird duduk berdekatan sepanjang hari.
white-ibis | walk | Australian white ibis | .72 | city, bush | bird |  | croak | Threskiornis molucca | Ibis putih australia | Australia | insects, crayfish, food scraps | In the city it looks for food in rubbish bins. | Di kota ia mencari makanan di tempat sampah.
black-kite | fly | Black kite | 1.4 | city, river, savanna | bird |  | squeak | Milvus migrans | Elang paria | Europe and Asia | dead animals, fish, food scraps | It circles over big cities and catches food in the air. | Ia berputar di atas kota besar dan menangkap makanan di udara.
bulbul | hop | Sooty-headed bulbul | .2 | city, garden | bird |  | tweet | Pycnonotus aurigaster | Kutilang | Southeast Asia | fruit, insects | It is yellow under its tail, and a song tells how it sings on a tree top. | Bagian bawah ekornya kuning, dan ada lagu tentang ia bernyanyi di pucuk pohon.
java-sparrow | hop | Java sparrow | .16 | city, farm | bird |  | tweet | Padda oryzivora | Gelatik jawa | Java | seeds, insects | It loves rice, and today it is rare in the wild. | Ia suka padi, dan sekarang sudah langka di alam.
housefly | walk | Housefly | .012 | city, farm | bug |  |  | Musca domestica | Lalat rumah | almost worldwide | food scraps, dung | It tastes with its feet. | Ia mengecap rasa dengan kakinya.
house-spider | run | Giant house spider | .07 | city, garden | bug |  |  | Eratigena atrica | Laba-laba rumah raksasa | Europe | insects | It is one of the fastest spiders, and it catches flies for us. | Ia salah satu laba-laba tercepat, dan menangkap lalat untuk kita.
house-shrew | run | Asian house shrew | .2 | city, night | small | stink | squeak | Suncus murinus | Celurut rumah | Asia | insects, worms, small animals | It looks like a mouse, but it eats insects and smells strongly. | Ia mirip tikus, tetapi makan serangga dan baunya tajam.
stylommatophora | slither | Giant African snail | .18 | city, garden, farm | bug | shake |  | Lissachatina fulica | Bekicot | East Africa | leaves, flowers, fruit | It is one of the biggest land snails, as long as your hand. | Ia salah satu siput darat terbesar, sepanjang tanganmu.
spotted-dove | waddle | Spotted dove | .3 | city, farm, garden | bird |  | hoo | Spilopelia chinensis | Tekukur | Asia | seeds | It has a black collar with white dots. | Lehernya berkalung hitam dengan bintik putih.
leopard-gecko | walk | Leopard gecko | .22 | city, desert | reptile | shake |  | Eublepharis macularius | Tokek macan tutul | South Asia | insects, spiders | Unlike most geckos it can close its eyes. | Tidak seperti kebanyakan tokek, ia bisa memejamkan mata.
"""
ANIMALS = [tuple(c.strip() for c in row.split("|")) for row in TABLE.strip().splitlines()]

# drawing | movement (sway, still) | name | height or width in metres | places
# Animals of the shore whose picture, size and story come from Tap Fish: name | movement | places | page | tap | voice
SEASIDE = [tuple(c.strip() for c in row.split("|")) for row in """
Harbour seal | slither | coast | hunter |  | hum
Hawaiian monk seal | slither | coast | hunter |  | hum
California sea lion | waddle | coast | hunter |  | hoot
Sea otter | swim | coast | hunter |  | squeak
Harp seal | slither | arctic | hunter |  | hum
Ringed seal | swim | arctic | hunter |  | hum
Ribbon seal | slither | arctic | hunter |  | hum
Walrus | waddle | arctic | hunter |  | roar
Weddell seal | slither | antarctic | hunter |  | squeak
Leopard seal | swim | antarctic | hunter |  | hum
Southern elephant seal | slither | antarctic | hunter |  | roar
Emperor penguin | waddle | antarctic | bird |  | trumpet
Adélie penguin | swim | antarctic | bird |  | quack
Gentoo penguin | swim | antarctic | bird |  | trumpet
Chinstrap penguin | waddle | antarctic | bird |  | squeak
King penguin | waddle | antarctic | bird |  | trumpet
Southern rockhopper penguin | hop | coast | bird | leap | squeak
Little penguin | waddle | coast | bird |  | quack
African penguin | waddle | coast | bird |  | laugh
Galápagos penguin | swim | coast | bird |  | laugh
Green turtle | swim | coast | reptile |  | 
Marine iguana | walk | coast | reptile | spray | 
Saltwater crocodile | walk | river, coast | reptile |  | roar
Fiddler crab | walk | coast | bug |  | rattle
Hermit crab | walk | coast | bug | shake | rattle
Horseshoe crab | walk | coast | bug |  | 
Sally Lightfoot crab | run | coast | bug |  | rattle
Ghost crab | run | coast | bug |  | rattle
Light-blue soldier crab | walk | coast | bug |  | rattle
European green crab | walk | coast | bug |  | rattle
""".strip().splitlines()]

DECOR = [tuple(c.strip() for c in row.split("|")) for row in """
acacia | sway | Umbrella thorn acacia | 9 | savanna
baobab | still | Baobab | 16 | savanna
gold-grass | sway | Savanna grass | 1.2 | savanna, steppe
termites | still | Termite mound | 3 | savanna
rock | still | Rock | 2 | savanna, desert, river, forest, mountain, steppe, arctic, antarctic, coast, night, cave
cyperaceae | sway | Papyrus | 3 | river
reeds | sway | Bulrush | 2 | river
salicaceae | sway | Willow | 9 | river, farm
oryzoideae | sway | Rice | 1 | river, farm
green-grass | sway | Green grass | .6 | river, forest, jungle, steppe, garden, night, farm
bambusoideae | sway | Bamboo | 9 | jungle, mountain
arecaceae | sway | Coconut palm | 12 | jungle, coast
banana | sway | Banana plant | 4 | jungle, farm
polypodiales-kin | sway | Tree fern | 6 | jungle, bush
bromeliaceae | still | Pineapple plant | 1 | jungle
fern | sway | Fern | 1 | jungle, forest, garden, night
cactaceae | still | Saguaro cactus | 9 | desert
asparagaceae | still | Agave | 1.4 | desert
gnetales | still | Welwitschia | 1.2 | desert
gum-tree | sway | Eucalyptus | 14 | bush
grass-tree | sway | Grass tree | 3 | bush
red-rock | still | Red rock | 5 | bush
cycadales | sway | Cycad | 2 | bush
oak | sway | Oak | 14 | forest, night, farm, city
spruce | sway | Spruce | 16 | forest, mountain, night
log | still | Fallen log | 2 | forest, night
agaricomycetes | still | Fly agaric | .2 | forest, garden, night
nymphaeales | still | Water lily | .7 | river
equisetales | sway | Horsetail | .8 | river, forest
alismatales | sway | Swiss cheese plant | 1.5 | jungle
orchidaceae | sway | Orchid | .6 | jungle
cupressaceae | sway | Giant sequoia | 22 | forest, mountain
pezizomycetes | still | Morel | .15 | forest, garden
crag | still | Mountain peak | 24 | mountain
heather | sway | Heather | .5 | mountain, steppe
snowy-spruce | sway | Snowy spruce | 12 | mountain, forest
snow-mound | still | Snow heap | 2.5 | arctic, antarctic, mountain
ice-block | still | Ice block | 5 | arctic, antarctic
cotton-grass | sway | Cotton grass | .5 | arctic
sea-stack | still | Sea cliff | 14 | coast
driftwood | still | Driftwood | 2 | coast
marram | sway | Marram grass | 1 | coast
rhizophoraceae | sway | Mangrove | 6 | coast
daisy | sway | Daisy | .3 | garden, steppe, farm, city
coneflower | sway | Coneflower | .7 | garden, steppe
poppy | sway | Poppy | .5 | garden, steppe, farm
asteraceae | sway | Sunflower | 1.5 | garden, farm
iridaceae | sway | Iris | .7 | garden
lamiaceae | sway | Lavender | .6 | garden, city
liliales | sway | Tiger lily | .8 | garden
violaceae | sway | Pansy | .2 | garden, city
cucurbitaceae | still | Pumpkin | .6 | garden, farm
moonflower | sway | Moonflower | 1.6 | night
glow-mushrooms | still | Glowing mushrooms | .2 | night
stalagmite | still | Stalagmite | 4 | cave
stone-column | still | Stone column | 9 | cave
crystals | still | Amethyst crystals | 1.2 | cave
barn | still | Barn | 11 | farm
hay-bale | still | Hay bale | 1.5 | farm
fence | still | Wooden fence | 3 | farm, garden
apple-tree | sway | Apple tree | 6 | farm, garden
corn | sway | Corn | 2.3 | farm
town-house | still | House | 11 | city
street-lamp | still | Street lamp | 5 | city
traffic-light | still | Traffic light | 4 | city
bench | still | Park bench | 1.8 | city
hydrant | still | Fire hydrant | .8 | city
""".strip().splitlines()]
