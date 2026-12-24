"""Context pages beyond the stories: the law, living blind in each setting
Scripture shows, and Brian's verse.

Each page has the same bones as a story. `passages` are quoted in full.
`around` and `says` come from the text and its near context alone.
`notice` is what the passage may tell us about life at the time; it is a
reading, worded as one. `place_and_time` is filled from the reference
shelf (data/reference/law_and_life.json) with a source on every item.
`brian` holds Brian's own words when he gives them, and `voices` holds
other people's answers to the same question; both start empty and the
page shows an open slot until they are filled.
"""
from __future__ import annotations

SECTIONS = {
    "law": ("The law", "What God commanded about the blind. Brian's way of reading these laws is to ask what they were "
                       "written to prevent. A law is not proof that a thing was common, but it is a sign that someone thought "
                       "it worth forbidding. Read that way, these verses say something about how blind people were treated, "
                       "and the old books on each page say where that reading holds and where it does not."),
    "life": ("Living blind, then", "What daily life would have been like for a blind person in each kind of place "
                                   "Scripture shows. Written from what the text says and what the reference shelf "
                                   "adds, with room for the people who know: Brian and others who live without sight."),
    "spiritual": ("Spiritual blindness", "The Bible calls people blind whose eyes work perfectly well, and it does "
                                         "it often: about three dozen verses. In not one of them is the person "
                                         "being called blind a blind person. This series asks who is. Each page "
                                         "here matches an episode of Not By Sight. The first is the Christmas "
                                         "study, A great light, the second is Blind guides, and the third is Are we blind too. The next three are "
                                         "up as first drafts, marked under construction, while Brian reads them. "
                                         "Their episodes come later. "
                                         "The verses themselves are read, group by group, under Blindness as a "
                                         "picture."),
}

