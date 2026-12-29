/* bible_data.js - AudioMaps: Bible lands in the time of Jesus. Written by hand, not downloaded map data.
   Points are [longitude, latitude]. Water, regions and walls are simplified sketches. Routes are reasonable guesses.
   sure: how well a location is known: certain, likely, debated or unknown. ft: rough height above sea level in feet. */
globalThis.AMAP = globalThis.AMAP || {};
AMAP.bible = (() => {
    // ---------- The land ----------
    const land = {
        jerusalem: { name: 'Jerusalem', at: [35.2354, 31.7780], area: 'Judea', ft: 2450, sure: 'certain', about: 'The city of the temple, high in the hills of Judea. It has a map of its own.' },
        nazareth: { name: 'Nazareth', at: [35.2978, 32.7019], area: 'Galilee', ft: 1150, sure: 'certain', about: 'A small village in the hills of lower Galilee, where Jesus grew up.' },
        jordan: { name: 'Bethany beyond the Jordan', at: [35.5503, 31.8372], area: 'Perea', ft: -1200, sure: 'debated', about: 'Where John baptized, east of the Jordan. This point is Al-Maghtas in the country of Jordan, the traditional site. Some scholars look much farther north.' },
        wilderness: { name: 'The Judean wilderness', kind: 'nature', at: [35.4300, 31.8747], area: 'Judea', sure: 'unknown', about: 'Dry, steep country between Jerusalem and the Jordan. The Gospels name no exact spot. This point is the traditional Mount of Temptation above Jericho.' },
        cana: { name: 'Cana', at: [35.3028, 32.8222], area: 'Galilee', sure: 'debated', about: 'A Galilean village. This point is Khirbet Qana, which many archaeologists favour. Kafr Kanna, nearer Nazareth, is the traditional site.' },
        capernaum: { name: 'Capernaum', at: [35.5750, 32.8806], area: 'Galilee', ft: -680, sure: 'certain', about: 'A fishing town on the north shore of the Sea of Galilee, and the base for Jesus\'s ministry.' },
        sychar: { name: 'Sychar', at: [35.2853, 32.2094], area: 'Samaria', ft: 1600, sure: 'likely', about: 'A Samaritan town near Mount Gerizim. This point is Jacob\'s Well, whose location is well supported. The town was probably at nearby Askar.' },
        beatitudes: { name: 'The Mount of Beatitudes', kind: 'nature', at: [35.5556, 32.8808], area: 'Galilee', sure: 'unknown', about: 'A hill above the lake, the traditional place of the Sermon on the Mount. Matthew says only that it was a mountain.' },
        nain: { name: 'Nain', at: [35.3497, 32.6306], area: 'Galilee', sure: 'likely', about: 'A village south of Nazareth. The modern village of Nein keeps the name.' },
        gergesa: { name: 'Gergesa', at: [35.6504, 32.8261], area: 'the Decapolis', ft: -680, sure: 'debated', about: 'On the east shore of the Sea of Galilee. This point is Kursi, the traditional site. The Gospel manuscripts differ, naming the people as Gerasenes, Gadarenes or Gergesenes.' },
        bethsaida: { name: 'Bethsaida', at: [35.6192, 32.8933], area: 'the territory of Herod Philip', ft: -680, sure: 'debated', about: 'Home town of Peter, Andrew and Philip. This point is el-Araj by the shore, which recent finds favour. The other candidate is et-Tell, a little over a mile inland.' },
        gennesaret: { name: 'Gennesaret', at: [35.5389, 32.8690], area: 'Galilee', ft: -680, sure: 'likely', about: 'A fertile plain on the northwest shore of the lake.' },
        tyre: { name: 'Tyre', at: [35.1950, 33.2706], area: 'Phoenicia', ft: 0, sure: 'certain', about: 'A great port on the Mediterranean, outside Galilee, with a mostly Gentile population.' },
        sidon: { name: 'Sidon', at: [35.3714, 33.5606], area: 'Phoenicia', ft: 0, sure: 'certain', about: 'A Mediterranean port north of Tyre.' },
        decapolis: { name: 'The Decapolis', quiet: 1, at: [35.6594, 32.7789], area: 'the Decapolis', sure: 'unknown', about: 'A group of Greek-style cities, mostly east of the Jordan. This point is Hippos, one of those cities, above the lake.' },
        philippi: { name: 'Caesarea Philippi', at: [35.6944, 33.2481], area: 'the territory of Herod Philip', ft: 1150, sure: 'certain', about: 'A city at the foot of Mount Hermon, by one of the springs that feed the Jordan. Today it is Banias.' },
        transfiguration: { name: 'Mount Tabor', kind: 'nature', at: [35.3906, 32.6867], area: 'Galilee', ft: 1900, sure: 'debated', about: 'A round hill standing alone above the plain, the traditional Mount of Transfiguration. The Gospels say only a high mountain, and many scholars prefer Mount Hermon.' },
        hermon: { name: 'Mount Hermon', kind: 'nature', at: [35.8572, 33.4161], area: 'the far north', ft: 9200, sure: 'certain', about: 'The highest mountain in the region, often snowy. Many scholars think the Transfiguration happened on its slopes.' },
        bethany: { name: 'Bethany', at: [35.2564, 31.7717], area: 'Judea', ft: 2100, sure: 'certain', about: 'The village of Mary, Martha and Lazarus, on the far side of the Mount of Olives from Jerusalem.' },
        ephraim: { name: 'Ephraim', at: [35.3003, 31.9544], area: 'Judea', ft: 2850, sure: 'likely', about: 'A town near the wilderness, probably today\'s Taybeh.' },
        jericho: { name: 'Jericho', at: [35.4353, 31.8519], area: 'Judea', ft: -800, sure: 'certain', about: 'An oasis town in the Jordan valley, far below sea level. This point is the Jericho of Herod\'s day, a little south of the ancient mound.' },
        emmaus: { name: 'Emmaus', at: [35.1356, 31.8397], area: 'Judea', sure: 'debated', about: 'Luke puts it 60 stadia, about 7 miles, from Jerusalem. This point is el-Qubeiba, which fits that distance. Other candidates include Motza, which is closer, and Emmaus Nicopolis, which is much farther.' },
        magdala: { name: 'Magdala', at: [35.5156, 32.8250], area: 'Galilee', ft: -680, sure: 'certain', about: 'A fishing town on the west shore, and probably the home of Mary Magdalene.' },
        tiberias: { name: 'Tiberias', at: [35.5400, 32.7700], area: 'Galilee', ft: -680, sure: 'certain', about: 'The capital Herod Antipas built on the west shore. No Gospel says that Jesus went there.' },
        chorazin: { name: 'Chorazin', at: [35.5631, 32.9114], area: 'Galilee', sure: 'certain', about: 'A town in the hills above Capernaum, one of three that Jesus rebuked for not repenting.' },
        bethlehem: { name: 'Bethlehem', at: [35.2076, 31.7043], area: 'Judea', ft: 2500, sure: 'certain', about: 'The birthplace of Jesus and of King David, just south of Jerusalem.' },
        caesarea: { name: 'Caesarea', at: [34.8925, 32.5000], area: 'the coast', ft: 0, sure: 'certain', about: 'Herod the Great\'s harbour city on the Mediterranean, where Roman governors such as Pilate had their headquarters.' },
        samaria: { name: 'Samaria', at: [35.1889, 32.2764], area: 'Samaria', sure: 'certain', about: 'The old capital of the kingdom of Israel. Herod the Great rebuilt it and named it Sebaste. The region around it is also called Samaria.' },
        scythopolis: { name: 'Scythopolis', at: [35.5022, 32.5000], area: 'the Decapolis', sure: 'certain', about: 'The Beth Shean of the Old Testament. It was the one city of the Decapolis west of the Jordan.' },
        joppa: { name: 'Joppa', at: [34.7540, 32.0536], area: 'Judea', ft: 0, sure: 'certain', about: 'An old port on the Mediterranean. Jonah sailed from here, and Peter later stayed here.' },
        hebron: { name: 'Hebron', at: [35.1108, 31.5247], area: 'Judea', sure: 'certain', about: 'The town in the southern hills where Abraham and Sarah were buried.' },
        qumran: { name: 'Qumran', at: [35.4550, 31.7414], area: 'Judea', sure: 'certain', about: 'A settlement above the Dead Sea, near the caves where the Dead Sea Scrolls were found.' },
        machaerus: { name: 'Machaerus', at: [35.6242, 31.5672], area: 'Perea', sure: 'certain', about: 'A hilltop fortress of Herod Antipas. Josephus says John the Baptist was put to death here.' },
        carmel: { name: 'Mount Carmel', at: [35.0450, 32.7300], area: 'the coast', kind: 'nature', sure: 'likely', about: 'A long ridge that runs out to the Mediterranean. Elijah faced the prophets of Baal here. This point is near the middle of the ridge.' },
        gerizim: { name: 'Mount Gerizim', at: [35.2728, 32.2008], area: 'Samaria', ft: 2900, kind: 'nature', sure: 'certain', about: 'The holy mountain of the Samaritans, above Jacob\'s Well.' },
        nebo: { name: 'Mount Nebo', at: [35.7256, 31.7678], area: 'Perea', kind: 'nature', sure: 'likely', about: 'The mountain east of the Jordan where Moses looked out over the promised land.' },
        jezreel: { name: 'The Jezreel Valley', at: [35.3000, 32.6200], area: 'Galilee', kind: 'nature', sure: 'certain', about: 'A broad, fertile plain between Galilee and Samaria, and the scene of many battles. This point is near its middle.' },
        mountain: { name: 'The mountain above the lake', at: [35.6750, 32.8000], area: 'the Decapolis', kind: 'nature', sure: 'unknown', about: 'Matthew says Jesus went up a mountain by the Sea of Galilee, where crowds brought him blind and lame people. He names no mountain. Mark puts Jesus on the Decapolis side at this point, so this is a guess on that side.' },
        beersheba: { name: 'Beersheba', at: [34.8408, 31.2447], area: 'Judea', sure: 'certain', about: 'The southern edge of the settled land, where Abraham and Isaac dug wells.' },
        gaza: { name: 'Gaza', at: [34.4667, 31.5000], area: 'the coast', sure: 'certain', about: 'A chief city of the Philistines, where Samson was blinded and died.' },
        zorah: { name: 'Zorah', at: [34.9850, 31.7760], area: 'Judea', sure: 'likely', about: 'Samson\'s home town, on a ridge above the Valley of Sorek.' },
        timnah: { name: 'Timnah', at: [34.9110, 31.7850], area: 'Judea', sure: 'likely', about: 'A Philistine town where Samson went to marry.' },
        sorek: { name: 'The Valley of Sorek', at: [34.9500, 31.7650], area: 'Judea', kind: 'nature', sure: 'certain', about: 'The valley where Delilah lived, running from the hills down toward the coast.' },
        tirzah: { name: 'Tirzah', at: [35.3378, 32.2875], area: 'Samaria', sure: 'likely', about: 'An early capital of the northern kingdom of Israel, before Samaria.' },
        megiddo: { name: 'Megiddo', at: [35.1847, 32.5856], area: 'Samaria', sure: 'certain', about: 'An ancient fortress city guarding the pass into the Jezreel Valley. The name Armageddon comes from it.' },
        shiloh: { name: 'Shiloh', at: [35.2894, 32.0556], area: 'Samaria', sure: 'certain', about: 'Home of the tabernacle before the temple was built, and the place where Samuel grew up.' },
        engedi: { name: 'En Gedi', at: [35.3870, 31.4620], area: 'Judea', sure: 'certain', about: 'A spring and oasis beside the Dead Sea, where David hid from Saul.' },
        masada: { name: 'Masada', at: [35.3536, 31.3156], area: 'Judea', sure: 'certain', about: 'Herod the Great\'s fortress on a cliff above the Dead Sea. Jewish rebels made their last stand here after Jerusalem fell.' },
        damascus: { name: 'Damascus', at: [36.3064, 33.5117], area: 'Syria', sure: 'certain', about: 'An ancient city far to the northeast, beyond Mount Hermon.' },
    };
    const lakeSide = [[35.538, 32.871], [35.510, 32.832], [35.535, 32.735]], valley = [[35.50, 32.50], [35.51, 32.10]];   // west side of the lake, then the Jordan valley
    const down = [...lakeSide, ...valley, [35.44, 31.86]], ridge = [[35.25, 31.95]];
    // part: a new chapter of the journey. over: boat. via: points the route passes on the way to this stop.
    const ministry = { id: 'ministry', name: 'The ministry of Jesus', intro: 'The order follows a common harmony of the four Gospels. They do not always give the same order, so other harmonies differ.', stops: [
        { part: 'Beginnings', at: 'nazareth', text: 'Jesus leaves his home village to be baptized.', ref: 'Mark 1:9' },
        { at: 'jordan', via: valley, text: 'John baptizes Jesus in the Jordan.', ref: 'Matthew 3:13 to 17; John 1:28' },
        { at: 'wilderness', text: 'Jesus fasts forty days and is tempted.', ref: 'Matthew 4:1 to 11' },
        { at: 'cana', via: [[35.51, 32.10], [35.50, 32.50]], text: 'At a wedding, Jesus turns water into wine.', ref: 'John 2:1 to 11' },
        { at: 'jerusalem', via: [[35.50, 32.50], [35.51, 32.10], [35.44, 31.86]], text: 'At Passover he drives the traders from the temple, and Nicodemus visits him at night.', ref: 'John 2:13 to 3:21. Matthew, Mark and Luke place the clearing of the temple in his last week' },
        { at: 'sychar', via: ridge, text: 'He meets the Samaritan woman at Jacob\'s Well.', ref: 'John 4:1 to 42' },
        { part: 'Galilee', at: 'nazareth', via: [[35.29, 32.50]], text: 'He reads from Isaiah, promising sight for the blind, and his own town rejects him.', ref: 'Luke 4:16 to 30' },
        { at: 'capernaum', via: [[35.510, 32.832], [35.538, 32.871]], text: 'He makes his home by the lake and calls fishermen to follow him.', ref: 'Matthew 4:13 to 22' },
        { at: 'jerusalem', via: down, text: 'At the Pool of Bethesda, he heals a man who had been ill for 38 years.', ref: 'John 5:1 to 15' },
        { at: 'beatitudes', via: down.slice().reverse(), text: 'He gives the Sermon on the Mount.', ref: 'Matthew 5 to 7' },
        { at: 'capernaum', text: 'He heals the servant of a Roman centurion.', ref: 'Matthew 8:5 to 13; Luke 7:1 to 10' },
        { at: 'nain', via: lakeSide.slice(0, 2), text: 'He raises a widow\'s only son.', ref: 'Luke 7:11 to 17' },
        { at: 'gergesa', from: 'capernaum', over: 1, text: 'After calming a storm on the crossing, he frees the man called Legion.', ref: 'Mark 4:35 to 5:20' },
        { at: 'capernaum', over: 1, text: 'He raises the daughter of Jairus, then gives sight to two blind men.', ref: 'Matthew 9:18 to 31', more: 'The Gospels do not name the town, but it was probably Capernaum, which Matthew calls his own town.' },
        { at: 'bethsaida', over: 1, text: 'Near here he feeds five thousand people.', ref: 'Luke 9:10 to 17; John 6:1 to 14', more: 'Luke places the meal near Bethsaida. A later tradition places it at Tabgha, near Capernaum.' },
        { at: 'gennesaret', over: 1, text: 'He walks on the water by night, and the boat lands here.', ref: 'Mark 6:45 to 56' },
        { part: 'Beyond Galilee', at: 'tyre', via: [[35.35, 33.05]], text: 'He heals the daughter of a Gentile woman in the region of Tyre.', ref: 'Mark 7:24 to 30' },
        { at: 'sidon', text: 'He passes through Sidon on the way back toward the lake.', ref: 'Mark 7:31' },
        { at: 'decapolis', via: [[35.55, 33.30], [35.66, 33.00], [35.68, 32.86]], text: 'He heals a deaf man in the region of the Decapolis.', ref: 'Mark 7:31 to 37' },
        { at: 'bethsaida', via: [[35.665, 32.85]], text: 'He leads a blind man out of the village and restores his sight in two stages.', ref: 'Mark 8:22 to 26' },
        { at: 'philippi', text: 'Peter says, You are the Messiah.', ref: 'Mark 8:27 to 30; Matthew 16:13 to 20' },
        { at: 'transfiguration', via: [[35.60, 33.05], [35.50, 32.86]], text: 'He is transfigured before Peter, James and John.', ref: 'Matthew 17:1 to 8' },
        { at: 'capernaum', via: [[35.510, 32.832], [35.538, 32.871]], text: 'He teaches the disciples that the greatest must be a servant.', ref: 'Mark 9:33 to 37' },
        { part: 'Toward Jerusalem', at: 'jerusalem', via: [[35.538, 32.871], [35.510, 32.832], [35.36, 32.66], [35.29, 32.45], [35.28, 32.21], [35.25, 31.95]], text: 'At the Festival of Tabernacles, he sends a man born blind to wash in the Pool of Siloam.', ref: 'John 7 to 9' },
        { at: 'jordan', via: [[35.44, 31.85]], text: 'He withdraws across the Jordan, where John had first baptized.', ref: 'John 10:40 to 42' },
        { at: 'bethany', via: [[35.44, 31.85]], text: 'He raises Lazarus from the dead.', ref: 'John 11:1 to 44' },
        { at: 'ephraim', text: 'With his life in danger, he withdraws to a quiet town.', ref: 'John 11:54' },
        { at: 'jericho', text: 'Blind Bartimaeus receives his sight, and Zacchaeus climbs a tree to see Jesus.', ref: 'Mark 10:46 to 52; Luke 19:1 to 10' },
        { at: 'bethany', text: 'Mary anoints Jesus with costly perfume.', ref: 'John 12:1 to 8' },
        { part: 'Death and resurrection', at: 'jerusalem', text: 'He enters the city on a donkey. Within the week he is crucified, and on the third day he rises.', ref: 'Matthew 21 to 28', more: 'The Jerusalem map follows this week from place to place.' },
        { at: 'emmaus', text: 'The risen Jesus walks with two disciples, who know him when he breaks the bread.', ref: 'Luke 24:13 to 35' },
        { at: 'capernaum', from: 'jerusalem', via: down.slice().reverse(), text: 'He makes breakfast for the disciples by the lake.', ref: 'John 21:1 to 14', more: 'John says only that it was beside the lake. The traditional spot is Tabgha, just west of Capernaum.' },
        { at: 'bethany', via: down, text: 'Near here, on the Mount of Olives, he is taken up to heaven.', ref: 'Luke 24:50 to 51; Acts 1:9 to 12' },
    ] };
    const sight = { id: 'sight', name: 'Places where the blind received sight', intro: 'These are the places of the healings named in the Gospels, then the Damascus road.', stops: [
        { at: 'capernaum', text: 'Two blind men follow Jesus indoors, and he gives them sight.', ref: 'Matthew 9:27 to 31', more: 'The town is not named, but it was probably Capernaum.' },
        { at: 'bethsaida', via: [[35.590, 32.893]], text: 'Jesus leads a blind man out of the village and restores his sight in two stages.', ref: 'Mark 8:22 to 26' },
        { at: 'jerusalem', via: down, text: 'A man born blind washes in the Pool of Siloam and comes back seeing.', ref: 'John 9' },
        { at: 'jericho', text: 'Bartimaeus calls out from the roadside, and Jesus gives him sight.', ref: 'Mark 10:46 to 52', more: 'Matthew 20 tells of two blind men here. Luke 18 places the healing on the way into the town, and Mark on the way out.' },
        { at: 'jerusalem', text: 'Blind people come to Jesus in the temple, and he heals them.', ref: 'Matthew 21:14' },
        { at: 'damascus', via: [[35.25, 31.95], [35.29, 32.45], [35.50, 32.75], [35.50, 32.86], [35.61, 33.02]], text: 'Saul is struck blind on the road near here. In the city, Ananias lays hands on him and he sees again.', ref: 'Acts 9:1 to 19' },
    ] };
    const lakeTour = { id: 'lake', name: 'Around the Sea of Galilee', intro: 'This goes around the shore by place, not in the order of events.', stops: [
        { at: 'capernaum', text: 'The base for his ministry. He teaches in the synagogue here.', ref: 'Mark 1:21 to 28' },
        { at: 'beatitudes', text: 'By tradition, the Sermon on the Mount.', ref: 'Matthew 5 to 7' },
        { at: 'gennesaret', text: 'The boat lands here after Jesus walks on the water.', ref: 'Mark 6:45 to 56' },
        { at: 'magdala', text: 'Probably the home of Mary Magdalene.', ref: 'Luke 8:2' },
        { at: 'tiberias', text: 'Boats from Tiberias come looking for Jesus after he feeds the five thousand.', ref: 'John 6:23' },
        { at: 'gergesa', over: 1, text: 'He frees the man called Legion.', ref: 'Mark 5:1 to 20' },
        { at: 'bethsaida', via: [[35.655, 32.86]], text: 'He feeds five thousand near here, and later heals a blind man.', ref: 'Luke 9:10 to 17; Mark 8:22 to 26' },
        { at: 'chorazin', text: 'He rebukes this town, with Bethsaida and Capernaum, for not repenting.', ref: 'Matthew 11:20 to 24' },
    ] };
    const coast = [[35.40, 33.65], [35.366, 33.56], [35.29, 33.45], [35.193, 33.27], [35.10, 33.09], [35.07, 32.92], [35.03, 32.82], [34.955, 32.835], [34.915, 32.617], [34.89, 32.50], [34.85, 32.33], [34.75, 32.054], [34.63, 31.80], [34.545, 31.665], [34.43, 31.53], [34.20, 31.32]];
    const lake = [[35.60, 32.892], [35.635, 32.878], [35.648, 32.83], [35.64, 32.77], [35.61, 32.72], [35.575, 32.705], [35.562, 32.73], [35.545, 32.77], [35.518, 32.825], [35.541, 32.865], [35.565, 32.877], [35.578, 32.879]];
    const dead = [[35.53, 31.77], [35.565, 31.765], [35.59, 31.60], [35.57, 31.47], [35.55, 31.35], [35.45, 31.30], [35.50, 31.20], [35.48, 31.05], [35.40, 31.05], [35.37, 31.25], [35.39, 31.40], [35.46, 31.60], [35.48, 31.71]];
    const river = [[35.694, 33.248], [35.62, 33.18], [35.61, 33.07], [35.612, 32.95], [35.612, 32.888]], river2 = [[35.575, 32.707], [35.57, 32.64], [35.56, 32.50], [35.55, 32.30], [35.54, 32.10], [35.53, 31.95], [35.545, 31.84], [35.548, 31.766]];
    const LAND_WATER = [{ name: 'the Mediterranean Sea', ring: [...coast, [33.5, 31.2], [33.5, 33.8]] }, { name: 'the Sea of Galilee', ring: lake }, { name: 'the Dead Sea', ring: dead }];
    const LAND_AREAS = [
        { name: 'Galilee', ring: [[35.17, 33.08], [35.60, 33.08], [35.612, 32.888], [35.60, 32.80], [35.575, 32.705], [35.50, 32.62], [35.35, 32.59], [35.13, 32.68], [35.15, 32.85]] },
        { name: 'the territory of Herod Philip', ring: [[35.60, 33.08], [35.55, 33.30], [35.80, 33.35], [36.30, 33.10], [36.30, 32.75], [35.90, 32.78], [35.66, 32.84], [35.60, 32.84], [35.612, 32.888]] },
        { name: 'the Decapolis', ring: [[35.60, 32.84], [35.66, 32.84], [35.90, 32.78], [36.30, 32.75], [36.30, 31.90], [35.88, 31.90], [35.80, 32.30], [35.65, 32.42], [35.55, 32.40], [35.42, 32.42], [35.42, 32.55], [35.50, 32.62], [35.575, 32.705]] },
        { name: 'Perea', ring: [[35.55, 32.40], [35.65, 32.42], [35.80, 32.30], [35.88, 31.90], [35.80, 31.50], [35.57, 31.47], [35.56, 31.77], [35.545, 31.84], [35.53, 31.95], [35.54, 32.10]] },
        { name: 'Samaria', ring: [[34.90, 32.05], [34.80, 32.45], [34.88, 32.66], [35.13, 32.68], [35.35, 32.59], [35.42, 32.55], [35.42, 32.42], [35.55, 32.40], [35.54, 32.10], [35.30, 32.03]] },
        { name: 'Judea', ring: [[34.60, 32.17], [34.90, 32.05], [35.30, 32.03], [35.54, 32.10], [35.53, 31.95], [35.545, 31.84], [35.55, 31.50], [35.45, 31.22], [35.00, 31.20], [34.10, 31.30]] },
        { name: 'Phoenicia', ring: [[34.80, 32.66], [34.80, 33.00], [35.00, 33.70], [35.65, 33.65], [35.55, 33.30], [35.60, 33.08], [35.17, 33.08], [35.15, 32.85], [35.13, 32.68]] },
    ];
    const LAND_SHAPES = [
        { name: 'The Mediterranean coast', pts: coast, words: 'from Sidon in the north down to Gaza in the south, with the bump of Mount Carmel partway' },
        { name: 'The Sea of Galilee', pts: lake, closed: 1, words: 'a freshwater lake about 13 miles long and 8 miles wide, almost 700 feet below sea level. This goes clockwise from the north' },
        { name: 'The Jordan River', pts: [...river, ...river2], words: 'from the springs near Caesarea Philippi, through the Sea of Galilee, to the Dead Sea. The real river winds far more than this' },
        { name: 'The Dead Sea', pts: dead, closed: 1, words: 'the lowest lake on earth and very salty. This is a rough shape, reaching farther south than the lake does today. It goes clockwise from the north' },
    ];
    // Waters and valleys heard along their length from each stop.
    const LAND_LINES = [{ name: 'The Mediterranean Sea', pts: coast }, { name: 'The Sea of Galilee', pts: lake, closed: 1 }, { name: 'The Jordan River', pts: river }, { name: 'The Jordan River', pts: river2 }, { name: 'The Dead Sea', pts: dead, closed: 1 }];
    const water = { lines: LAND_LINES, water: LAND_WATER, rivers: [{ name: 'the Jordan', pts: river }, { name: 'the Jordan', pts: river2 }], areas: LAND_AREAS, elsewhere: 'the edge of the map' };

    // ---------- Jerusalem, about AD 30 ----------
    // Places inside the temple are set out in feet east (x) and north (y) of the Holy of Holies.
    const inTemple = (x, y = 0) => [35.2354 + x / 5280 / 58.8, 31.7780 + y / 5280 / 69.05];
    const city = {
        holiest: { name: 'The Holy of Holies', at: inTemple(0), area: 'the temple', sure: 'debated', about: 'The innermost room, which only the high priest entered, one day a year. Many scholars place it at the rock under today\'s Dome of the Rock. Others put the altar there, or the temple a little north or south.' },
        holyplace: { name: 'The Holy Place', at: inTemple(53), area: 'the temple', sure: 'debated', about: 'The long room with the lampstand, the table of the bread and the altar of incense.' },
        altar: { name: 'The altar', at: inTemple(191), area: 'the temple', sure: 'debated', about: 'The great altar of burnt offering, in the open air in front of the sanctuary.' },
        israel: { name: 'The Court of Israel', at: inTemple(246), area: 'the temple', sure: 'debated', about: 'A narrow strip where Jewish men stood to watch the sacrifices.' },
        women: { name: 'The Court of the Women', at: inTemple(382), area: 'the temple', sure: 'debated', about: 'A square court about 230 feet across, open to all Jewish worshippers. The offering boxes were here.' },
        gentiles: { name: 'The Court of the Gentiles', at: [35.2360, 31.7766], area: 'the temple mount', sure: 'likely', about: 'The great outer court, open to everyone. A low wall with warning signs kept Gentiles from going farther in.' },
        portico: { name: 'Solomon\'s Portico', at: [35.2371, 31.7782], area: 'the temple mount', sure: 'likely', about: 'A covered walk of columns along the east side of the temple mount.' },
        southsteps: { name: 'The southern steps', at: [35.2362, 31.7755], area: 'the lower city', sure: 'certain', about: 'A broad flight of stone steps up to the Huldah Gates, a main way in for pilgrims. Some of the original steps are still there.' },
        robinson: { name: 'Robinson\'s Arch', at: [35.2343, 31.7759], area: 'the lower city', sure: 'certain', about: 'A great arch that carried a stairway from the street up to the temple mount, at its southwest corner.' },
        antonia: { name: 'The Antonia Fortress', at: [35.2340, 31.7805], area: 'the north of the city', sure: 'certain', about: 'A fortress at the northwest corner of the temple mount, where Roman soldiers watched over the courts.' },
        bethesda: { name: 'The Pool of Bethesda', at: [35.2358, 31.7814], area: 'just outside the wall, to the north', sure: 'certain', about: 'Two large pools with five covered walks, just north of the temple. John says many blind, lame and paralysed people lay here.' },
        siloam: { name: 'The Pool of Siloam', at: [35.2353, 31.7706], area: 'the lower city', sure: 'certain', about: 'A wide stepped pool at the low southern end of the city, fed from the Gihon Spring. The pool of Jesus\'s day was found in 2004.' },
        gihon: { name: 'The Gihon Spring', kind: 'nature', at: [35.2367, 31.7731], area: 'the lower city', sure: 'certain', about: 'The city\'s ancient source of water. Hezekiah\'s Tunnel carries it to Siloam.' },
        upper: { name: 'The upper room', at: [35.2290, 31.7717], area: 'the upper city', sure: 'unknown', about: 'The traditional site on Mount Zion, in the southwest of the city. The Gospels do not say where it was.' },
        caiaphas: { name: 'The house of Caiaphas', at: [35.2320, 31.7713], area: 'the upper city', sure: 'debated', about: 'This point is the church of Saint Peter in Gallicantu, one of two traditional sites. The other is a little to the west.' },
        palace: { name: 'Herod\'s palace', at: [35.2282, 31.7748], area: 'the upper city', sure: 'certain', about: 'The great palace on the west side of the city. Most scholars now think that Pilate judged Jesus here, not at the Antonia Fortress.' },
        golgotha: { name: 'Golgotha', at: [35.2297, 31.7784], area: 'outside the wall, to the west', sure: 'likely', about: 'The place of the crucifixion. This point is the Church of the Holy Sepulchre, which stood outside the city wall at that time. The Garden Tomb, to the north, is a later suggestion.' },
        tomb: { name: 'The tomb', at: [35.2293, 31.7785], area: 'outside the wall, to the west', sure: 'likely', about: 'A new tomb in a garden near the place of the crucifixion. This point is also in the Church of the Holy Sepulchre.' },
        gethsemane: { name: 'Gethsemane', at: [35.2399, 31.7793], area: 'the foot of the Mount of Olives', sure: 'likely', about: 'An olive grove across the Kidron Valley from the temple. The name means oil press.' },
        olives: { name: 'The Mount of Olives', kind: 'nature', at: [35.2450, 31.7792], area: 'east of the city', sure: 'certain', about: 'A long ridge east of the city, higher than the temple, with the whole city laid out below it. This point is near the top.' },
        bethphage: { name: 'Bethphage', at: [35.2510, 31.7777], area: 'the Mount of Olives', sure: 'likely', about: 'A village on the Mount of Olives, on the road from Bethany.' },
        westernwall: { name: 'The Western Wall', at: [35.2345, 31.7767], area: 'the lower city', sure: 'certain', about: 'Part of the great wall Herod built to hold up the west side of the temple mount. It still stands, and is a place of prayer today.' },
        cityofdavid: { name: 'The City of David', at: [35.2358, 31.7738], area: 'the lower city', sure: 'certain', about: 'The narrow ridge south of the temple, where the oldest part of Jerusalem stood.' },
        hinnom: { name: 'The Hinnom Valley', at: [35.2300, 31.7690], area: 'outside the wall, to the south', kind: 'nature', sure: 'certain', about: 'The deep valley south and west of the city. Its Hebrew name became Gehenna, a word for hell.' },
        bethany: { name: 'Bethany', at: [35.2564, 31.7717], area: 'beyond the Mount of Olives', sure: 'certain', about: 'The village of Mary, Martha and Lazarus, a bit under two miles by road from Jerusalem.' },
    };
    const kidron = [[35.2384, 31.7850], [35.2386, 31.7800], [35.2384, 31.7770], [35.2375, 31.7735], [35.2365, 31.7700], [35.2360, 31.7680]];
    const mount = [[35.23355, 31.78055], [35.2367, 31.7809], [35.2373, 31.7760], [35.23455, 31.77578]];
    const walls = [[35.2276, 31.7768], [35.2310, 31.7770], [35.2312, 31.7795], [35.23355, 31.78055], [35.2367, 31.7809], [35.2373, 31.7760], [35.2370, 31.7725], [35.2358, 31.7702], [35.2320, 31.7703], [35.2283, 31.7705], [35.2274, 31.7735]];
    const lastDays = { id: 'week', name: 'The last week of Jesus', intro: 'From the days before Palm Sunday to Easter, in the usual order, and ending with the Ascension.', stops: [
        { part: 'Coming to the city', at: 'bethany', text: 'Jesus stays with friends in the village.', ref: 'John 12:1 to 8' },
        { at: 'bethphage', text: 'Two disciples fetch a young donkey for him to ride.', ref: 'Matthew 21:1 to 7' },
        { at: 'olives', text: 'Crowds spread cloaks and branches. In sight of the city, he weeps over it.', ref: 'Luke 19:37 to 44' },
        { at: 'gentiles', via: [[35.2399, 31.7785], [35.2362, 31.7755]], text: 'He overturns the money changers\' tables. Blind and lame people come to him, and he heals them.', ref: 'Matthew 21:12 to 14' },
        { at: 'women', text: 'He watches a poor widow give all she has.', ref: 'Mark 12:41 to 44' },
        { part: 'The last night', at: 'upper', via: [[35.2362, 31.7755], [35.2343, 31.7752]], text: 'He eats the Last Supper with his disciples and washes their feet.', ref: 'Luke 22:7 to 20; John 13' },
        { at: 'gethsemane', via: [[35.2353, 31.7700], [35.2372, 31.7710], [35.2392, 31.7770]], text: 'He prays in anguish, and is betrayed and arrested.', ref: 'Mark 14:32 to 50' },
        { at: 'caiaphas', via: [[35.2392, 31.7770], [35.2372, 31.7710], [35.2353, 31.7700]], text: 'He is questioned through the night, while Peter denies knowing him.', ref: 'Matthew 26:57 to 75' },
        { part: 'The cross and the empty tomb', at: 'palace', text: 'Pilate sentences him to death.', ref: 'John 18:28 to 19:16' },
        { at: 'golgotha', via: [[35.2280, 31.7768]], text: 'He is crucified.', ref: 'Mark 15:22 to 39', more: 'The traditional Way of the Cross starts from the Antonia Fortress instead. This route starts from Herod\'s palace.' },
        { at: 'tomb', text: 'He is buried close by. On the third day the tomb is empty.', ref: 'John 19:41 to 20:18' },
        { at: 'olives', via: [[35.2312, 31.7800], [35.2367, 31.7812], [35.2399, 31.7793]], text: 'Forty days later, he is taken up to heaven.', ref: 'Acts 1:3 to 12' },
    ] };
    const signs = { id: 'signs', name: 'Healing and teaching in Jerusalem', intro: 'These all come from the Gospel of John, in his order.', stops: [
        { at: 'bethesda', text: 'Many blind, lame and paralysed people lie here. Jesus heals a man who had been ill for 38 years.', ref: 'John 5:1 to 15' },
        { at: 'women', via: [[35.2374, 31.7812], [35.2373, 31.7792]], text: 'Teaching near the offering boxes, he says, I am the light of the world.', ref: 'John 8:12 to 20', more: 'John says he spoke by the treasury, which is usually placed in the Court of the Women.' },
        { at: 'siloam', via: [[35.2360, 31.7766], [35.2362, 31.7755], [35.2343, 31.7757], [35.2347, 31.7730]], text: 'A man born blind washes here and comes back seeing.', ref: 'John 9', more: 'The last part of this route follows the stepped street from the temple down to the pool, about 2,000 feet long. It was probably built under Pilate, about AD 30 or soon after.' },
        { at: 'portico', via: [[35.2347, 31.7730], [35.2343, 31.7757], [35.2362, 31.7755]], text: 'Walking here in winter, he says, I and the Father are one.', ref: 'John 10:22 to 39' },
    ] };
    const templeTour = { id: 'temple', name: 'Up through the temple', intro: 'The closer to the centre, the holier the place, and the fewer people could go in. Distances come from the Mishnah, and the exact position is debated.', stops: [
        { at: 'siloam', text: 'Many pilgrims probably washed here before going up.', ref: 'See John 9:7' },
        { at: 'southsteps', via: [[35.2347, 31.7730], [35.2343, 31.7757]], text: 'Broad steps climb to the gates in the south wall.', ref: 'See Psalm 122' },
        { at: 'gentiles', text: 'Everyone may come this far. Past the low wall, a Gentile faced death.', ref: 'Mark 11:15 to 17; Acts 21:28' },
        { at: 'portico', text: 'A covered walk where Jesus taught, and where the first believers met.', ref: 'John 10:23; Acts 5:12' },
        { at: 'women', text: 'Jewish men and women may enter. Most women stopped here.', ref: 'Mark 12:41 to 44' },
        { at: 'israel', text: 'Up fifteen curved steps and through a great gate. Jewish men stood here.', ref: 'Mishnah, Middot 2' },
        { at: 'altar', text: 'Priests offer the sacrifices here.', ref: 'Luke 1:8 to 9 describes a priest on duty' },
        { at: 'holyplace', text: 'Only priests on duty enter. Here the angel spoke to Zechariah.', ref: 'Luke 1:8 to 20' },
        { at: 'holiest', text: 'Only the high priest, one day a year. Its curtain tore when Jesus died.', ref: 'Leviticus 16; Mark 15:38', more: 'The Gospels do not say which of the temple\'s curtains tore. The inner one is the usual view.' },
    ] };

    // Podcast episodes, from blindnessinthebible.com/episodes.html, and the places on each map that they visit.
    // Episodes 7 to 9 name no place on these maps. Riblah, Babylon, Egypt and Sinai lie beyond them.
    const episodes = {
        1: { title: 'The Man Born Blind', url: 'https://blindnessinthebible.com/stories/man-born-blind.html' },
        2: { title: 'Bartimaeus at Jericho', url: 'https://blindnessinthebible.com/stories/bartimaeus.html' },
        3: { title: 'The Blind Man at Bethsaida', url: 'https://blindnessinthebible.com/stories/bethsaida.html' },
        4: { title: 'The Ones Who Followed', url: 'https://blindnessinthebible.com/stories/two-blind-men.html' },
        5: { title: 'The Blind in the Crowd', url: 'https://blindnessinthebible.com/stories/crowds-by-the-sea.html' },
        6: { title: 'The Answer to John', url: 'https://blindnessinthebible.com/stories/answer-to-john.html' },
        10: { title: 'The Blind Animal and the Altar', url: 'https://blindnessinthebible.com/law/blind-animals.html' },
        11: { title: 'The Last Thing He Saw', url: 'https://blindnessinthebible.com/stories/zedekiah.html' },
        12: { title: 'The Voice and the Hands', url: 'https://blindnessinthebible.com/stories/isaac.html' },
        13: { title: 'I know, my son', url: 'https://blindnessinthebible.com/stories/jacob.html' },
        14: { title: 'The voice in the night', url: 'https://blindnessinthebible.com/stories/eli.html' },
        15: { title: 'The sound of her feet', url: 'https://blindnessinthebible.com/stories/ahijah.html' },
        16: { title: 'Between the pillars', url: 'https://blindnessinthebible.com/stories/samson.html' },
        17: { title: 'A great light', url: 'https://blindnessinthebible.com/spiritual/a-great-light.html' },
        18: { title: 'Blind guides', url: 'https://blindnessinthebible.com/spiritual/blind-guides.html' },
    };
    const visits = {
        land: { jericho: [2], bethsaida: [3], capernaum: [4], mountain: [5], machaerus: [6], beersheba: [12], hebron: [13], shiloh: [14, 15], tirzah: [15], gaza: [16], zorah: [16], timnah: [16], sorek: [16], bethlehem: [17], jerusalem: [1, 5, 10, 11, 17, 18] },
        galilee: { bethsaida: [3], capernaum: [4], mountain: [5] },
        jerusalem: { siloam: [1], gentiles: [5, 10, 18], holyplace: [17] },
    };

    // Explorer locations: the main places heard around Jerusalem, and around the temple. Seas and valleys go by their name in lines.
    const LOOK_LAND = { near: ['sychar', 'jericho', 'jordan', 'bethany', 'The Dead Sea', 'hebron', 'bethlehem', 'joppa'],
                        far: ['nazareth', 'capernaum', 'The Sea of Galilee', 'hermon', 'damascus', 'gaza', 'caesarea'] };
    const LOOK_CITY = { near: ['bethesda', 'gethsemane', 'The Kidron Valley', 'southsteps', 'cityofdavid', 'westernwall', 'antonia'],
                        far: ['olives', 'bethany', 'siloam', 'caiaphas', 'upper', 'palace', 'golgotha'] };

    return { episodes, visits, maps: [
        { id: 'land', name: 'The whole land', hub: 'jerusalem', look: LOOK_LAND, start: 'nazareth', places: land, tours: [ministry, sight], box: [34.38, 31.20, 36.00, 33.65], near: 25, steps: [2, 5, 10, 20], step: 1, unit: 'mile', ...water, shapes: LAND_SHAPES },
        { id: 'galilee', name: 'Around the Sea of Galilee', hub: 'capernaum', start: 'capernaum', places: Object.fromEntries(['capernaum', 'beatitudes', 'gennesaret', 'magdala', 'tiberias', 'decapolis', 'gergesa', 'bethsaida', 'chorazin', 'mountain'].map(k => [k, land[k]])),
          tours: [lakeTour], box: [35.47, 32.68, 35.70, 32.93], near: 6, steps: [0.5, 1, 2], step: 1, unit: 'mile', ...water, shapes: LAND_SHAPES.slice(1, 2) },
        { id: 'jerusalem', name: 'Jerusalem in the time of Jesus', hub: 'holiest', hubName: 'the temple', look: LOOK_CITY, start: 'gentiles', places: city, tours: [lastDays, signs, templeTour], box: [35.2255, 31.7680, 35.2580, 31.7830], near: 0.4, steps: [100, 250, 500, 1000], step: 1, unit: 'foot',
          lines: [{ name: 'The Kidron Valley', pts: kidron, dry: 1 }], water: [], rivers: [{ name: 'the Kidron Valley', pts: kidron, dry: 1 }],
          areas: [{ name: 'the temple mount', ring: mount }, { name: 'the walled city', ring: walls }, { name: 'the Mount of Olives', ring: [[35.2392, 31.7850], [35.2540, 31.7850], [35.2600, 31.7680], [35.2385, 31.7680], [35.2392, 31.7770]] }], elsewhere: 'outside the city walls',
          shapes: [{ name: 'The city wall', pts: walls, closed: 1, words: 'as it probably ran in Jesus\'s day, clockwise from the west. The northern part is debated. The later third wall, farther north, had not been built yet' },
              { name: 'The temple mount', pts: mount, closed: 1, words: 'a huge stone platform built out by Herod the Great, clockwise from its northwest corner' },
              { name: 'The Kidron Valley', pts: kidron, words: 'from north to south, between the city and the Mount of Olives' }] },
    ] };
})();
