/* bible_paul.js - AudioMaps: Paul's world, from Jerusalem to Rome, about AD 35 to 62. Load after bible_data.js.
   Written by hand, not downloaded map data. Coasts and provinces are simplified sketches, and routes are reasonable guesses. */
(() => {
    const old = AMAP.bible.maps[0].places, same = id => old[id];
    // say: how to spell a name for the recorded voice.
    const P = {
        jerusalem: { ...same('jerusalem'), about: 'The city of the temple, and of the first church. It is on the other maps too.' },
        caesarea: { ...same('caesarea'), area: 'Judea', about: 'Herod\'s great harbour, and the seat of the Roman governor. Paul was held here for two years.' },
        joppa: same('joppa'), damascus: { ...same('damascus'), about: 'An ancient trading city at the edge of the desert, with a large Jewish community.' },
        tyre: { ...same('tyre'), area: 'Syria' }, sidon: { ...same('sidon'), area: 'Syria' }, hermon: { ...same('hermon'), area: 'Syria' },
        ptolemais: { name: 'Ptolemais', say: 'Tolemais', at: [35.09, 32.92], area: 'Syria', sure: 'certain', about: 'A port north of Mount Carmel, the Acco of the Old Testament and Acre today.' },
        antioch: { name: 'Antioch in Syria', at: [36.16, 36.20], area: 'Syria', sure: 'certain', about: 'One of the largest cities of the empire, where believers were first called Christians. Paul\'s journeys set out from here. Today it is Antakya, in Turkey.' },
        seleucia: { name: 'Seleucia', at: [35.95, 36.13], area: 'Syria', sure: 'certain', about: 'The harbour of Antioch, about 15 miles from the city.' },
        tarsus: { name: 'Tarsus', at: [34.89, 36.92], area: 'Cilicia', sure: 'certain', about: 'Paul\'s home town, a busy city of learning near the coast.' },
        taurus: { name: 'The Taurus Mountains', kind: 'nature', at: [34.75, 37.30], area: 'Cilicia', sure: 'certain', about: 'A high wall of mountains along the south of Asia Minor. This point is the Cilician Gates, the narrow pass above Tarsus.' },
        salamis: { name: 'Salamis', at: [33.89, 35.18], area: 'Cyprus', sure: 'certain', about: 'The largest city of Cyprus, on the east coast. Barnabas came from this island.' },
        paphos: { name: 'Paphos', at: [32.42, 34.77], area: 'Cyprus', sure: 'certain', about: 'The seat of the Roman governor, at the west end of Cyprus.' },
        perga: { name: 'Perga', at: [30.85, 36.96], area: 'Pamphylia', sure: 'certain', about: 'A city on the plain, a few miles from the sea.' },
        attalia: { name: 'Attalia', at: [30.70, 36.90], area: 'Pamphylia', sure: 'certain', about: 'The port for Perga. Today it is Antalya.' },
        pisidia: { name: 'Antioch in Pisidia', at: [31.19, 38.31], area: 'Galatia', ft: 4000, sure: 'certain', about: 'A Roman colony in the highlands, a hard climb from the coast.' },
        iconium: { name: 'Iconium', at: [32.49, 37.87], area: 'Galatia', ft: 3350, sure: 'certain', about: 'A crossroads city on the high plain. Today it is Konya.' },
        lystra: { name: 'Lystra', at: [32.34, 37.60], area: 'Galatia', sure: 'certain', about: 'A small Roman colony, and probably Timothy\'s home town. An inscription found at the mound carries its name.' },
        derbe: { name: 'Derbe', at: [33.36, 37.35], area: 'Galatia', sure: 'likely', about: 'A town at the edge of Galatia. This point is Kerti Huyuk, where an inscription naming Derbe was found. Some place it a little farther south.' },
        ancyra: { name: 'Ancyra', at: [32.86, 39.94], area: 'Galatia', sure: 'certain', about: 'The capital of Galatia. Today it is Ankara. Acts does not say that Paul came here.' },
        myra: { name: 'Myra', at: [29.98, 36.26], area: 'Lycia', sure: 'certain', about: 'A port where grain ships from Egypt called on the way to Rome. Saint Nicholas was later bishop here.' },
        patara: { name: 'Patara', at: [29.32, 36.28], area: 'Lycia', sure: 'certain', about: 'The main harbour of Lycia, now silted up behind a long beach.' },
        ephesus: { name: 'Ephesus', at: [27.34, 37.94], area: 'Asia', sure: 'certain', about: 'The greatest city of the province of Asia, home of the temple of Artemis. Its theatre still stands.' },
        miletus: { name: 'Miletus', at: [27.30, 37.53], area: 'Asia', sure: 'certain', about: 'An old port south of Ephesus. Its harbour has silted up, and the sea is now miles away.' },
        smyrna: { name: 'Smyrna', at: [27.17, 38.42], area: 'Asia', sure: 'certain', about: 'A fine harbour city, today Izmir. One of the seven churches of Revelation.' },
        pergamum: { name: 'Pergamum', at: [27.18, 39.13], area: 'Asia', sure: 'certain', about: 'A royal city on a steep hill. One of the seven churches of Revelation.' },
        thyatira: { name: 'Thyatira', at: [27.84, 38.92], area: 'Asia', sure: 'certain', about: 'A town known for its dyers, and the home of Lydia, who met Paul at Philippi. One of the seven churches of Revelation.' },
        sardis: { name: 'Sardis', at: [28.04, 38.49], area: 'Asia', sure: 'certain', about: 'The old capital of King Croesus. One of the seven churches of Revelation.' },
        laodicea: { name: 'Laodicea', at: [29.11, 37.84], area: 'Asia', sure: 'certain', about: 'One of the seven churches of Revelation, which speaks of salve for its blind eyes.' },
        colossae: { name: 'Colossae', at: [29.26, 37.79], area: 'Asia', sure: 'certain', about: 'A small town that received one of Paul\'s letters. He had not visited when he wrote it.' },
        troas: { name: 'Troas', at: [26.19, 39.76], area: 'Asia', sure: 'certain', about: 'The port for crossing between Asia and Macedonia.' },
        troy: { name: 'Troy', at: [26.26, 39.95], area: 'Asia', sure: 'likely', about: 'The city of Homer\'s story of the Trojan War, already ancient in Paul\'s day.' },
        assos: { name: 'Assos', at: [26.35, 39.50], area: 'Asia', sure: 'certain', about: 'A port on the south side of the cape, about 20 miles by road from Troas.' },
        cnidus: { name: 'Cnidus', say: 'Nidus', at: [27.40, 36.70], area: 'Asia', sure: 'certain', about: 'A harbour at the tip of a long, thin peninsula.' },
        mitylene: { name: 'Mitylene', at: [26.53, 39.10], area: 'the island of Lesbos', sure: 'certain', about: 'The chief town of the island of Lesbos.' },
        chios: { name: 'The island of Chios', say: 'The island of Kye-oss', at: [26.08, 38.40], area: 'the island of Chios', sure: 'certain', about: 'A long island close to the coast of Asia.' },
        samos: { name: 'The island of Samos', at: [26.85, 37.75], area: 'the island of Samos', sure: 'certain', about: 'A mountainous island just off the coast near Ephesus.' },
        patmos: { name: 'The island of Patmos', at: [26.55, 37.32], area: 'the island of Patmos', sure: 'certain', about: 'The small island where John wrote down the visions of Revelation.' },
        cos: { name: 'The island of Cos', say: 'The island of Koss', at: [27.20, 36.83], area: 'the island of Cos', sure: 'certain', about: 'The home of Hippocrates, the father of medicine.' },
        rhodes: { name: 'The island of Rhodes', at: [28.05, 36.28], area: 'the island of Rhodes', sure: 'certain', about: 'A large island, known for the fallen bronze giant called the Colossus.' },
        samothrace: { name: 'The island of Samothrace', at: [25.58, 40.46], area: 'the island of Samothrace', sure: 'certain', about: 'A mountain rising from the sea, a landmark for sailors.' },
        byzantium: { name: 'Byzantium', at: [28.94, 41.04], area: 'Thrace', sure: 'certain', about: 'A small city on the strait to the Black Sea. It later became Constantinople, and is Istanbul today.' },
        neapolis: { name: 'Neapolis', at: [24.41, 40.96], area: 'Macedonia', sure: 'certain', about: 'The port of Philippi. Today it is Kavala.' },
        philippi: { name: 'Philippi', at: [24.28, 41.01], area: 'Macedonia', sure: 'certain', about: 'A Roman colony on the great road across Macedonia. Paul later wrote a letter to its church.' },
        amphipolis: { name: 'Amphipolis', at: [23.85, 40.82], area: 'Macedonia', sure: 'certain', about: 'A city on the river Strymon. Paul passed through on the way to Thessalonica.' },
        thessalonica: { name: 'Thessalonica', at: [22.95, 40.65], area: 'Macedonia', sure: 'certain', about: 'The capital of Macedonia, a large port. Two of Paul\'s letters went to its church.' },
        berea: { name: 'Berea', at: [22.20, 40.52], area: 'Macedonia', sure: 'certain', about: 'A town at the foot of the mountains, west of Thessalonica. Today it is Veria.' },
        olympus: { name: 'Mount Olympus', kind: 'nature', at: [22.35, 40.08], area: 'Macedonia', ft: 9570, sure: 'certain', about: 'The highest mountain in Greece, thought of as the home of the Greek gods.' },
        nicopolis: { name: 'Nicopolis', at: [20.75, 39.03], area: 'Achaia', sure: 'certain', about: 'A city on the west coast of Greece. Paul planned to spend a winter here, as he told Titus.' },
        delphi: { name: 'Delphi', at: [22.50, 38.48], area: 'Achaia', sure: 'certain', about: 'The famous oracle on the slopes of Mount Parnassus. An inscription here helps to date Paul\'s stay in Corinth.' },
        athens: { name: 'Athens', at: [23.73, 37.98], area: 'Achaia', sure: 'certain', about: 'The old centre of Greek learning, full of temples and statues.' },
        corinth: { name: 'Corinth', at: [22.88, 37.905], area: 'Achaia', sure: 'certain', about: 'The capital of Achaia, a rich trading city by the narrow neck of land between two seas.' },
        cenchreae: { name: 'Cenchreae', say: 'Senkree-ee', at: [22.98, 37.885], area: 'Achaia', sure: 'certain', about: 'The eastern port of Corinth, and the home church of Phoebe.' },
        sparta: { name: 'Sparta', at: [22.43, 37.08], area: 'Achaia', sure: 'certain', about: 'The old warrior city of southern Greece.' },
        fairhavens: { name: 'Fair Havens', at: [24.80, 34.95], area: 'Crete', sure: 'likely', about: 'A small, open bay on the south coast of Crete, still called Kali Limenes, which means fair havens.' },
        phoenix: { name: 'Phoenix', at: [24.06, 35.21], area: 'Crete', sure: 'likely', about: 'The better harbour that the ship was trying to reach for the winter.' },
        ida: { name: 'Mount Ida', kind: 'nature', at: [24.77, 35.22], area: 'Crete', ft: 8060, sure: 'certain', about: 'The highest mountain on Crete.' },
        clauda: { name: 'The island of Clauda', at: [24.09, 34.84], area: 'the island of Clauda', sure: 'certain', about: 'A tiny island south of Crete, called Gavdos today.' },
        malta: { name: 'Malta', at: [14.40, 35.92], area: 'Malta', sure: 'likely', about: 'A small island south of Sicily. The traditional landing is Saint Paul\'s Bay on the north side, but other bays have been suggested.' },
        syracuse: { name: 'Syracuse', at: [15.25, 37.07], area: 'Sicily', sure: 'certain', about: 'The chief city of Sicily, founded by Greeks.' },
        etna: { name: 'Mount Etna', kind: 'nature', at: [15.00, 37.75], area: 'Sicily', ft: 11000, sure: 'certain', about: 'The great volcano of Sicily, still active.' },
        rhegium: { name: 'Rhegium', at: [15.72, 38.10], area: 'Italy', sure: 'certain', about: 'A port at the toe of Italy, on the narrow strait facing Sicily.' },
        brundisium: { name: 'Brundisium', at: [17.91, 40.62], area: 'Italy', sure: 'certain', about: 'The port at the heel of Italy, where travellers crossed to and from Greece.' },
        puteoli: { name: 'Puteoli', at: [14.14, 40.85], area: 'Italy', sure: 'certain', about: 'The great port near Naples where the grain ships unloaded.' },
        vesuvius: { name: 'Mount Vesuvius', kind: 'nature', at: [14.43, 40.82], area: 'Italy', ft: 4200, sure: 'certain', about: 'The volcano that buried Pompeii in AD 79, some 20 years after Paul passed by.' },
        appius: { name: 'The Forum of Appius', at: [12.99, 41.47], area: 'Italy', sure: 'certain', about: 'A stopping place on the Appian Way, about 40 miles from Rome.' },
        rome: { name: 'Rome', at: [12.48, 41.89], area: 'Italy', sure: 'certain', about: 'The capital of the empire, with perhaps a million people.' },
        alexandria: { name: 'Alexandria', at: [29.92, 31.19], area: 'Egypt', sure: 'certain', about: 'The great port of Egypt, whose grain ships fed Rome. Apollos came from here.' },
        cyrene: { name: 'Cyrene', at: [21.86, 32.80], area: 'Cyrenaica', sure: 'certain', about: 'A Greek city in North Africa, the home of Simon who carried the cross.' },
    };

    // ---------- Journeys. over: by ship. storm: a sea leg through the storm. toward: a place always heard ahead. ----------
    const up = [[35.25, 32.45], [35.12, 32.95], [35.25, 33.27], [35.45, 33.55], [35.60, 33.95], [35.95, 34.45], [36.0, 34.95], [36.0, 35.5]];   // the coast road, Jerusalem to Antioch
    const gates = [[36.25, 36.65], [36.0, 36.97], [35.3, 37.0]], sea = [[35.6, 36.05], [35.95, 36.13]];
    const saul = { id: 'saul', name: 'From Saul to Paul', intro: 'How Saul the persecutor became a follower of Jesus, before the great journeys.', stops: [
        { at: 'jerusalem', text: 'Saul sets out with letters to arrest the followers of Jesus.', ref: 'Acts 9:1 to 2' },
        { at: 'damascus', via: [[35.29, 32.45], [35.70, 32.70]], text: 'A light from heaven blinds Saul near the city. Three days later, Ananias lays hands on him and he sees again.', ref: 'Acts 9:3 to 19' },
        { at: 'jerusalem', via: [[35.70, 32.70], [35.29, 32.45]], text: 'The disciples are afraid of him, but Barnabas speaks up for him.', ref: 'Acts 9:26 to 28', more: 'In Galatians 1, Paul says that three years had passed, and that he had been in Arabia.' },
        { at: 'caesarea', text: 'With his life in danger, the believers bring him down to the coast.', ref: 'Acts 9:29 to 30' },
        { at: 'tarsus', over: 1, via: [[34.6, 32.7], [34.7, 34.5], [34.75, 36.4]], text: 'He sails home, and stays for some years.', ref: 'Acts 9:30; Galatians 1:21' },
        { at: 'antioch', via: gates.slice().reverse(), text: 'Barnabas brings him here, and they teach together for a year.', ref: 'Acts 11:25 to 26' },
    ] };
    const first = { id: 'first', name: 'The first missionary journey', intro: 'Paul and Barnabas sail to Cyprus, then climb into Galatia, about AD 46 to 48.', stops: [
        { part: 'Cyprus', at: 'antioch', text: 'The church prays, and sends out Barnabas and Saul.', ref: 'Acts 13:1 to 3' },
        { at: 'seleucia', text: 'They go down to the harbour and board a ship.', ref: 'Acts 13:4' },
        { at: 'salamis', over: 1, via: [[35.2, 35.7], [34.2, 35.2]], text: 'They preach in the synagogues, with John Mark to help them.', ref: 'Acts 13:5' },
        { at: 'paphos', via: [[33.6, 34.95], [33.0, 34.78]], text: 'A sorcerer named Elymas opposes them, and is struck blind for a time. The governor believes.', ref: 'Acts 13:6 to 12', more: 'From here on, Acts calls Saul by his Roman name, Paul.' },
        { part: 'Into Galatia', at: 'perga', over: 1, via: [[32.0, 35.1], [30.9, 36.6]], text: 'They land, and John Mark leaves them to go home.', ref: 'Acts 13:13' },
        { at: 'pisidia', via: [[30.9, 37.5]], text: 'Paul preaches in the synagogue. Many believe, but others drive him out.', ref: 'Acts 13:14 to 52' },
        { at: 'iconium', text: 'The city is divided, and they escape a plot to stone them.', ref: 'Acts 14:1 to 6' },
        { at: 'lystra', text: 'Paul heals a man who had never walked. Then a crowd stones Paul and leaves him for dead.', ref: 'Acts 14:8 to 20' },
        { at: 'derbe', text: 'They make many disciples, then turn back the way they came.', ref: 'Acts 14:20 to 21' },
        { part: 'The way home', at: 'lystra', text: 'They return to the town that stoned him, to encourage the believers.', ref: 'Acts 14:21 to 22' },
        { at: 'iconium', text: 'They strengthen the disciples here as well.', ref: 'Acts 14:21 to 22' },
        { at: 'pisidia', text: 'They choose elders for each church, with prayer and fasting.', ref: 'Acts 14:21 to 23' },
        { at: 'perga', via: [[30.9, 37.5]], text: 'This time they stop to preach.', ref: 'Acts 14:24 to 25' },
        { at: 'attalia', text: 'They come down to the port and find a ship.', ref: 'Acts 14:25 to 26' },
        { at: 'antioch', over: 1, via: [[30.75, 36.5], [32.6, 35.8], ...sea], text: 'Home again, they report how God opened a door of faith to the Gentiles.', ref: 'Acts 14:26 to 28' },
    ] };
    const second = { id: 'second', name: 'The second missionary journey', intro: 'With Silas, Paul crosses into Macedonia and Greece, about AD 49 to 52.', stops: [
        { part: 'Before the journey', at: 'jerusalem', text: 'A council agrees that Gentile believers need not be circumcised.', ref: 'Acts 15:1 to 29' },
        { at: 'antioch', via: up, text: 'Paul and Barnabas part ways over John Mark. Paul chooses Silas.', ref: 'Acts 15:30 to 40' },
        { part: 'Across Asia Minor', at: 'tarsus', via: gates, text: 'They pass through Cilicia, strengthening the churches.', ref: 'Acts 15:41', more: 'Acts does not name Tarsus here, but the main road ran through it.' },
        { at: 'derbe', via: [[34.75, 37.30], [34.2, 37.55]], text: 'They come over the mountains and revisit the church here.', ref: 'Acts 16:1' },
        { at: 'lystra', text: 'Young Timothy joins them.', ref: 'Acts 16:1 to 3' },
        { at: 'troas', via: [[32.49, 37.87], [31.19, 38.31], [30.2, 39.3], [28.0, 39.8]], text: 'In a night vision, a man of Macedonia calls, Come over and help us.', ref: 'Acts 16:6 to 10', more: 'Here the story begins to say we, so Luke may have joined them.' },
        { part: 'Macedonia', at: 'samothrace', over: 1, via: [[26.0, 39.85], [25.75, 40.35]], text: 'With a good wind, they reach the island in a day.', ref: 'Acts 16:11' },
        { at: 'neapolis', over: 1, via: [[25.3, 40.6]], text: 'They land in Macedonia, in what we now call Europe.', ref: 'Acts 16:11' },
        { at: 'philippi', text: 'Lydia believes. Paul and Silas are jailed, and an earthquake opens the doors.', ref: 'Acts 16:12 to 40' },
        { at: 'thessalonica', via: [[23.87, 40.84], [23.4, 40.68]], text: 'Some believe, but a mob forces them to leave by night.', ref: 'Acts 17:1 to 10' },
        { at: 'berea', via: [[22.7, 40.72]], text: 'The people here examine the scriptures every day to see if it is true.', ref: 'Acts 17:10 to 14' },
        { part: 'Greece', at: 'athens', over: 1, via: [[22.62, 40.42], [22.9, 40.2], [23.5, 39.3], [24.4, 38.75], [24.75, 38.0], [24.1, 37.55], [23.62, 37.92]], text: 'Paul speaks on Mars Hill about the unknown god.', ref: 'Acts 17:15 to 34' },
        { at: 'corinth', via: [[23.4, 38.03], [23.05, 37.96]], text: 'He makes tents with Aquila and Priscilla, and stays a year and a half.', ref: 'Acts 18:1 to 17' },
        { at: 'cenchreae', text: 'He has his hair cut because of a vow, and takes ship.', ref: 'Acts 18:18' },
        { part: 'The way home', at: 'ephesus', over: 1, via: [[23.2, 37.8], [23.9, 37.5], [26.0, 37.55], [26.9, 37.9]], text: 'He makes a short visit and promises to return.', ref: 'Acts 18:19 to 21' },
        { at: 'caesarea', over: 1, via: [[26.9, 37.9], [26.45, 37.6], [26.75, 36.9], [27.3, 36.55], [27.6, 35.6], [32.0, 34.2]], text: 'He lands in Judea after a long voyage.', ref: 'Acts 18:22' },
        { at: 'jerusalem', text: 'He goes up and greets the church.', ref: 'Acts 18:22', more: 'Acts says only that he went up and greeted the church, which most take to mean Jerusalem.' },
        { at: 'antioch', via: up, text: 'He returns to the church that sent him.', ref: 'Acts 18:22' },
    ] };
    const third = { id: 'third', name: 'The third missionary journey', intro: 'Paul settles in Ephesus, visits Greece again, and sails for Jerusalem, about AD 52 to 57.', stops: [
        { part: 'Ephesus', at: 'antioch', text: 'Paul sets out once more, by land.', ref: 'Acts 18:23' },
        { at: 'pisidia', via: [...gates, [34.89, 36.92], [34.75, 37.30], [33.36, 37.35], [32.49, 37.87]], text: 'He goes from place to place, strengthening the disciples.', ref: 'Acts 18:23', more: 'Acts names only the regions, Galatia and Phrygia. Antioch in Pisidia is a likely stop.' },
        { at: 'ephesus', via: [[29.4, 38.1], [28.2, 37.9]], text: 'He teaches for more than two years, until the silversmiths start a riot.', ref: 'Acts 19' },
        { part: 'Macedonia and Greece', at: 'troas', via: [[27.35, 38.42], [27.2, 39.15], [27.0, 39.65], [26.4, 39.58]], text: 'A door opens here, but he is restless, because Titus has not come.', ref: '2 Corinthians 2:12 to 13' },
        { at: 'philippi', over: 1, via: [[26.0, 39.85], [25.3, 40.6], [24.42, 40.92]], text: 'He encourages the churches of Macedonia.', ref: 'Acts 20:1 to 2; 2 Corinthians 7:5 to 7', more: 'Acts names only Macedonia. Philippi is a likely stop.' },
        { at: 'corinth', via: [[23.87, 40.84], [23.4, 40.68], [22.9, 40.7], [22.2, 40.52], [22.0, 39.7], [22.3, 38.75], [23.25, 38.3], [23.4, 38.05], [23.05, 37.96]], text: 'He stays three months, and probably writes his letter to the Romans.', ref: 'Acts 20:2 to 3', more: 'Acts says only that he was in Greece. Corinth is the usual view.' },
        { at: 'philippi', via: [[23.05, 37.96], [23.4, 38.05], [23.25, 38.3], [22.3, 38.75], [22.0, 39.7], [22.2, 40.52], [22.9, 40.7], [23.4, 40.68], [23.87, 40.84]], text: 'A plot against him changes his plans, so he goes back by land and keeps Passover here.', ref: 'Acts 20:3 to 6' },
        { part: 'Down the coast', at: 'troas', over: 1, via: [[24.42, 40.92], [25.3, 40.6], [26.0, 39.85]], text: 'Young Eutychus falls asleep and drops from a window. Paul finds him alive.', ref: 'Acts 20:6 to 12' },
        { at: 'assos', text: 'Paul walks here alone, and meets his friends on the ship.', ref: 'Acts 20:13 to 14' },
        { at: 'mitylene', over: 1, via: [[26.4, 39.42], [26.65, 39.2]], text: 'They sail on to the island of Lesbos.', ref: 'Acts 20:14' },
        { at: 'chios', over: 1, via: [[26.68, 38.9], [26.25, 38.7]], text: 'They pass close by the island the next day.', ref: 'Acts 20:15' },
        { at: 'samos', over: 1, via: [[26.22, 38.2], [26.5, 37.95]], text: 'They touch at the island, passing by Ephesus to save time.', ref: 'Acts 20:15 to 16' },
        { at: 'miletus', over: 1, via: [[26.9, 37.6], [27.1, 37.5]], text: 'The elders of Ephesus come to him, and they part in tears.', ref: 'Acts 20:15 to 38' },
        { at: 'cos', over: 1, via: [[27.1, 37.4], [27.0, 36.95]], text: 'They sail straight to the island.', ref: 'Acts 21:1' },
        { at: 'rhodes', over: 1, via: [[27.4, 36.75], [27.3, 36.6], [27.9, 36.5]], text: 'They reach the island the next day.', ref: 'Acts 21:1' },
        { part: 'To Jerusalem', at: 'patara', over: 1, via: [[28.3, 36.4], [29.2, 36.2]], text: 'They change to a larger ship, bound for Phoenicia.', ref: 'Acts 21:1 to 2' },
        { at: 'tyre', over: 1, via: [[29.3, 36.1], [32.2, 34.4], [35.0, 33.3]], text: 'They stay a week. Families kneel with him on the beach to say goodbye.', ref: 'Acts 21:3 to 6' },
        { at: 'ptolemais', over: 1, via: [[35.05, 33.2], [34.98, 32.98]], text: 'They greet the believers, and stay one day.', ref: 'Acts 21:7' },
        { at: 'caesarea', via: [[35.12, 32.75], [35.0, 32.6]], text: 'At the house of Philip, the prophet Agabus warns that Paul will be bound.', ref: 'Acts 21:8 to 14' },
        { at: 'jerusalem', text: 'The believers welcome him gladly.', ref: 'Acts 21:15 to 17' },
    ] };
    const voyage = { id: 'voyage', name: 'The voyage to Rome', toward: 'rome', intro: 'Paul is taken to Rome as a prisoner, through storm and shipwreck, about AD 57 to 62.', stops: [
        { part: 'A prisoner', at: 'jerusalem', text: 'A crowd seizes Paul in the temple, and Roman soldiers arrest him.', ref: 'Acts 21:27 to 36' },
        { at: 'caesarea', text: 'He is held for two years, until he appeals to Caesar.', ref: 'Acts 23:23 to 26:32' },
        { part: 'By sea', at: 'sidon', over: 1, via: [[34.8, 32.75], [35.05, 33.3], [35.3, 33.58]], text: 'A kind centurion lets him visit his friends.', ref: 'Acts 27:1 to 3' },
        { at: 'myra', over: 1, via: [[35.2, 34.6], [34.75, 35.75], [33.5, 35.8], [31.5, 35.9], [30.0, 36.1]], text: 'They board a grain ship bound for Italy.', ref: 'Acts 27:4 to 6' },
        { at: 'cnidus', over: 1, via: [[30.0, 36.1], [29.2, 36.15], [28.35, 36.6], [27.45, 36.62]], text: 'After many slow days against the wind, they only just get this far.', ref: 'Acts 27:7', more: 'Acts says they arrived off Cnidus, and could go no farther that way.' },
        { at: 'fairhavens', over: 1, via: [[27.2, 36.4], [26.55, 35.2], [26.0, 34.85], [24.9, 34.85]], text: 'Paul warns them not to sail on, but they do.', ref: 'Acts 27:7 to 12' },
        { part: 'The storm', at: 'clauda', over: 1, storm: 1, via: [[24.7, 34.86], [24.3, 34.95]], text: 'A violent northeast wind sweeps the ship away.', ref: 'Acts 27:13 to 20' },
        { at: 'malta', over: 1, storm: 1, via: [[23.0, 34.9], [18.5, 35.4], [14.7, 36.0]], text: 'After two weeks adrift, the ship breaks up on the shore, and all 276 people live.', ref: 'Acts 27:27 to 28:10', more: 'Here Paul is bitten by a viper and unharmed, and heals the father of Publius.' },
        { part: 'Italy', at: 'syracuse', over: 1, via: [[14.6, 36.1], [15.3, 36.6], [15.4, 37.0]], text: 'After three months they sail again, and stop here three days.', ref: 'Acts 28:11 to 12' },
        { at: 'rhegium', over: 1, via: [[15.45, 37.4], [15.6, 37.95]], text: 'They wait one day for a south wind.', ref: 'Acts 28:13' },
        { at: 'puteoli', over: 1, via: [[15.625, 38.15], [15.63, 38.27], [15.6, 38.5], [14.6, 40.0], [14.05, 40.7]], text: 'They land, and stay with believers for a week.', ref: 'Acts 28:13 to 14' },
        { at: 'appius', via: [[14.0, 41.15], [13.6, 41.33], [13.25, 41.32]], text: 'Believers from Rome walk out to meet him, and he takes courage.', ref: 'Acts 28:15' },
        { at: 'rome', text: 'Under guard for two years, he welcomes everyone who comes to him.', ref: 'Acts 28:16 to 31', more: 'He quotes Isaiah, about people who have closed their eyes.' },
    ] };

    // ---------- Coasts, going around the sea from North Africa to Italy ----------
    const africa = [[19.0, 30.3], [20.0, 31.0], [20.1, 32.1], [21.7, 32.92], [23.1, 32.6], [25.2, 31.6], [27.2, 31.35], [28.9, 30.85], [30.0, 31.25], [31.0, 31.6], [32.3, 31.25], [33.1, 31.1], [34.2, 31.32]];
    const levant = [[34.43, 31.53], [34.545, 31.665], [34.75, 32.054], [34.89, 32.50], [34.955, 32.835], [35.07, 32.92], [35.193, 33.27], [35.366, 33.56], [35.47, 33.90], [35.80, 34.45], [35.86, 34.90], [35.76, 35.52], [35.92, 36.10], [35.78, 36.32], [36.17, 36.59], [36.10, 36.85]];
    const south = [[35.80, 36.78], [35.38, 36.55], [34.65, 36.80], [33.95, 36.30], [32.83, 36.02], [32.00, 36.54], [31.39, 36.77], [30.70, 36.88], [30.55, 36.60], [30.40, 36.21], [29.95, 36.22], [29.31, 36.26], [29.10, 36.62], [28.75, 36.70], [28.27, 36.80], [27.37, 36.69]];
    const west = [[28.30, 37.03], [27.42, 37.03], [27.25, 37.50], [27.05, 37.68], [27.24, 37.94], [26.78, 38.18], [26.30, 38.32], [26.40, 38.66], [27.10, 38.43], [26.75, 38.67], [27.00, 38.93], [26.93, 39.55], [26.34, 39.48], [26.07, 39.47], [26.15, 39.76], [26.17, 40.02]];
    const macedonia = [[26.60, 40.50], [26.80, 40.62], [26.05, 40.73], [25.87, 40.84], [24.98, 40.93], [24.41, 40.94], [23.85, 40.77], [23.75, 40.70], [23.90, 40.38], [24.33, 40.13], [23.80, 40.25], [23.97, 39.95], [23.50, 40.20], [23.35, 39.95], [23.30, 40.20], [22.85, 40.50], [22.95, 40.63], [22.65, 40.50], [22.60, 40.20], [22.75, 39.90], [23.20, 39.35], [23.10, 39.15], [22.95, 39.33], [23.00, 38.90], [22.60, 38.87]];
    const greece = [[23.30, 38.62], [23.60, 38.38], [24.05, 38.20], [24.02, 37.65], [23.63, 37.93], [23.35, 37.98], [23.00, 37.89], [23.16, 37.64], [23.50, 37.42], [22.75, 37.55], [22.90, 37.00], [23.19, 36.44], [22.57, 36.76], [22.48, 36.39], [22.10, 37.00], [21.70, 36.80], [21.30, 37.65], [21.15, 37.88], [21.73, 38.25], [22.10, 38.20], [22.70, 38.00], [22.88, 37.94], [23.15, 38.10], [22.80, 38.25], [22.40, 38.35], [21.85, 38.35], [21.10, 38.35], [20.75, 38.80], [20.70, 39.02], [20.30, 39.30], [20.00, 39.70]];
    const dalmatia = [[19.40, 40.30], [19.45, 41.31], [19.60, 41.80], [18.10, 42.65], [17.00, 43.05], [16.50, 43.50], [15.20, 44.10], [13.90, 44.60], [12.50, 44.30]];
    const italy = [[13.50, 43.60], [13.90, 43.00], [14.20, 42.45], [14.75, 42.08], [15.30, 41.93], [16.15, 41.88], [15.90, 41.55], [16.90, 41.13], [17.95, 40.65], [18.50, 40.15], [18.35, 39.80], [17.95, 40.05], [17.20, 40.45], [16.60, 39.90], [16.55, 39.70], [17.15, 39.40], [17.15, 38.95], [16.60, 38.80], [16.55, 38.40], [16.05, 37.92], [15.68, 37.97], [15.66, 38.22], [15.85, 38.55], [16.20, 38.75], [16.05, 39.20], [15.75, 39.95], [15.30, 40.02], [14.95, 40.25], [14.75, 40.65], [14.35, 40.58], [14.10, 40.82], [13.55, 41.22], [13.05, 41.24], [12.60, 41.45], [12.25, 41.74], [11.75, 42.10], [11.10, 42.40], [10.50, 42.95], [10.20, 43.90]];
    const cyprus = [[32.28, 35.10], [32.40, 34.74], [32.95, 34.57], [33.05, 34.68], [33.60, 34.82], [34.00, 34.97], [33.92, 35.18], [34.05, 35.33], [34.58, 35.69], [33.90, 35.42], [33.30, 35.35], [32.92, 35.40], [32.80, 35.16]];
    const crete = [[23.55, 35.50], [24.10, 35.58], [24.80, 35.40], [25.75, 35.33], [26.32, 35.25], [26.20, 35.00], [25.60, 34.98], [24.75, 34.93], [24.73, 35.08], [24.10, 35.18], [23.55, 35.25]];
    const sicily = [[12.43, 37.90], [12.70, 38.15], [13.35, 38.20], [14.30, 38.03], [15.58, 38.27], [15.30, 37.85], [15.10, 37.50], [15.30, 37.05], [15.10, 36.67], [14.40, 36.80], [13.50, 37.28], [12.60, 37.57]];
    const isle = (name, ring) => ({ name: 'the island of ' + name, ring });
    const islands = [
        { name: 'Cyprus', ring: cyprus }, { name: 'Crete', ring: crete }, { name: 'Sicily', ring: sicily }, { name: 'Malta', ring: [[14.33, 35.98], [14.40, 35.80], [14.57, 35.83], [14.42, 35.98]] },
        isle('Rhodes', [[27.72, 35.90], [28.10, 36.08], [28.24, 36.45], [28.00, 36.40], [27.72, 36.17]]), isle('Cos', [[26.92, 36.70], [27.35, 36.84], [27.30, 36.92], [26.95, 36.80]]),
        isle('Samos', [[26.57, 37.72], [26.95, 37.65], [27.02, 37.72], [26.85, 37.82], [26.60, 37.80]]), isle('Chios', [[25.95, 38.20], [26.15, 38.30], [26.15, 38.55], [25.90, 38.60], [25.97, 38.40]]),
        isle('Lesbos', [[25.85, 39.20], [26.35, 38.98], [26.60, 39.05], [26.40, 39.35], [26.00, 39.33]]), isle('Patmos', [[26.50, 37.28], [26.60, 37.30], [26.57, 37.38]]),
        isle('Samothrace', [[25.45, 40.45], [25.65, 40.40], [25.70, 40.50], [25.50, 40.52]]), isle('Lemnos', [[25.05, 39.90], [25.40, 39.85], [25.40, 40.00], [25.10, 40.00]]),
        isle('Euboea', [[23.00, 38.88], [23.30, 39.03], [23.70, 38.75], [24.15, 38.62], [24.57, 38.02], [24.20, 38.28], [23.70, 38.45], [23.40, 38.72]]), isle('Corcyra', [[19.65, 39.80], [20.00, 39.40], [19.92, 39.80]]),
        isle('Clauda', [[24.04, 34.86], [24.12, 34.80], [24.13, 34.87]]),
    ];
    const provinces = [
        ['Judea', [[33.90, 31.20], [34.70, 32.65], [35.10, 32.70], [35.60, 32.80], [35.60, 31.30], [34.90, 30.90]]],
        ['Syria', [[34.70, 32.65], [35.10, 32.70], [35.60, 32.80], [36.90, 32.30], [38.00, 33.00], [38.50, 37.50], [36.70, 37.20], [36.35, 36.90], [35.90, 36.45], [35.50, 36.20], [34.80, 34.00]]],
        ['Arabia', [[35.60, 32.80], [36.90, 32.30], [39.00, 32.50], [39.00, 29.00], [34.90, 29.00], [34.90, 30.90], [35.60, 31.30]]],
        ['Cilicia', [[35.50, 36.20], [35.90, 36.45], [36.35, 36.90], [36.70, 37.20], [35.90, 37.90], [34.60, 37.50], [33.90, 36.85], [32.90, 36.60], [32.50, 36.30], [32.40, 35.90], [34.00, 36.00]]],
        ['Cappadocia', [[36.70, 37.20], [38.50, 37.50], [39.00, 40.00], [35.50, 40.20], [34.00, 39.30], [34.00, 38.00], [34.60, 37.50], [35.90, 37.90]]],
        ['Galatia', [[33.90, 36.85], [34.60, 37.50], [34.00, 38.00], [34.00, 39.30], [35.50, 40.20], [33.50, 41.00], [32.00, 40.60], [31.00, 39.30], [30.80, 38.60], [30.50, 37.90], [30.70, 37.50], [31.60, 37.25], [32.90, 36.60]]],
        ['Pamphylia', [[30.45, 36.70], [30.55, 37.20], [30.70, 37.50], [31.60, 37.25], [32.90, 36.60], [32.50, 36.30], [32.40, 35.90], [30.75, 36.30]]],
        ['Lycia', [[28.90, 36.90], [29.60, 37.10], [30.55, 37.20], [30.45, 36.70], [30.75, 36.30], [30.50, 35.90], [28.80, 36.20]]],
        ['Asia', [[28.90, 36.90], [28.80, 36.20], [27.00, 36.00], [25.70, 38.00], [25.70, 39.90], [26.30, 40.00], [26.70, 40.42], [27.80, 40.40], [28.60, 40.30], [29.50, 39.80], [31.00, 39.30], [30.80, 38.60], [30.50, 37.90], [30.70, 37.50], [30.55, 37.20], [29.60, 37.10]]],
        ['Bithynia and Pontus', [[28.60, 40.30], [29.10, 40.95], [29.15, 41.25], [31.40, 41.50], [33.30, 42.20], [35.10, 42.30], [39.00, 41.50], [39.00, 40.00], [35.50, 40.20], [33.50, 41.00], [32.00, 40.60], [31.00, 39.30], [29.50, 39.80]]],
        ['Thrace', [[24.75, 40.70], [24.60, 41.70], [24.00, 42.60], [28.20, 42.80], [29.15, 41.25], [29.10, 40.95], [27.00, 40.50], [26.70, 40.42], [26.30, 40.00], [26.00, 40.30]]],
        ['Macedonia', [[24.75, 40.70], [24.60, 41.70], [22.50, 42.00], [21.00, 41.90], [19.30, 41.90], [19.20, 40.30], [20.50, 40.10], [21.20, 39.60], [21.30, 39.00], [22.60, 38.95], [23.30, 39.00], [24.60, 39.70]]],
        ['Achaia', [[19.20, 40.30], [20.50, 40.10], [21.20, 39.60], [21.30, 39.00], [22.60, 38.95], [23.30, 39.00], [24.80, 38.50], [24.80, 37.00], [23.40, 36.20], [21.00, 36.30], [19.00, 39.00]]],
        ['Illyricum', [[15.00, 44.50], [21.00, 44.50], [21.00, 41.90], [19.30, 41.90], [18.00, 42.00]]], ['Moesia', [[21.00, 44.50], [30.00, 44.50], [28.20, 42.80], [24.00, 42.60], [24.60, 41.70], [22.50, 42.00], [21.00, 41.90]]],
        ['Italy', [[10.00, 45.00], [14.00, 44.60], [14.50, 43.50], [16.50, 42.20], [19.00, 40.50], [18.50, 39.50], [17.50, 38.50], [16.20, 37.70], [15.62, 37.80], [15.62, 38.25], [15.50, 39.00], [10.00, 42.00]]],
        ['Egypt', [[25.20, 32.00], [34.00, 31.60], [33.90, 31.20], [34.90, 30.90], [34.90, 29.00], [25.20, 29.00]]], ['Cyrenaica', [[19.00, 33.30], [25.20, 33.00], [25.20, 29.00], [19.00, 29.00]]],
    ].map(([name, ring]) => ({ name, ring }));

    AMAP.bible.visits.paul = { jerusalem: AMAP.bible.visits.land.jerusalem };
    AMAP.bible.maps.push({ id: 'paul', name: 'Paul\'s world, from Jerusalem to Rome', wide: 1, hub: 'jerusalem', start: 'antioch', places: P, tours: [first, second, third, saul, voyage], box: [11.5, 31.0, 37.0, 43.0],
        near: 150, steps: [10, 25, 50, 100], step: 2, unit: 'mile', lines: [], rivers: [], areas: [...islands, ...provinces], elsewhere: 'land at the edge of the map',
        land: [{ ring: [...africa, ...levant, ...south, ...west, ...macedonia, ...greece, ...dalmatia, ...italy, [10.2, 45], [39, 45], [39, 29], [19, 29]] }, ...islands],
        water: [{ name: 'the Sea of Marmara', ring: [[26.17, 40.00], [26.40, 40.15], [26.75, 40.42], [27.30, 40.35], [27.90, 40.40], [28.90, 40.37], [29.40, 40.50], [29.40, 40.75], [29.00, 41.00], [28.20, 41.05], [27.50, 40.97], [27.00, 40.60], [26.65, 40.45], [26.30, 40.22], [26.12, 40.05]] },
            { name: 'the Black Sea', ring: [[28.0, 43.5], [27.7, 42.6], [28.0, 41.9], [29.1, 41.22], [31.4, 41.3], [33.3, 42.0], [35.1, 42.05], [36.0, 41.7], [36.4, 41.25], [38, 41.05], [38, 43.5]] }],
        seas: [{ name: 'the Aegean Sea', ring: [[22.4, 41.2], [27.2, 41.0], [28.5, 37.1], [28.1, 36.2], [26.3, 35.3], [23.5, 35.6], [23.0, 36.5], [22.95, 37.95], [22.4, 38.8]] },
            { name: 'the Adriatic Sea', ring: [[12, 45], [16.5, 44.5], [20, 42], [19.5, 40.4], [18.6, 40.1], [16, 41.4]] }, { name: 'the Tyrrhenian Sea', ring: [[10, 44], [12.5, 42], [15.9, 39.9], [16.3, 38.7], [15.65, 38.25], [12.4, 38.0], [10, 38]] }],
        shapes: [
            { name: 'The eastern coast', pts: levant, words: 'from Gaza north through Judea and Syria, to the corner near Antioch' },
            { name: 'The coast of Asia Minor', pts: [...south, ...west], words: 'west from Tarsus along the south, then north past Ephesus to Troas' },
            { name: 'The coast of Macedonia and Greece', pts: [...macedonia, ...greece], words: 'from the Hellespont past Philippi and Thessalonica, down around southern Greece, and up the west side' },
            { name: 'The coast of Italy', pts: italy, words: 'down the east side to the heel, around the toe, and up the west side past Rome' },
            { name: 'Cyprus', pts: cyprus, closed: 1, words: 'an island about 140 miles long. This starts at the west end and goes along the south first' },
            { name: 'Crete', pts: crete, closed: 1, words: 'a long, narrow island, clockwise from the west' },
            { name: 'Sicily', pts: sicily, closed: 1, words: 'a three-cornered island at the toe of Italy, clockwise from the west' },
        ] });
})();