LAW_PAGES = [
    {
        "slug": "stumbling-block", "section": "law", "title": "Do not put a stumbling block before the blind",
        "passages": [("Leviticus", 19, 9, 18), ("Deuteronomy", 27, 11, 19)],
        "around": "Leviticus 19 is a chapter of commands about ordinary life, given to the whole assembly of Israel at "
                  "Sinai. The verses around this one concern leaving gleanings for the poor, paying wages on time, "
                  "honest courts and loving your neighbor. Deuteronomy 27 belongs to a ceremony Moses commanded for "
                  "the day Israel crossed the Jordan: the tribes were to stand on two mountains while the Levites "
                  "called out twelve curses and all the people answered Amen. The census in Numbers 26, taken on the "
                  "plains of Moab a few weeks earlier, counts 601,730 men of fighting age, besides the Levites, women "
                  "and children; how that figure should be read is debated among scholars.",
        "says": "The first law pairs the deaf and the blind: you must not curse one or trip the other, and the reason "
                "given is \"you shall fear your God.\" The second is a curse, spoken aloud by a whole nation, on "
                "anyone who lets a blind man wander off the road.",
        "notice": "Both wrongs are ones the victim cannot catch. A deaf man does not hear the curse; a blind man does "
                  "not see who moved the stone or who watched him walk the wrong way. That is why the first law "
                  "appeals to the fear of God rather than to any court: no witness would come forward, so only God "
                  "sees. The second law is among curses on secret murder, moving a boundary stone and cheating the "
                  "fatherless, which suggests that misleading a blind traveller was counted among the serious, "
                  "hidden cruelties. None of this proves such things were common. It does show that someone thought them "
                  "worth forbidding, and worth a curse said aloud by a whole nation.",
        "brian": [
            "Reading that first section caused me to question a few things, and the answers are now on this page, in the "
            "sections on the word and on the place and the time. It doesn't look like Hammurabi's code has anything "
            "about the treatment of the blind. So is the Bible the first recorded anything that addresses the blind? "
            "And when was Hammurabi's code written compared with what Moses was doing in Leviticus and Deuteronomy?",
            "Then the stumbling block itself. For me, a stumbling block is an annoyance more than anything: something "
            "I would stumble over, but not necessarily fall down. I stumble over curbs and parking stops all the time "
            "and somehow always seem to catch myself. I am fortunate to have enough of a sense of balance and spatial "
            "awareness for this to work. Many blind people I know will easily trip over curbs and parking stops, "
            "usually resulting in serious pain of some sort. So is this notion of a stumbling block more like me "
            "tripping slightly, or more like a blind person falling down and seriously hurting something?",
        ],
        "listen": {"youtube": "STQZntb-8II", "mp3": "not_by_sight_07_the_stumbling_block.mp3", "minutes": 22,
                   "title": "Not By Sight, Episode 7: The Stumbling Block"},
        # Rendered at the foot of the page, after The passage: his thought once the study was done (17 October 2026).
        "brian_after": [
            "When I started studying this episode, my first thought was that this law did not mean much to me, because of "
            "what I took a stumbling block to be: something you trip over and catch yourself. But the further I read, the "
            "more I found comfort where I had not expected it. I feel the gravity of what God was telling His people so "
            "long ago. He is always watching, even when nobody else is, and He knows.",
        ],
    },
    {
        "slug": "servant-blinded", "section": "law", "title": "The servant blinded by his master",
        "passages": [("Exodus", 21, 20, 27)],
        "around": "These laws follow the Ten Commandments in Exodus and deal with injuries: a servant beaten to death, "
                  "a pregnant woman struck in a fight, and the rule of equal measure, \"eye for eye, tooth for tooth.\"",
        "says": "If a master strikes a servant, male or female, and destroys an eye, the servant goes free. The eye "
                "is the price of freedom. The next verse says the same of a tooth.",
        "notice": "Two things stand out. The law assumes masters did strike servants, and that eyes were lost that "
                  "way. And it does not apply \"eye for eye\" to the master; instead the injured servant is set free. "
                  "Whether that was more or less protection than a slave had under neighboring law codes is a "
                  "question the reference shelf can help with, and the place-and-time section below takes it up.",
        "listen": {"youtube": "GyuNAJZ8wgM", "mp3": "not_by_sight_08_the_servants_eye.mp3", "minutes": 20,
                   "title": "Not By Sight, Episode 8: The Servant's Eye"},
        "brian": [
            "Reading this law, the first thing that struck me was the pairing of an eye with a tooth. I have lost two "
            "teeth since I lost my two eyes, and the adjustment was not remotely the same. Put plainly: a servant with "
            "a loose tooth could be struck once and walk out free, and the law sets that beside a man who will never "
            "see again. It seemed unbalanced. Then I read it as the old commentators did. The tooth is not there "
            "because it equals an eye. It is there because it is the smallest lasting harm anyone would bother to name. "
            "If even that freed a servant, then nothing a master could do to a servant's body was free of cost. The eye "
            "was never in question.",
            "The second thing was the money. The tables from Babylon on this page put silver on an eye, less silver on "
            "a tooth, and for a servant's eye, a payment to the owner. How do you price reduced sight, or no sight at "
            "all? I would guess that some of these servants were left completely blind. Is that worth the price of "
            "freedom? The Law of Moses does not try to answer in silver. It names no sum. It gives the servant the one "
            "thing the master cannot keep back, which is himself.",
            "Here is the other side of it, and I mean this. I have lived without light since 2014. My freedom, and "
            "above all my freedom to worship God in the way I choose, is worth more to me than my sight ever was. I "
            "have adapted, adjusted, and found God's purpose for me. In so many ways my blindness has been a gift from "
            "God, the third greatest after my salvation and my wife. It has brought us more blessings than I can list, "
            "and it has shaped my character to fit His purposes better than it did.",
            "So I read this law two ways at once. Freedom is not a price for an eye, and the law does not pretend it "
            "is. But freedom is not a small thing to hand a blind man, either.",
            "I have never been a slave, and most blind people I know never will be. But most of us have felt the "
            "shackles of blindness all the same. In the early days it is a kind of prison. There are rooms you cannot "
            "cross without help, and a world that stops where your hands can reach. Other people decide where you go "
            "and when. I felt those bindings. So when this law hands a blinded servant his freedom, I do not need to "
            "have been a servant to understand what he was given. I understand freedom, because I know what it is to "
            "lose it, and to be given it back.",
            "That is how the gift I spoke of came to me. It did not come all at once, and it did not come by getting "
            "my sight back. It came by being set free inside the dark. The servant in this law walked out the door the "
            "day he lost his eye. It took me longer. But I walked out too.",
        ],
    },
    {
        "slug": "priest", "section": "law", "title": "The blind priest",
        "passages": [("Leviticus", 21, 16, 24)],
        "around": "Leviticus 21 sets rules for the priests, Aaron's descendants, who alone could offer sacrifice. The "
                  "chapter covers whom they may marry, whom they may mourn, and here, who among them may serve at "
                  "the altar.",
        "says": "A descendant of Aaron with a lasting physical defect, and blindness heads the list, may not approach "
                "to offer the food of his God or go near the veil. But the passage is careful to add that he may "
                "still eat the holy food, the most holy as well as the holy. He remains a priest and is fed as one; "
                "he does not perform the altar service.",
        "notice": "This is the one law that limits what a blind person may do, and it is worth reading exactly. It "
                  "concerns a few hundred men of one family and one duty, not blind people in general. It keeps the "
                  "blind priest inside the priesthood and at its table. And the reason given is about the holiness of "
                  "the sanctuary, not about the worth of the man. Many readers have still found it hard, and Brian's "
                  "thoughts on it belong here as much as anyone's.",
        "listen": {"youtube": "9FmVwmxZHSg", "mp3": "not_by_sight_09_the_blind_priest.mp3", "minutes": 20,
                   "title": "Not By Sight, Episode 9: The Blind Priest"},
        "brian": [
            "Reading this law, I had three questions, and the section on the place and the time now answers them. I "
            "wanted to know what a priest actually did, and it turns out that most of it was done with the hands: the "
            "fire, the lamp, the sacrifices, the blood. I wondered whether a blind priest would touch things he should "
            "not, since I touch things all day to know what they are, and I learned that the rules about touching holy "
            "things were for the Levites who carried them, not for the priests who handled them. And I asked whether "
            "fitting a blind priest in would have burdened the rest, and the numbers say no. Twenty-four courses, a "
            "week each, fifty men on duty at a time. One blind man among them would hardly have been noticed.",
            "I find it hard to weigh this law as if it were mine to keep. We live on the far side of the cross. Our "
            "worship is not built around one altar and one family of priests, and the sacrifice this law guarded has "
            "been made once and for all. The word section above says it better than I can: the word that kept the "
            "blind priest from the altar is the word for the lamb that was offered on it. So I read this law as what "
            "it was, a rule for a few hundred men and one duty, and I do not read it as a word about what blind people "
            "are worth. The text itself takes care of that. He stayed a priest, and he ate at the table.",
            "What I can speak to is now. I know quite a few blind pastors and spiritual leaders, and I am grateful "
            "beyond words that they are allowed to minister and to do God's work with the talents and abilities they "
            "have. Nobody keeps them from the pulpit for a defect. I am glad we do not have that requirement.",
            "But we do have something else, and in some ways it is more shackling, because nobody wrote it down. It "
            "is low expectations. A rule can be read and argued with. An expectation just sits there, in the way "
            "people hesitate before handing you a task, or thank you too much for doing an ordinary thing. The old "
            "rabbis, arguing about whether a one-eyed priest could give the blessing, worried that the people would "
            "stare. One of them allowed it if the town was used to him. That is still the whole question. Not what the "
            "blind man can do, but what the people around him expect.",
            "So the blind priest of Leviticus and the blind pastor I know are in the same place after all. Both are "
            "kept, or freed, less by a law than by what the people in front of them are used to.",
        ],
    },
    {
        "slug": "blind-animals", "section": "law", "title": "Blind animals and the altar",
        "passages": [("Leviticus", 22, 17, 25), ("Deuteronomy", 15, 19, 23), ("Malachi", 1, 6, 14)],
        "around": "Leviticus 22 gives the rules for what may be offered; Deuteronomy 15 applies them to the firstborn "
                  "of the flock, which belonged to God. Malachi, the last book of the Old Testament, speaks to priests "
                  "a thousand years later who were offering blind, lame and sick animals and calling the LORD's table "
                  "contemptible.",
        "says": "An animal that is blind, injured or diseased is not to be put on the altar. A blind firstborn is not "
                "sacrificed but eaten at home like ordinary meat. Malachi's test is blunt: try giving an animal like "
                "that to your governor and see whether he is pleased.",
        "notice": "These laws are about gifts to God, not about blind people, and they belong here only so the whole "
                  "list is honest. The principle is that God is given the best, not the leftover. Malachi shows what "
                  "happened when the rule was ignored: the blind animal became the sign of a gift given with contempt. "
                  "The rest of the Bible puts the measure where Malachi puts it, on what the gift cost the giver rather "
                  "than on what the gift was worth. Abel brought \"the best portions of the firstborn of his flock.\" "
                  "David, offered a threshing floor for nothing, answered, \"I will not offer to the LORD my God burnt "
                  "offerings that cost me nothing.\" And Jesus said of the widow's two coins that she had put in more "
                  "than all the others, because they gave from their surplus and she from her poverty.",
        "listen": {"youtube": "q5G-9tuPQ00", "mp3": "not_by_sight_10_the_blind_animal.mp3", "minutes": 23,
                   "title": "Not By Sight, Episode 10: The Blind Animal and the Altar"},
        "brian": [
            "This one was harder to read than I expected, and not because of what it asks of a lamb. It is because it "
            "puts blindness straight into the category of broken. In society's terms I am disabled. But when I hear of "
            "a disabled car, I can swap in the word broken without losing anything, and I most certainly do not feel "
            "broken. I do most tasks differently now, with a different set of skills and more steps. Yet I still carry "
            "nearly all the same obligations, responsibilities, enjoyments and pleasures that I had with full sight.",
            "If anything, I am better at the things God wants me to be better at. Fewer distractions means more "
            "focused attention on the people I love, and on the people I need to go and find to love.",
            "The law itself leaves me a door. The blind firstborn was not thrown away. Deuteronomy says to eat it at "
            "home, as you would a gazelle or a deer, and the page above says what that means: not fit for the altar is "
            "not the same as worthless. A thing with a defect still fed a family. I would not have chosen the word "
            "defect for myself. But I notice that even this law, the hardest one on these pages for me to read, does "
            "not call the blind animal broken. It calls it ordinary.",
        ],
    },
]

