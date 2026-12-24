"""The Episodes page: every episode in one place, each with its audio, its MP3 and its YouTube link.

The player details (YouTube id, MP3 file, length) are not repeated here. They are read from the story each
episode belongs to, in src/stories.py, so the two can never disagree.
"""

TITLE = "Episodes"
SLUG = "episodes.html"

# number, title, passage as spoken, the story pages it covers (the first one supplies the player and the picture),
# and a short description. Add a new episode at the end.
EPISODES = [
    (1, "The Man Born Blind", "John 9", ["man-born-blind"],
     "Jesus makes mud, puts it on a blind beggar's eyes, and sends him to wash in the Pool of Siloam. The man comes "
     "back seeing, and then has to answer for it to his neighbours, his parents and the Pharisees."),
    (2, "Bartimaeus at Jericho", "Mark 10, Luke 18 to 19", ["bartimaeus"],
     "A blind beggar at the roadside hears that Jesus of Nazareth is passing and will not be quieted. Jesus stops, "
     "the whole crowd stops with Him, and He asks, \"What do you want Me to do for you?\""),
    (3, "The Blind Man at Bethsaida", "Mark 8", ["bethsaida"],
     "Jesus takes a blind man by the hand and leads him out of the village. This is the one healing in the Gospels "
     "that comes in two stages: first he sees people who look like trees, walking, and then he sees everything clearly."),
    (4, "The Ones Who Followed", "Matthew 9 and 12", ["two-blind-men", "blind-and-mute-man"],
     "Two blind men follow Jesus down the street, calling out, and keep following right into the house. Then a man "
     "who is both blind and mute is brought to Him by others, and the argument that follows forgets the man it was about."),
    (5, "The Blind in the Crowd", "Matthew 15 and 21", ["crowds-by-the-sea", "the-temple"],
     "Twice the blind are healed as part of a crowd, with no names given. Once on a mountain above the Sea of Galilee, "
     "where people carried each other up the hill and stayed three days. Once in the Temple at Jerusalem, in Jesus's "
     "last week."),
    (6, "The Answer to John", "Matthew 11 and Luke 7", ["answer-to-john"],
     "John the Baptist, in prison at Machaerus, sends two friends to ask Jesus one question: are You the One who was "
     "to come? The answer he gets back begins with blind people. This is the episode where Jesus Himself says what "
     "the healings were for."),
    (7, "The Stumbling Block", "Leviticus 19 and Deuteronomy 27", ["law/stumbling-block"],
     "The first of four on the Law. One sentence given at Sinai: you must not curse the deaf or place a stumbling "
     "block before the blind. Brian read it and stopped at one word. Is the law about a trip, or a fall? The Hebrew "
     "word, and every other place the Bible uses it, gives the answer."),
    (8, "The Servant's Eye", "Exodus 21", ["law/servant-blinded"],
     "The second of four on the Law, and the only price the Bible ever puts on an eye. If a master blinds his "
     "servant, the servant goes free; if he knocks out a tooth, the servant goes free. Why should an eye and a tooth "
     "cost the same? Two Hebrew words, one for eye and one for free, and the laws of Babylon give the answer."),
    (9, "The Blind Priest", "Leviticus 21", ["law/priest"],
     "The third of four on the Law, and the only law in the Bible that limits what a blind person may do: a blind "
     "priest could not approach the altar. Brian asks three practical questions, the old books answer them, and the "
     "episode asks what the law says about what a blind person is worth. He stayed a priest, and he ate at the table."),
    (10, "The Blind Animal and the Altar", "Leviticus 22, Deuteronomy 15 and Malachi 1", ["law/blind-animals"],
     "The last of four on the Law, and not about blind people at all: no blind animal may be offered to the LORD. "
     "Brian found it the hardest to read, because it seems to call blindness broken. Two Hebrew words, a market in "
     "the Temple and a prophet's test answer him, and the episode looks back over everything the Law said about the blind."),
    (11, "The Last Thing He Saw", "2 Kings 25, Jeremiah 34 and 38, Ezekiel 12", ["zedekiah"],
     "The first of six on sight lost and not given back. Zedekiah, the last king in Jerusalem, made to watch his sons "
     "die and then blinded. The episode opens with sound, what God made it to do and the sounds a blind man cannot "
     "unhear, then follows the frightened king who kept sending for Jeremiah in secret, the night escape, Riblah told "
     "only as the text tells it, the road to Babylon, and the one promise he did not have to earn."),
    (12, "The Voice and the Hands", "Genesis 27 and Hebrews 11", ["isaac"],
     "The second of six on sight lost and not given back. Isaac, old and blind, waits in his tent at Beersheba for "
     "the son he means to bless, and the wrong son walks in. The episode opens with a familiar voice in the wrong "
     "place, follows the chapter sense by sense, hears a blind author of 1872 and Matthew Henry on the one sense "
     "nobody could counterfeit, traces the Hebrew word for eyes that grow dim, and ends with the second blessing, "
     "given on purpose, that Hebrews calls faith."),
    (13, "I know, my son", "Genesis 48 and Hebrews 11", ["jacob"],
     "The third of six on sight lost and not given back. Jacob, who once stood in goatskin before his blind father, "
     "is old in Egypt and can hardly see. The episode opens with wagons coming up a road near Hebron, then reads "
     "Genesis 48 word for word: two grown grandsons adopted, the question who are these, and hands crossed on "
     "purpose while a son reaches in to move them. Matthew Henry on the eye of faith, the Hebrew word for eyes grown "
     "heavy, the twelve sons at the bed, and Brian on what it costs to say I know."),
    (14, "The voice in the night", "1 Samuel 3 and 4", ["eli"],
     "The fourth of six on sight lost and not given back. Eli, the old priest at Shiloh, cannot see, and a boy has "
     "run to his bedside three times sure that Eli called him. The episode opens there, then tells Hannah and the "
     "little robe, the two sons Eli could not govern, and the man of God who named his own eyes and heart. First "
     "Samuel 3 word for word: the blind man in the dark room who understands and tells the boy how to answer. Then "
     "the gate, years later: an old man on a chair beside the road, a runner going past him, a town crying out, and "
     "the one person who has to ask why. Matthew Henry on the careful magistrate, two Hebrew words for Eli's eyes, "
     "and Brian on the patience you have whether you want it or not."),
    (15, "The sound of her feet", "1 Kings 14", ["ahijah"],
     "The fifth of six on sight lost and not given back. Ahijah, the old prophet at Shiloh, cannot see, and the "
     "queen of Israel has just stopped at his door in disguise. The first word out of the house is her name. The "
     "episode opens there, then tells the new cloak torn into twelve pieces, the promise with a second half, the two "
     "golden calves, and the king who never sent to the prophet until his boy fell ill. First Kings 14 word for "
     "word: the LORD telling the blind man who is coming before her feet reach the step. An imagined walk from "
     "Tirzah, the first time anyone in the Bible says beyond the Euphrates, Matthew Henry on the eyes of the mind "
     "least diverted, the Hebrew word for eyes that stood, and Brian on the one blind man in the series who did not "
     "have to work anything out, because he had been told."),
    (16, "Between the pillars", "Judges 16", ["samson"],
     "The last of six on sight lost and not given back. A hall in Gaza on a feast day, and a blind man led in by a "
     "boy asks to be put where he can feel the pillars. Brian on the most ordinary sentence in the chapter: put my "
     "hand on it. The whole of Samson's story told fuller than before: the angel at Zorah, the woman at Timnah who was "
     "pleasing to his eyes, the foxes, the gate, the Valley of Sorek. Judges 16 word for word, an imagined prison and "
     "the mill, and Brian on the three years he walked his own circle before he knew what he was for. Matthew Henry on "
     "a man who was blind before his eyes were taken, the quarryman's word naqar, the bronze that ties the first man of "
     "the series to the last, Hebrews 11, and at the end of the six the first verse this program ever read: not whose "
     "fault, but whose glory."),
    (17, "A great light", "Isaiah 9, Luke 2, Matthew 2 and John 1", ["spiritual/a-great-light"],
     "A Christmas episode, and the first of a series on the people the Bible calls blind, who could all see. Brian's "
     "pastor asked the one blind man in the church to speak on Christmas Eve about light. The episode starts seven "
     "hundred years before Bethlehem, with Galilee marched away into Assyria and Isaiah naming that land for a great "
     "light. Then the Hebrew words for darkness and light, Luke 2 word for word, the shepherds keeping watch at night, "
     "Simeon in the Temple, the Magi who saw one star and asked the way, and an imagined hall in Jerusalem where every "
     "scribe gives the right answer and nobody walks the five miles to Bethlehem. John 1:5 and the Greek word behind "
     "overcome, Charles Spurgeon on Galilee, Jesus in the Temple saying I am the light of the world, and the count of "
     "who was in the dark. Brian on the one thing he wishes he could see every Christmas. It closes with Silent "
     "Night, sung."),
    (18, "Blind guides", "Luke 6, Matthew 15 and Matthew 23", ["spiritual/blind-guides"],
     "The second of six on the people the Bible calls blind, who could all see. Jesus asks His own disciples "
     "whether a blind man can lead a blind man, and gives them the speck and the beam. In Galilee, Pharisees and "
     "scribes come from Jerusalem to complain about unwashed hands, and He tells the disciples: disregard them, "
     "they are blind guides. Then the Temple courts in the last week, where He says the word blind five times. The "
     "episode takes that hard passage one picture at a time: promises that did not count, a tenth of the mint and "
     "dill and cumin, the gnat and the camel, the cup, and the whitewashed tombs. Where each scene falls in the "
     "story of Jesus, a map in words, the old books on the hand washing and Corban, Matthew Henry, and First "
     "Samuel 16:7. Brian, who has led other blind people many times, on being judged by the outside, on how he "
     "leads, and on whose arm he has hold of. It closes with the hymn Holy, Holy, Holy."),
]

# The trailer: a short taste of the episodes, on the home page and at the top of the Episodes page.
TRAILER = {"youtube": "2TDaUBlFbgc", "mp3": "not_by_sight_00_trailer.mp3", "minutes": 4,
           "title": "Not By Sight: the trailer"}

# The YouTube playlist that joins the trailer and every episode, in order.
PLAYLIST = "https://www.youtube.com/playlist?list=PLSZO9vlYl7pE"

INTRO = [
    "Each story of sight given by Jesus is also an episode of about twenty minutes, made for listening. You will "
    "hear the passage read word for word from the Berean Standard Bible, the place and the time, an imagined scene "
    "or two, and Brian's own thoughts, with his music.",
    "From episode 7 the series turns to the Law: four episodes on what God commanded about the blind. They have no "
    "imagined scenes. In their place are the Hebrew words the laws turn on, followed through the rest of the Bible, "
    "and the old books read in their own voices.",
    "Every episode plays here as a plain audio file, or downloads as an MP3 to keep. The same episode is on YouTube "
    "with pictures and captions. Start anywhere. Each one stands by itself.",
]
