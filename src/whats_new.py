"""What's new: the changes a returning reader would notice, by date, newest first; and an RSS feed of the same.

Entries are written by hand, for readers, not copied from commit messages. Each one: the date (YYYY-MM-DD), a
short title, a sentence or two, and the page to go to (relative to the site root). Add new entries at the top.

A small script (static/display.js) remembers the date of the reader's last visit in their own browser and marks
the entries newer than that. With the script off, the page is simply the dated list.
"""

TITLE = "What's new"
SLUG = "whats-new.html"
FEED = "feed.xml"
SITE = "https://blindnessinthebible.com/"

ENTRIES = [
    ("2026-12-24", "A new study: Are we blind too?",
     "The third study on spiritual blindness is finished. Some Pharisees asked Jesus, \"Are we blind too?\" The page "
     "follows the Bible's picture of a calloused heart through Isaiah, the parable of the sower, the disciples in the "
     "boat and the last week in Jerusalem, and asks whether there is a way back. Brian writes about dark years when "
     "he could see, and about a line he changes when he sings Amazing Grace. The episode comes in the new year.",
     "spiritual/are-we-blind-too.html"),
    ("2026-12-24", "Episode 18: Blind guides",
     "The second episode on spiritual blindness. Jesus called the most respected Bible teachers of His day blind "
     "guides, and there was nothing wrong with their eyes. The speck and the beam, the complaint about unwashed "
     "hands, and Matthew 23 taken one picture at a time, with Brian on what it is to be judged by the outside and "
     "on leading other blind people. The Blind guides page is no longer a draft: it has the player, the study, "
     "four pictures from the episode and the map.",
     "spiritual/blind-guides.html"),
    ("2026-12-15", "Episode 17: A great light, and a new series",
     "A Christmas episode, and the first of a series on the people the Bible calls blind, who could all see. Isaiah's "
     "great light over Galilee, the shepherds, Simeon, the Magi, and the scribes who knew the answer and stayed home, "
     "with Brian on the candles he cannot see on Christmas Eve. The new page has the study, the old books, the "
     "player and the map, under a new heading, Spiritual blindness.",
     "spiritual/a-great-light.html"),
    ("2026-12-13", "Four more old books on the shelf",
     "Augustine's sermons on the Gospel of John, Delitzsch on Isaiah, Ramsay on the seven churches of Revelation, "
     "and a selection of Spurgeon's sermons on the blind, the dark and the light. They are for the verses where the "
     "Bible uses blindness as a picture. No page quotes them yet; the bookshelf says what each is and how to read it.",
     "bookshelf.html"),
    ("2026-11-23", "Pictures from the episodes on the six sight-lost pages",
     "Zedekiah, Isaac, Jacob, Eli, Ahijah and Samson each now carry four paintings from their episode, under what led "
     "up to it, what happens, in their shoes, and the place and the time, with the map after them. Every picture has "
     "its words for the screen reader.", "stories/index.html"),
    ("2026-11-23", "The Zedekiah, Isaac, Jacob and Samson pages, filled out after the series",
     "The last four of the six to get the fuller treatment the Eli and Ahijah pages already had: how much each man "
     "could see and the Hebrew word for it, where the day falls in his life, the senses, before and after, what came "
     "of it, with the old books and the verses the episodes dug out, threads to the other pages and the words page, "
     "and the rest of Brian's paragraphs from the episodes. Samson has the whole of his story now, from Zorah to the "
     "pillars, and the figure between Samson and Zedekiah is five hundred years, corrected on the words page too.",
     "stories/samson.html"),
    ("2026-11-23", "Episode 16: Between the pillars",
     "The last episode of the series on sight lost and not given back: Samson, blind in the hall at Gaza, asking the "
     "boy to put him where he can feel the pillars. The whole of his story told fuller than before, Judges 16 word for "
     "word, an imagined prison and the mill, Brian on losing his sight in the prime of life and the three years before "
     "he knew what he was for, Matthew Henry on a man who was blind before his eyes were taken, the quarryman's word "
     "naqar, and the bronze that ties Samson to Zedekiah. At the end of the six, the first verse this program ever "
     "read, John 9:3. It plays on the Samson page and on the Episodes page.", "stories/samson.html"),
    ("2026-11-15", "The Ahijah page, filled out after the episode",
     "The order of verses 4, 5 and 6: blindness, the telling, the hearing. I have been sent to you. The chapter built on "
     "her feet, and what such and such means. The promise's second half, the calves, and the king who never sent until "
     "his boy fell ill. The threshold at Tirzah, beyond the Euphrates said for the first time, and the last mention of "
     "Ahijah's name. More of Matthew Henry, and Josephus. Brian's paragraphs from the episode, including his last word. "
     "Links to Eli, the other old man of Shiloh, and to the words page.", "stories/ahijah.html"),
    ("2026-11-15", "Episode 15: The sound of her feet",
     "The fifth episode of the series on sight lost and not given back: Ahijah, the blind old prophet at Shiloh, "
     "and the queen who came to his door in disguise. The torn cloak, the golden calves, 1 Kings 14 word for word, "
     "an imagined walk from Tirzah, the first time anyone in the Bible says beyond the Euphrates, Matthew Henry on "
     "the eyes of the mind least diverted, the Hebrew word for eyes that stood, and Brian on the one blind man in the "
     "series who did not have to work anything out. It plays on the Ahijah page and on the Episodes page.",
     "stories/ahijah.html"),
    ("2026-11-15", "The Eli page, filled out after the episode",
     "Where the story falls in his life: Hannah at the doorpost, the little robe, the boy he raised, the sons he could "
     "not govern, and the man of God who told Eli that his own eyes would fail and his heart would grieve, which "
     "chapter 4 pays out in two verses. Matthew Henry on the careful magistrate. Brian's words from the episode, "
     "including the short list of voices in a blind man's house and eyes that have stopped moving. Links to Ahijah, "
     "the other old man of Shiloh, and to the two Hebrew words.", "stories/eli.html"),
    ("2026-11-14", "Episode 14: The voice in the night",
     "The fourth episode of the series on sight lost and not given back: Eli, the blind old priest at Shiloh, and "
     "the boy who ran to his bedside three times in the night. Hannah and the little robe, 1 Samuel 3 word for "
     "word, the gate where a runner went past an old man on a chair, Matthew Henry on the careful magistrate, two "
     "Hebrew words for eyes that fail, and Brian on the patience you have whether you want it or not. It plays on "
     "the Eli page and on the Episodes page.", "stories/eli.html"),
    ("2026-11-09", "Episode 13: I know, my son",
     "The third episode of the series on sight lost and not given back: Jacob, old in Egypt and hardly able to "
     "see, with his hands crossed on two grown grandsons and his son reaching in to move them. Wagons on a road "
     "near Hebron, Genesis 48 word for word, Matthew Henry on the eye of faith, the Hebrew word for eyes grown "
     "heavy, and Brian on provision, on asking who is there, and on saying I know. It plays on the Jacob page and "
     "on the Episodes page.", "stories/jacob.html"),
    ("2026-11-02", "Episode 12: The voice and the hands",
     "The second episode of the series on sight lost and not given back: Isaac, old and blind, and the son who "
     "walked in at the wrong hour. The chapter sense by sense, a blind author of 1872 on a careful blind man, the "
     "Hebrew word for eyes that grow dim, and Brian on the two kinds of trust a blind man lives by. It plays on the "
     "Isaac page and on the Episodes page.", "stories/isaac.html"),
    ("2026-10-31", "Episode 11: The last thing he saw",
     "The first episode of the new series on sight lost and not given back: Zedekiah, the last king in Jerusalem. "
     "It opens with sound, what God made it to do and the sounds a blind man cannot unhear, and Brian tells for the "
     "first time what the months of trying to save his eyes were like. It plays on the Zedekiah page and on the "
     "Episodes page.", "stories/zedekiah.html"),
    ("2026-10-30", "From Brian on Ahijah, and the thread's last scene",
     "Brian's thoughts on the blind prophet and the disguised queen: feet that tell him nothing, the still eyes he "
     "shares with Eli, the recognition question of Genesis coming to its end, and Matthew Henry on the mind's eye. "
     "The Ahijah page gains its life frame, and Seen and unseen gains a closing scene at Shiloh.",
     "stories/ahijah.html"),
    ("2026-10-30", "From Brian on Zedekiah",
     "Brian on the last king of Judah: sounds that cannot be unheard, the violence done to a failing eye, the walk "
     "from Riblah, and the last thing he himself saw.",
     "stories/zedekiah.html"),
    ("2026-10-30", "From Brian on Eli",
     "Brian on the priest who waited by the road: patience without choice, hearing what you cannot act on, "
     "what a blind man hears in his own house, and the answer Eli gave in the night.",
     "stories/eli.html"),
    ("2026-10-30", "From Brian on Samson",
     "Brian on the one man blinded in the prime of his strength: the sudden loss, the Hebrew word naqar and his own "
     "surgeries, and purpose found again at the pillars.",
     "stories/samson.html"),
    ("2026-10-30", "From Brian on Jacob",
     "Brian's thoughts on Jacob blessing Joseph's sons: the seeing-verb for knowing, touch as the most important sense, "
     "Matthew Henry on the eye of faith, and the two Hebrew words for the two men's failing eyes.",
     "stories/jacob.html"),
    ("2026-10-29", "Seen and unseen, and where Isaac and Jacob stand in their lives",
     "A new thread page follows the deceits of Genesis from Isaac at Gerar to Jacob's crossed hands and asks what "
     "the eye had to do with each. The Isaac and Jacob story pages gain a section placing the blind scene in the "
     "whole of the man's life.",
     "stories/seen-and-unseen.html"),
    ("2026-10-27", "A blind man's car",
     "Brian's own account of losing one car and being given another, written from his recordings, and how this "
     "site came to take up his spare hours in between. Linked from the About page.",
     "a-blind-mans-car.html"),
    ("2026-10-22", "Brian asks",
     "A new page gathers the questions Brian has asked while reading, each with a short answer and a link to the page "
     "that answers it in full, and lists the four still open at the foot.",
     "brian-asks.html"),
    ("2026-10-20", "The words, in one place",
     "A new page gathers every Hebrew word the site follows, and the New Testament's word for blind, with how often "
     "each occurs and where. The counts are read from the tagged Hebrew and Greek texts, now on the bookshelf in full.",
     "words.html"),
    ("2026-10-20", "Episode 10: The blind animal and the altar",
     "The last of the four episodes on the Law, and the one Brian found hardest: the law of the blind animal, the "
     "market it made in the Temple, Malachi's test, and a look back over all four laws. It plays on the blind-animals "
     "page and on the Episodes page.", "law/blind-animals.html"),
    ("2026-10-19", "Episode 9: The blind priest",
     "The third episode on the Law: the one rule that kept a blind man from a task, and what it did not keep him "
     "from. It plays on the blind-priest page and on the Episodes page.", "law/priest.html"),
    ("2026-10-19", "Episode 8: The servant's eye",
     "The second episode on the Law: the one law that puts a price on an eye, and pays it to the man who lost it. "
     "It plays on the servant-blinded page, where Brian's closing thoughts on the shackles of blindness are now "
     "added, and on the Episodes page.", "law/servant-blinded.html"),
    ("2026-10-19", "Episode 7: The stumbling block",
     "The first of four episodes on the Law. One sentence given at Sinai, a word Brian stopped at, and the Hebrew "
     "behind it followed through the Bible, with Matthew Henry, Josephus and the oldest law codes read in their own "
     "voices. It plays on the stumbling-block page and on the Episodes page.", "law/stumbling-block.html"),
    ("2026-10-17", "All six episodes re-mixed with quieter music",
     "After listeners said the music was too loud on phone speakers, Brian re-mixed every episode with the music set "
     "lower under the voices. Episodes 1 to 3 also gain the series map, Brian's photograph and the new closing words, "
     "and every episode now ends on a card with the site address. The YouTube addresses have changed; the old copies "
     "point to the new ones.", "episodes.html"),
    ("2026-10-16", "A new last line on every page",
     "The footer now says what the site is and what you may do with it: Brian's work, counted a gift from God through "
     "him, and given on, free to copy, quote and share under a Creative Commons Attribution licence.", "check-our-work.html"),
    ("2026-10-16", "Blind animals and the altar: Brian's thoughts, and more on the page",
     "Brian on the word broken, on doing the same things by different steps, and on the blind firstborn that was eaten "
     "at home as ordinary meat. The page also gains the word tamim, whole; the Temple market that this law created, "
     "which Jesus cleared; Malachi's argument in order; and what a gift cost the giver, from Abel to the widow's two "
     "coins. All four Law pages now carry Brian's thoughts.", "law/blind-animals.html"),
    ("2026-10-16", "The blind priest: Brian's thoughts",
     "Brian's three questions about the blind priest, now answered on the page, and his thoughts on blind pastors "
     "today and on the low expectations that shackle more than any law did.", "law/priest.html"),
    ("2026-10-16", "The servant blinded by his master: Brian's thoughts, and the Jubilee",
     "Brian on the eye and the tooth, on pricing sight, and on what freedom is worth to a blind man. The page's word "
     "section adds deror, the Jubilee's word for liberty, which is also Isaiah's word for what the Anointed One "
     "proclaims.", "law/servant-blinded.html"),
    ("2026-10-16", "The bookshelf, and this page",
     "A page listing every source on the reference shelf, what it is for and which pages cite it; and this page, "
     "which remembers your last visit on your own device and marks what is new since.", "bookshelf.html"),
    ("2026-10-14", "The Hebrew word behind each law",
     "Each of the four Law pages now has a section called The word: the Hebrew word the law turns on, what it means, "
     "and where else the Bible uses it. On the stumbling block page it answers Brian's question about whether a "
     "stumbling block means a trip or a fall.", "law/stumbling-block.html"),
    ("2026-10-14", "The Law pages read more carefully",
     "The section front now says the reading is Brian's and claims less for it. Josephus's retelling of the "
     "stumbling block law is quoted in full.", "law/index.html"),
    ("2026-10-13", "Episode 6: The answer to John",
     "John the Baptist, in prison, sends two friends with one question, and the answer he gets back begins with "
     "blind people. The last of the six episodes on sight given by Jesus.", "stories/answer-to-john.html"),
    ("2026-10-13", "The trailer, the Episodes page and a playlist",
     "A four-minute trailer on the home page; a page with every episode to play or download; and a YouTube playlist "
     "that runs the trailer and all six episodes in order.", "episodes.html"),
    ("2026-10-12", "Pictures on every page",
     "A painting on every story and study page, in one style, each with a written description and a caption. The "
     "list of stories shows a small picture beside each one.", "stories/index.html"),
    ("2026-10-12", "Text size and colours",
     "A panel near the top of every page for larger text, several colour sets including high contrast and low "
     "glare, a plainer letter style and wider spacing. Choices stay on your device.", "accessibility.html"),
    ("2026-10-12", "Episode 5: The blind in the crowd",
     "Two crowds, on a mountain above the Sea of Galilee and in the Temple at Jerusalem, where the blind were healed "
     "with no names given.", "stories/crowds-by-the-sea.html"),
    ("2026-10-11", "Episode 4: The ones who followed",
     "Two blind men who followed Jesus by sound into a house, and a man who was both blind and mute. From this "
     "episode on, each one carries a map in words.", "stories/two-blind-men.html"),
    ("2026-10-10", "Episode 3: The blind man at Bethsaida",
     "The one healing in the Gospels that comes in two stages.", "stories/bethsaida.html"),
    ("2026-10-10", "Check our work",
     "A page on how to verify any claim on the site, take the data, and rebuild the site yourself. The whole work "
     "is now under open licences.", "check-our-work.html"),
    ("2026-10-09", "Episode 2: Bartimaeus at Jericho",
     "A blind beggar at the roadside who would not be quieted.", "stories/bartimaeus.html"),
    ("2026-10-08", "The first episode, for listening",
     "The man born blind, as an episode of about sixteen minutes: the passage read word for word, the place and the "
     "time, an imagined walk down to the Pool of Siloam, and Brian's own thoughts.", "stories/man-born-blind.html"),
    ("2026-10-06", "What blind means here, and how it was made",
     "A page on the spectrum of blindness, read before the studies; and a page on how the site is made and why its "
     "quotations can be trusted.", "what-blind-means.html"),
    ("2026-10-05", "Blindness as a picture",
     "Seven pages reading the verses where blindness stands for something else, plainly, asking who is actually "
     "called blind.", "picture/index.html"),
    ("2026-10-03", "The law, living blind then, and the place and the time",
     "Four pages on what God commanded about the blind; six on daily life without sight in each kind of place; and "
     "a sourced section on the place and the time for every story.", "law/index.html"),
    ("2026-10-02", "The site begins",
     "The catalog of every verse that speaks of blindness, and the stories, each with the full passage from the "
     "Berean Standard Bible.", "index.html"),
]

INTRO = [
    "What has changed on the site, newest first, for readers coming back. Each entry links to the page to go to.",
    "If your browser allows it, the site remembers the date of your last visit on this device only, and marks the "
    "entries newer than that. Nothing is sent anywhere. A different computer or browser will not know when you were "
    "last here, so the dates are always shown.",
]