LIFE_PAGES = [
    {
        "slug": "camp", "section": "life", "title": "In a herding camp",
        "question": "What would have worried a blind person most, living in a family that moved with its flocks "
                    "between camps, as Isaac's did?",
        "passages": [("Genesis", 27, 1, 4), ("Genesis", 48, 8, 12)],
        "around": "Isaac and Jacob lived in tents and moved with their herds. Household and workplace were the same "
                  "camp, and the people around a blind man were his own family and servants.",
        "says": "Both blind patriarchs are shown at home, in their tents, surrounded by family. Isaac sends for Esau "
                "and is served a meal; Jacob is brought his grandsons and embraces them. Neither is described leaving "
                "the camp. Both are deceived or doubted by the people closest to them, and both still exercise the "
                "authority of the head of the family: the blessing is theirs to give.",
        "notice": "A camp has no fixed streets to learn, and it moves. Water, fire, animals and tent ropes are "
                  "everywhere. Everything a blind elder needed came through other hands. The text shows the two "
                  "sides of that: care, and the chance to take advantage. And their loss of usable vision did not "
                  "remove their responsibilities as heads of the family.",
        "brian": [
            "It troubles me greatly when things are not where I expect to find them, and it is worse when something "
            "has been moved, usually by accident. I can't imagine trying to learn where everything was in my "
            "three-bedroom tent if everything got moved all the time.",
            "When I walk outside my own home, I use familiar sounds to get my bearings, especially a little distance "
            "from the house, like taking the trash cans to the curb or checking the back gate. There is usually "
            "traffic on a four-lane road nearby. My neighbor used to have chickens, which I thought were an annoyance "
            "until they went away and I lost that auditory landmark. Sometimes there is Bruce, the friendly and loud "
            "retriever next door. If my sounds outside changed every day, I would not want to venture far from the "
            "house, especially without a cane to guide each step.",
            "Until the ground got packed down, it would be hard to use any sort of stick to help with walking. One of "
            "my least favorite tasks is walking through grass with my cane. I keep a cane by my back door with a large "
            "round ball on the end so it rolls through grass more easily, but it is heavy and hard to lug around. "
            "Walking through grass for hours while we moved pastures would be very difficult. You would likely need "
            "to be led by hand everywhere, and people would get tired of doing that for someone all the time.",
            "I am guessing it was hot much of the time, and at least for me, when my eyes were at their worst, heat "
            "was not a good idea. It could have been cataracts, glaucoma, macular degeneration or any of a number of "
            "eye diseases. They all hurt. They make your eyes water, itch and burn, and there were no artificial tears.",
            "I shudder to think about the trip hazards these men faced. Tent ropes everywhere, and nothing to tell you "
            "where you were. It would be like crossing a parking lot full of concrete stops with no cane: constant "
            "stumbling and falling, without being able to see where you are falling.",
            "Most of the men were shepherds all the time, and that job would have been next to impossible. It is hard "
            "enough for me to keep track of two dogs running around my feet, and they wear bells and are not sheep. "
            "A big part of handling animals is telling what one is about to do before it does it. Then there is the "
            "constant stepping in what sheep leave everywhere. That never quite comes out of your sandals.",
            "I do a lot of the cooking in our house, but only because my heat sources are controlled, always in the "
            "same place, and fairly self-contained. Open fires give me the willies. Without a cane to feel my way, I "
            "would stay far from a fire, and a cane back then would have been wood, and would burn too.",
        ],
        "how_now": [
            "Open for Brian: the daily tasks of a herding camp, one by one, and how you would approach each today.",
        ],
    },
    {
        "slug": "village", "section": "life", "title": "In a hill-country village",
        "question": "What would have worried a blind person most in a small settlement like Shiloh, where Eli and "
                    "Ahijah lived, or any village of farmers in the hills?",
        "passages": [("1 Samuel", 3, 1, 10), ("1 Samuel", 4, 12, 18), ("1 Kings", 14, 4, 6)],
        "around": "Shiloh was a sanctuary town in the hills of Ephraim where the ark was kept; Eli served there as "
                  "priest and judge, and Ahijah the prophet lived there a century later. Both went blind in old age "
                  "and stayed where they were known.",
        "says": "Eli sits by the road at the city gate waiting for news and learns everything by what he hears. Ahijah "
                "is at home when the queen comes to his door, and God tells him who she is. Both men remain in their "
                "roles: Eli still judges and teaches Samuel, Ahijah still delivers the word of God.",
        "notice": "In a village everyone knew the blind man and the blind man knew the paths. The text shows blind "
                  "elders still at their work, placed where people came to them. What it does not show is how a blind "
                  "person who was not a priest or a prophet, and had no standing, lived in such a place.",
        "brian": [
            "Both men still relied on their hearing, and both used it to recognize who was around them. Eli knew "
            "Samuel's voice, and I would guess he had heard the Lord's voice often enough to recognize what was "
            "happening to Samuel that night.",
            "Eli probably got led around a lot. Ahijah may have learned to map things mentally and gotten around "
            "better on his own, simply from longer experience. A worn path in a village would be easy to follow with "
            "a stick; it does not need to be straight as long as it has edges. And there would be familiar sounds and "
            "smells.",
        ],
        "how_now": [
            "Could Eli have kept any of a priest's duties? Sacrificing might not be that hard if it is a matter of "
            "positioning the knife a particular way; handling sharp objects is not difficult for me. Sprinkling a set "
            "number of drops of blood in a set place would have been a challenge. Keeping a lamp lit might have been "
            "hard.",
        ],
    },
    {
        "slug": "town-gate", "section": "life", "title": "In a walled town, at the gate",
        "question": "What would have worried a blind person most in a walled town, where life ran through the gate, "
                    "as at Jabesh-gilead or Jericho, or where Job sat in judgment?",
        "passages": [("Job", 29, 7, 17), ("1 Samuel", 11, 1, 3), ("Mark", 10, 46, 47)],
        "around": "The gate of a walled town was its public square: the place of trade, news, judgment and begging. "
                  "Job describes taking his seat there. Jabesh-gilead faced a siege at its gate. Bartimaeus sat by the "
                  "road outside Jericho.",
        "says": "Job sat in the gate and says he served as eyes to the blind there. Nahash's threat to Jabesh would "
                "have blinded every man in the town in one eye. Bartimaeus's place was beside the road where the "
                "crowds passed, and he lived on what they gave.",
        "notice": "A town gate concentrated people, which is where a beggar needed to be and where a judge like Job "
                  "could be found. Walls, steps and crowds are harder for a blind person than open ground, but a "
                  "fixed place by the gate was also a kind of standing: people knew where to find him. Whether that "
                  "was care or containment is the open question of these pages.",
        "brian": [
            "A fixed position would let a blind person grow familiar with his surroundings, so that sounds and smells "
            "became useful. I would worry about getting in the way of the traffic through the gate, especially the "
            "animals hauling heavy loads.",
            "A blind beggar at the gate would hear an awful lot. It was the hub of everything. And in a small town "
            "like this it seems quite possible that a blind person could move about on his own, unaided.",
        ],
    },
    {
        "slug": "jerusalem", "section": "life", "title": "In first-century Jerusalem",
        "question": "What would have worried a blind person most in a crowded city built on hills, with stepped "
                    "streets, pilgrim crowds and the Temple at the top?",
        "passages": [("John", 9, 1, 8), ("John", 5, 2, 7), ("Matthew", 21, 14, 14), ("Acts", 3, 1, 3)],
        "around": "Jesus's Jerusalem was a city of steep streets, large pools, pilgrim crowds at the feasts and a "
                  "Temple whose outer court held a market. Blind people appear at its Temple gate, on the covered "
                  "walkways of a pool, and sitting where neighbours passed every day.",
        "says": "The man born blind sat and begged where his neighbours knew him. The sick lay in the porches of "
                "Bethesda, where one man had no one to help him. The blind and the lame came to Jesus inside the "
                "Temple. A lame man was carried daily to the Temple gate to beg from those going in. Begging had its "
                "places, and the places were at the thresholds of the holy.",
        "notice": "The city gave a blind person two things a village did not: crowds large enough to beg from, and "
                  "a scale of streets, steps and pools that made moving alone much harder. The man born blind walked "
                  "the length of the city to Siloam on a stranger's word. That walk, and the daily walk to a begging "
                  "place and back, are the practical questions these pages want answered by people who have made "
                  "such walks.",
        "brian": [
            "With conveniences come more hardships. It would be a fine thing to live in a city with real streets and "
            "walls, but the steps would be a great problem, and close to impossible to manage alone without a cane or "
            "stick to guide you.",
            "I would think the blind in Jerusalem got to know the city well by the different sounds of its streets. "
            "And it was probably competitive, unfortunately, for the good spots and the peak times when the pilgrims "
            "came.",
        ],
    },
]

LIFE_PAGES += [
    {
        "slug": "canes-and-guides", "section": "life", "title": "Canes, staffs and guides",
        "question": "How would you get around if there were no cane, only a stick or someone's hand?",
        "passages": [("Judges", 16, 25, 26), ("Mark", 8, 22, 23), ("Acts", 13, 11, 11), ("Zechariah", 8, 4, 5)],
        "around": "Brian asked whether blind people in Bible times used canes or walking sticks, or were simply led. "
                  "The passages gathered here are every place the text shows a blind person moving, plus one that "
                  "shows the staff as the ordinary companion of old age.",
        "says": "Samson is held by the hand by a boy. Jesus takes the blind man of Bethsaida by the hand and leads him "
                "out of the village. Elymas, struck blind, gropes about looking for someone to lead him. Zechariah "
                "pictures old men and women in the streets of Jerusalem, each with a staff in hand because of age.",
        "notice": "Scripture shows guides, not canes. That does not prove no blind person ever felt the way with a "
                  "stick; it means the writers mentioned the hand and not the stick. The place-and-time section below "
                  "gathers what else can be known, from the Temple's rule against staffs to the first blind writers "
                  "who described their own.",
    },
    {
        "slug": "through-history", "section": "life", "title": "The blind through history",
        "question": "Reading how blind people lived in later centuries, what rings true to your own life, and what "
                    "has changed?",
        "passages": [("Job", 29, 15, 16), ("Isaiah", 42, 16, 16)],
        "around": "Brian asked for the history of blind people in general, not only in the Bible. The shelf now holds "
                  "two 19th-century books, one of them by a blind author, and the sources they drew on. This page "
                  "gathers what they say and marks plainly how little reaches back to the ancient world.",
        "says": "Job claims to have been eyes to the blind. Isaiah promises that God will lead the blind by a way they "
                "did not know. Between those two sentences lies the whole question of who guided whom.",
        "notice": "Most of what the old books record is European and recent: a hospice in 1260, a school in 1785, a "
                  "stick technique written down in 1872. For the ancient Near East outside the Bible, the shelf has "
                  "almost nothing, and the pages say so.",
    },
]

FAITH_PAGE = {
    "slug": "walk-by-faith", "section": "faith", "title": "We walk by faith, not by sight",
    "passages": [("2 Corinthians", 4, 16, 18), ("2 Corinthians", 5, 1, 10)],
    "around": "Paul is writing to the church at Corinth about hardship. In chapter 4 he has described being "
              "afflicted, perplexed, persecuted and struck down, and he turns from the outer self that is wasting "
              "away to the inner self renewed day by day.",
    "says": "The body is a tent that will be taken down; a building from God waits. While we live in the tent we "
            "groan, and we are away from the Lord. \"For we walk by faith, not by sight\" is Paul's reason for being "
            "confident anyway: what can be seen is temporary, and what cannot be seen is eternal.",
    "notice": "Paul is not writing about blindness. He is writing about living toward something you cannot yet see, "
              "with a body that is failing. A blind reader hears the verse with a second meaning laid over the "
              "first, and both are true to the text: faith is how anyone walks who cannot see where the road goes.",
    "brian": [
        "I have slowly come to having this as my verse, because it took a while to learn to walk by faith. This is "
        "true for those transitioning to non-visual means in life as well. It takes some time to learn to trust new "
        "methods and tools, like a white cane or a screen reader.",
        "One of my first true walk-by-faith moments came during rehabilitation training at the Hines VA hospital "
        "outside Chicago. At the end of training I did a drop-off test: I was let out of a car in a suburban business "
        "district with the task of finding a grocery store about five blocks away on my own. Unless I got into "
        "serious physical danger, I was not to be helped. I had to trust my new skills to make that trip without any "
        "sight. It was terrifying, exhilarating and liberating all at once.",
    ],
}

# The series on spiritual blindness (from December 2026): one page for each episode. The first is the Christmas
# study. Its prose follows the episode script Brian read and approved; his paragraphs are his words from it.
SPIRITUAL_PAGES = [
    {
        "slug": "a-great-light", "section": "spiritual", "title": "A great light",
        "question": "The Bible tells the birth of Jesus as light coming into darkness. Who saw the light when it "
                    "came, and who did not?",
        "passages": [("Isaiah", 9, 1, 2), ("Isaiah", 9, 6, 6), ("Luke", 1, 78, 79), ("Luke", 2, 8, 20),
                     ("Luke", 2, 25, 32), ("Matthew", 2, 1, 11), ("John", 1, 1, 11), ("John", 8, 12, 12)],
        "listen": {"youtube": "UPZxjhsfQcU", "mp3": "not_by_sight_17_a_great_light.mp3", "minutes": 37,
                   "title": "Not By Sight, Episode 17: A great light",
                   "inside": "the passages read word for word, the Hebrew and Greek words for darkness and light, "
                             "two imagined scenes, the old books, and Brian's own thoughts, with music. It closes "
                             "with Silent Night, sung by the Singing Sergeants of the United States Air Force Band"},
        "around": "Isaiah spoke these words in the years when Assyria took the north of Israel. The country around "
                  "the Sea of Galilee belonged to two tribes, Zebulun and Naphtali, and it lay open to the armies "
                  "that came down from the north. The book of Kings gives its fall one verse: Tiglath-pileser king "
                  "of Assyria captured Galilee, including all the land of Naphtali, and took the people as captives "
                  "to Assyria (2 Kings 15:29). That was years before the rest of the northern kingdom fell. Isaiah "
                  "lived through those years, and it is that country he picks out by name. More than seven hundred "
                  "years later, Luke and Matthew tell of a birth at Bethlehem, about five miles south of Jerusalem, "
                  "and John opens his Gospel with the same event told as light coming into the world.",
        "says": "Isaiah names the land that went into the dark early and says it will be honored: the people "
                "walking in darkness have seen a great light. Four verses later he says how the light will come: "
                "unto us a child is born. Zechariah sings Isaiah's verse over his own newborn son: the Dawn will "
                "visit us from on high, to shine on those who live in darkness and in the shadow of death. Luke "
                "tells us three things about the shepherds and no more. They were living out in the fields, it was "
                "night, and they were keeping watch. The glory of the Lord shone around them and they were "
                "terrified, and what the angel gave them was a sentence: good news, a Savior, born today, and a "
                "sign they could go and check for themselves. They went, and came back praising God for all they "
                "had heard and seen. Heard comes first. In the Temple, Simeon took the child in his arms and called "
                "Him a light for revelation to the Gentiles, which is Isaiah again: I will also make You a light "
                "for the nations (Isaiah 49:6). Then Magi from the east arrived in Jerusalem. They had seen His "
                "star, taken it to mean that a king had been born to the Jews, and set out, and at the capital they "
                "asked the way. Herod's chief priests and scribes answered at once, from the prophet Micah: in "
                "Bethlehem in Judea. The Magi went on and worshiped Him. Matthew does not name one of the scribes "
                "who went. John says the same of the whole world: the true Light was coming into the world, and "
                "the world did not recognize Him. Thirty years on, Jesus made His home at Capernaum, in the region "
                "of Zebulun and Naphtali, and Matthew quotes Isaiah's verse as fulfilled (Matthew 4:13-16). In the "
                "Temple He said who He was, \"I am the light of the world\" (John 8:12), and He said it a second "
                "time standing over a man blind from birth (John 9:5).",
        "notice": "The words carry more than the English shows. The Hebrew word for darkness in Isaiah 9:2 is "
                  "choshek, said kho-SHEK. Strong's dictionary gives its plain meaning first, the dark, and then "
                  "what the word is used as a picture of: misery, destruction, death, ignorance, sorrow, "
                  "wickedness. Six things, and every one of them can happen at noon. Having eyes that do not work "
                  "is not on the list. The word for light is or, said ORE: illumination, used in every sense, "
                  "happiness among them. The shadow of death is three words in English and one in Hebrew, "
                  "tsalmaveth, said tsal-MAW-veth: shade of death, which the dictionary explains as the grave. "
                  "Isaiah's people could see the road they were walking on. What they could not see was whether "
                  "God had forgotten them. In John 1:5 the Berean has \"overcome\" where the King James has "
                  "\"comprehended\". The Greek word is katalambano, said kat-al-am-BAN-o, and Strong's defines it "
                  "as to take eagerly, to seize, to possess. A thing can be seized with the hands or with the "
                  "mind, and we still say that we grasp an idea. Read that way, John's sentence means both at "
                  "once: the darkness could not put the light out, and it could not take it in. Herod tried the "
                  "first, with soldiers, and failed. The scribes are the second. They held the answer in their "
                  "hands and did not grasp it. And John does not write that the light shone. He writes that it "
                  "shines.",
        "assumes": "Nothing, and that is worth saying. In these passages the darkness is not knowing: whether God "
                   "is near, whether He has forgotten His people, who the child is. It is a picture of light and "
                   "dark, not of eyes that do not work. Night was the shepherds' ordinary work, and Luke does not "
                   "say the dark troubled them. It was when the light came that they were afraid. The one place a "
                   "blind person stands beside these words is John 9. There Jesus says \"I am the light of the "
                   "world\" with a man beside Him who had never seen light at all, and He has just denied that the "
                   "man's blindness came from anyone's sin. Isaiah had put the two together long before: a light "
                   "to the nations, to open the eyes of the blind (Isaiah 42:6-7).",
        "who": "No one in the Christmas story is called blind, and no one in it is blind. Count who saw the light "
               "when it came. Shepherds on a night watch. A man in the Temple, waiting on one promise before he "
               "died. Foreigners who saw one star, set out, and asked the way. Count who did not. A king, and the "
               "best Bible scholars in the country, with the right page open in front of them. Nothing was wrong "
               "with anyone's eyes in Herod's hall. Those men could read the smallest letters on the scroll. They "
               "had more light than the Magi, and it did them no good, because knowing where the light is and "
               "walking toward it are two different things. That is what the Bible means, all through the verses "
               "this series reads, when it calls people who can see blind: they did not recognize Him, and they "
               "did not receive Him (John 1:10-11).",
        "brian": [
            "My pastor asked me to say a few words on Christmas Eve this year, and he gave me the subject. Light. "
            "Think about that for a second. He has a whole church full of people who can see, and he asked one "
            "blind man who can't. I have been totally blind since 2014. I could not tell you whether the lights "
            "are on in the room I am sitting in right now. So either Pastor John has a sense of humor, or he knows "
            "something. I think it's both.",
            "I want to tell you the one thing I wish I could see every Christmas. On Christmas Eve our church "
            "lights candles, and we sing Silent Night while it happens. Most churches do. I watched it many times "
            "in the years when I could see, in other churches, and it is such a moving thing to watch. I have never "
            "seen it in the church I belong to now. I take part in it there, and somebody describes it to me. I "
            "will be honest with you. When I sat down to work on this episode I teared up just thinking about it, "
            "and I had not thought about it in a long time.",
            "So when I tell you in a minute that I do not live in darkness, do not hear me saying that I do not "
            "miss the light. I do. Both of those things are true.",
            "Here is the thing. I am no expert on light. But I know darkness. And I can tell you that darkness is "
            "not the color black. Darkness is not knowing. Not knowing what is in front of you. Not knowing who "
            "just walked into the room. Not knowing who is with you.",
            "That is the darkness Isaiah was talking about. The people walking in darkness had eyes that worked "
            "fine. They could see the road. What they could not see was God. They did not know whether He was "
            "near, or whether He had forgotten them. Then one "
            "night in Bethlehem a baby was born. God did not send a message. He did not send a map. He came "
            "Himself. He walked into the room, and in time He said who He was.",
            "I am the light of the world. Whoever follows Me will never walk in the darkness. Now, I follow Him, "
            "and my eyes still do not work. He never said they would. Listen to what He promised. Not that I would "
            "always see the road. That I would never walk it in the dark. Because I know who is with me.",
            "And John says the darkness has not overcome it. He does not say the darkness went away. There is "
            "still plenty of dark in this world, and some of you listening are carrying some of it this Christmas. "
            "Grief. Worry. An empty chair at the table. I can't see your face, but I know it is true. And John says "
            "the dark does not win.",
            "So here I am, a man who has not seen light in twelve years, telling you that I do not live in "
            "darkness. The light that came at Christmas is not the kind you need eyes for. This Christmas Eve our "
            "church will light those candles again. I will be standing in the middle of all that light and I will "
            "not see one flame. And I will not be in the dark.",
        ],
        "place_and_time": [
            {"text": "Charles Spurgeon preached on Isaiah 9:1-2 in London on 14 September 1890. He called Galilee that "
                     "\"first land to be invaded by the enemy\", and he saw why Jesus went to live there: "
                     "\"our Lord made his home in the darkest parts. He looked about and saw no country so "
                     "ignorant, no country so sorrowful, as Galilee of the Gentiles, and therefore he went there\". "
                     "Ignorance and sorrow are both on the Hebrew dictionary's list under darkness. Spurgeon read "
                     "the verse in the King James Bible, which words Isaiah 9:1 differently: lightly afflicted at "
                     "first, and more grievously afterward. The Berean, like most Bibles since, has humbled in the "
                     "past and honored in the future.",
             "source": "C. H. Spurgeon, sermon 2163, \"Immanuel, the Light of Life\" (1890), Metropolitan "
                       "Tabernacle Pulpit, volume 36."},
            {"text": "Was the flock on open ground or inside a walled fold? Luke does not say, and the old books "
                     "describe both. Easton's dictionary has the shepherd of those lands bringing the flock \"home "
                     "to the fold\" at night. Edersheim, from a passage in the Mishnah, concluded that the flocks "
                     "near Bethlehem \"lay out all the year round\" and were \"destined for Temple-sacrifices\", so "
                     "that the men in those fields were raising lambs for the altar. That is his inference, and the "
                     "page gives it as one.",
             "source": "Easton's Bible Dictionary (1897), entry \"Shepherd\"; Edersheim, The Life and Times of "
                       "Jesus the Messiah (1883), Book II, chapter VI."},
            {"text": "Matthew Henry noticed who did not get the news that night. The angel \"was not sent to the "
                     "chief priests or the elders (they were not prepared to receive these tidings), but to a "
                     "company of poor shepherds\". And when the chief priests and scribes had told Herod the place "
                     "and stayed where they were, he could not get over it: \"it is very strange that they went "
                     "alone; that not one person of the court, church, or city, should accompany them, if not in "
                     "conscience, yet in civility to them, or touched with a curiosity to see this young prince.\"",
             "source": "Matthew Henry, Commentary on the Whole Bible (1706-1721), on Luke 2 and Matthew 2."},
            {"text": "The scribes' answer was the common one. Edersheim says Micah's prediction \"was at the time "
                     "universally understood as pointing to Bethlehem, as the birthplace of the Messiah\". "
                     "Bethlehem, in Easton's words, \"is about 5 miles south of Jerusalem\": less than two hours "
                     "on foot.",
             "source": "Edersheim, The Life and Times of Jesus the Messiah (1883), Book II, chapter VIII; Easton's "
                       "Bible Dictionary (1897), entry \"Bethlehem\"."},
            {"text": "Simeon's words about the Gentiles were not what most people in the Temple courts were "
                     "waiting for. Luke does not call him a priest or a teacher, only righteous and devout. "
                     "Edersheim says there was nothing of the Jewish thinking of his day in what Simeon first "
                     "said, \"only what was of the Old Testament\". The light for the nations had been in "
                     "Isaiah's scroll for seven hundred years.",
             "source": "Edersheim, The Life and Times of Jesus the Messiah (1883), Book II, chapter VII."},
            {"text": "Jesus said \"I am the light of the world\" just after the Feast of Tabernacles. Edersheim "
                     "describes what Jerusalem had been looking at all that week: at night \"all these vast "
                     "Temple-buildings stood out, illuminated by the great Candelabras that burned in the Court of "
                     "the Women, and by the glare of torches\". With those lamps fresh in mind, he says, \"the "
                     "Pharisees could not have mistaken the Messianic meaning in the words of Jesus\".",
             "source": "Edersheim, The Life and Times of Jesus the Messiah (1883), Book IV, chapter VI."},
            {"text": "Augustine was born in North Africa about three hundred and fifty years after Christ. His "
                     "mother was a Christian. He was not, and for years she prayed for him and wept over him. He "
                     "was past thirty when he believed. Looking back, he wrote in a prayer: \"Thou flashedst, "
                     "shonest, and scatteredst my blindness.\" He became bishop of Hippo and took his people "
                     "through the whole Gospel of John, sermon by sermon. On John 8:12 he said: \"How He has "
                     "withdrawn thee from the eyes of the flesh, and recalled thee to the eyes of the heart!\" And "
                     "then this man who could see said of himself and of everyone listening: \"We, too, have been "
                     "born blind of Adam, and have need of Him to enlighten us.\"",
             "source": "Augustine, Homilies on the Gospel of John (translated 1873), Tractate XXXIV; Augustine, "
                       "The Confessions (Pusey's translation, 1838), Book X."},
        ],
    },
]

import spiritual_series as _series      # the five pages for episodes 18 to 22, first drafts from 22 December 2026

SPIRITUAL_PAGES += _series.PAGES

PAGES = LAW_PAGES + LIFE_PAGES + [FAITH_PAGE] + SPIRITUAL_PAGES


def by_section(section: str) -> list[dict]:
    return [p for p in PAGES if p["section"] == section]


# ---- the place and the time, from the reference shelf (edited in
# src/write_law_and_life.py, evidence in law_and_life_candidates.json)
import json as _json
from pathlib import Path as _Path

for _name in ("law_and_life.json", "followups.json", "law_questions.json"):
    _f = _Path(__file__).resolve().parents[1] / "data" / "reference" / _name
    if _f.exists():
        _extra = _json.loads(_f.read_text(encoding="utf-8"))
        for _page in PAGES:
            for _item in _extra.get(_page["slug"], []):
                _page.setdefault("place_and_time", []).append({"text": _item["text"], "source": _item["source"]})
