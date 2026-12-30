"""The rest of the series on spiritual blindness: one page for each episode from 18 to 22.

These five pages went up on 22 December 2026 as first drafts for Brian to read, each marked "draft" so the
site shows an Under construction note, keeps the page out of search engines, and marks it in the section list.
Take the "draft" key off a page when Brian has approved it.

Brian's note on 22 December 2026, after reading the first drafts: they read like seminary, and he wants Bible
study. So a page here is written in short paragraphs and everyday words, explains its terms, keeps Greek to a
sentence, and may carry a "plain" part that takes a hard passage one picture at a time. Blind guides was redone
that way first.

The bones are the same as every study page (see src/pages.py). `around` and `says` come from the text and its
near context. `notice` is a reading, worded as one. `place_and_time` quotes the reference shelf word for word,
with the source named on every paragraph; tests/test_site.py checks every quoted phrase against the Bible text
and the shelf files. `brian` is empty on purpose: his paragraphs are written with him, after he has read the page.
"""
from __future__ import annotations


def _t(text: str) -> str:
    """One paragraph, written over several lines."""
    return " ".join(text.split())


def _ps(*texts: str) -> list[str]:
    """Several short paragraphs under one heading."""
    return [_t(x) for x in texts]


BLIND_GUIDES = {
    "slug": "blind-guides", "section": "spiritual", "title": "Blind guides",
    # The draft mark came off on 24 December 2026, when episode 18 was made from this page and went on the site.
    "listen": {"youtube": "tyFh8noKYXQ", "mp3": "not_by_sight_18_blind_guides.mp3", "minutes": 28,
               "title": "Not By Sight, Episode 18: Blind guides",
               "inside": "the three passages read word for word, where each scene falls in the story of Jesus, "
                         "Matthew 23 taken one picture at a time, the old books, and Brian's own thoughts, with "
                         "music. It closes with the hymn Holy, Holy, Holy, played without the words"},
    "question": _t("""Jesus called the most respected Bible teachers of His day blind guides. As far as we are told, there was nothing wrong with their eyes. What did He see that they could not?"""),
    "passages": [("Luke", 6, 39, 42), ("Matthew", 15, 1, 20), ("Matthew", 23, 16, 28)],
    "around": _ps(
        """Most people know the saying about the speck and the beam, even people who have never opened a Bible.
        Fewer know that in Luke, two sentences earlier, Jesus gives another picture: a blind man leading a blind
        man. He
        used that picture more than once. In Matthew He says plainly who He means: the Pharisees and the scribes.""",
        """Who were they? The scribes were the trained teachers of the Law of Moses. The Pharisees were a strict
        group who set out to keep that Law down to the smallest detail, and who had added many rules of their own
        to make sure of it. Ordinary people looked up to them. If you had asked who the most godly men in the
        country were, these are the men most people would have named.""",
        """This page follows Jesus through three scenes. In the first He is teaching His own disciples. The other
        two can be placed in His story, and both of them sit beside earlier episodes of Not By Sight.""",
        """The scene in Galilee comes about a year before the cross. John tells us the Passover was near when Jesus fed the five thousand, and the next Passover John names is
        the one at which He died. That night Jesus and the disciples crossed the lake and landed at Gennesaret, a
        small plain on the north-west shore, close to Capernaum, the town He had made His home. He healed the sick
        there. The complaint about hand washing is the next thing Matthew tells. Galilee is the north of the country. The men with the complaint had come from Jerusalem, in the south, three days or more on foot.""",
        """What happened next is in episodes 5 and 3. Jesus left for the district of Tyre and Sidon, to the north-west, came back
        along the Sea of Galilee, and went up a mountain. Crowds brought Him the lame and the blind, and Matthew
        says they saw "the blind seeing". Then He fed four thousand. That is episode 5, The Blind in the Crowd.
        Soon after, Mark tells us, at Bethsaida He took a blind man by the hand and led him out of the village. That is episode
        3. So around the time Jesus called men with good eyes blind guides, He was giving sight to people who had
        none.""",
        """The scene in the Temple comes a year later, in the last week. Jesus had come up the road from Jericho,
        where, as Mark tells it, a blind beggar named Bartimaeus called out to Him (episode 2). He rode into Jerusalem and drove out those who were buying and selling in the Temple courts, and Matthew adds one line: "The blind and the lame came to Him at
        the temple, and He healed them." That is the other half of episode 5. Soon after, in those same courts, He
        spoke the words of Matthew 23. It is the last time Matthew shows Him teaching the crowds. When He
        finished He walked out of the Temple, and within days He was on the cross."""),
    "says": _ps(
        """Start with the one everybody knows. Jesus asks His disciples, "Why do you look at the speck in your
        brother's eye but fail to notice the beam in your own eye?" A speck is a splinter or a bit of straw. A beam is a large building timber. Picture it: a man with a plank in his eye, leaning in to help his friend with a splinter.
        Then comes the hard word. "You hypocrite! First take the beam
        out of your own eye, and then you will see clearly to remove the speck from your brother's eye." Notice
        who He is talking to. It is not the Pharisees. It is His own followers. Anyone can become this man.""",
        """Now Galilee. Some Pharisees and scribes come all the way from Jerusalem with a complaint: "Why do Your
        disciples break the tradition of the elders? They do not wash their hands before they eat." This was not
        about germs. It was a religious washing, done a set way before every meal. And it was not in the Law of
        Moses. It was a tradition, a rule that teachers had added. Jesus calls it "your tradition", and He
        answers with a question of His own: "why do you break the command of God for the sake of your
        tradition?\"""",
        """He gives them an example. God said, "Honor your father and mother". That includes looking after them
        when they are old. But the teachers allowed a way round it. A man could declare that his money was "a
        gift devoted to God". After that he did not have to use it to help his parents. The words sounded holy. And his mother and father went without. Jesus says, "Thus you nullify the
        word of God for the sake of your tradition." Then He quotes the prophet Isaiah: "These people honor Me
        with their lips, but their hearts are far from Me.\"""",
        """Then He calls the crowd over and answers the hand washing itself. "A man is not defiled by what enters
        his mouth, but by what comes out of it." Defiled means made unclean before God. Peter asks Him to
        explain, and He does, very plainly. Food goes into the stomach and passes out of the body. But "the
        things that come out of the mouth come from the heart, and these things defile a man". He lists them: evil thoughts, murder, adultery, sexual immorality, theft, false testimony and slander. "These are what defile a man, but eating with
        unwashed hands does not defile him." A person can have spotless hands and a filthy heart. Jesus says unwashed hands are not what defiles a person.""",
        """In the middle of this the disciples come to Him. Did He know the Pharisees were offended? His
        answer is where the phrase is first heard: "Disregard them! They are blind guides. If a blind man leads a
        blind man, both will fall into a pit.\"""",
        """The third scene is in the Temple, in the last week. This time Jesus is not answering a complaint. He is speaking in front of the crowd and His disciples, and He says the word blind five times, each time
        straight to the scribes and Pharisees: blind guides, blind fools,
        blind men, blind guides again, and at last "Blind Pharisee!" The wording is hard for us, because He is
        talking about customs we no longer have. The next part takes it one picture at a time."""),
    "plain": {
        "title": "Matthew 23 in plain words",
        "items": [
            ("The promises, verses 16 to 22", _t(
                """The teachers had rules about which promises a person had to keep. If you swore by the Temple,
                they said, it did not count. If you swore by the gold of the Temple, it did. Swear by the altar
                and you were free. Swear by the gift lying on the altar and you were bound. It worked a little
                like a child crossing his fingers behind his back. A person who knew the rules could make a
                promise that sounded solemn and then walk away from it. Jesus asks the obvious question: "Which
                is greater: the gold, or the temple that makes it sacred?" The gold only matters because of the
                Temple, and the Temple only matters because of God. Jesus says that whoever swears by the Temple swears by the One who dwells in it. So none of those promises is a small one.""")),
            ("The herbs, verse 23", _t(
                """The Law told Israel to give God a tenth of the harvest. That tenth is called a tithe. The
                Pharisees were so careful about it that they counted out a tenth of the herbs from the kitchen
                garden: "mint, dill, and cumin". Picture a man sorting seeds into ten little piles. Jesus does
                not tell him to stop. He says, "You should have practiced the latter, without neglecting the
                former." What He minds is what was left undone while the counting went on: "justice, mercy, and
                faithfulness". He calls those the weightier things. They are also the things that cannot be put
                in a pile and counted.""")),
            ("The gnat and the camel, verse 24", _t(
                """Under the Law some animals were unclean and not to be eaten. A gnat is tiny. A camel is very large. The Law names the camel as unclean, and the gnat came under its rule about flying
        insects. Careful people strained their
                wine so as not to swallow a gnat by accident. Jesus says, "You strain out a gnat but swallow a
                camel." The picture is a man squinting into his cup for an insect, with a camel going down his
        throat.""")),
            ("The cup, verses 25 and 26", _t(
                """"You clean the outside of the cup and dish, but inside they are full of greed and
                self-indulgence." Nobody washes dishes that way. The inside is the part you drink from. Jesus
                says to start there: "First clean the inside of the cup and dish, so that the outside may become
                clean as well.\"""")),
            ("The tombs, verses 27 and 28", _t(
                """A whitewashed tomb is freshly painted and bright in the sun, and it is still a grave. "On the
                outside you appear to be righteous," He says, "but on the inside you are full of hypocrisy and
                wickedness." That is the plainest sentence in the chapter. Everything before it has been saying
                the same thing.""")),
        ],
    },
    "notice": _ps(
        """Put the three scenes together and one thing runs through all of them. The Pharisees were experts at the
        outside. Clean hands. A gift announced for God. Herbs counted out. A polished cup. A white tomb. Every one
        of those can be seen, and every one of them looked good. Jesus says so Himself: "All their deeds are done
        for men to see" (Matthew 23:5). And each time He points to something that does not show: the heart, the
        inside of the cup, the parents at home who went without, justice and mercy.""",
        """So what did He see that they could not? He saw the inside. And they could not see themselves. That is
        why the beam belongs on this page. The man in that picture is not looking at nothing. He is looking hard,
        at somebody else. The Bible had said it long before: "man sees the outward appearance, but the LORD sees
        the heart" (1 Samuel 16:7).""",
        """Notice that Jesus does not tell them to stop tithing. The small things were not wrong in themselves. Their
        blindness was that the outside had become the whole thing.""",
        """One small thing about the word. Strong's dictionary says the Greek word for blind in these verses comes from a word that means to wrap in
        smoke, and that this same word was used for being puffed up with pride.""",
        """Now the pit. Jesus does not say that only the guide falls into it. He says, "both will fall into a
        pit." So the warning is for the people walking behind as well. In Luke He gives the reason in the very next
        sentence: "everyone who is fully trained will be like his teacher." A student does not end up somewhere
        better than the teacher went. He ends up in the same place. So this study ends with two questions. Who
        am I following? And who is following me?"""),
    "assumes": _t("""The saying takes it for granted that one blind man could not safely lead another along a road
                  with an open pit in it. On the roads of that day, with no long cane and no guide dog, that seems a fair thing to say. But notice what the saying leaves alone. It does not say that a blind
                  person cannot learn a road, or teach, or lead in anything. The Bible shows blind people being
                  led by the hand again and again and blames nobody for it: the man at Bethsaida (Mark 8:23), Saul
                  going into Damascus (Acts 9:8), Samson in Gaza (Judges 16:26). God says He will do it Himself:
                  "I will lead the blind by a way they did not know" (Isaiah 42:16). The fault Jesus finds is not
                  that these men cannot see. It is that they cannot see, will not admit it, and have taken the
                  front of the line."""),
    "who": _t("""Count who is called blind on this page. The scribes and Pharisees, five times in one speech. The man with the beam is not called blind. Jesus calls him a hypocrite, the same word He uses for the
        Pharisees, and tells him that once the beam is out, "you will see clearly". As far as we are told, there was
        nothing wrong with the eyes of any of them. The scribes and Pharisees were teachers and leaders. No blind person is called
              a blind guide anywhere in the Bible. And the people being led? They fall into the pit too. Yet in that same chapter Jesus says how often He had
        longed to gather the people of Jerusalem "as a hen gathers her chicks under her wings", and then adds, "but you were unwilling!" (Matthew 23:37)."""),
    # Brian's words. First paragraph from his notes of 22 December 2026; the rest drafted with him on screen on
    # 23 December 2026 from what he told me, and approved by him that day ("yes, put it on there with the footing line").
    "brian": [
        _t("""I used to notice what people looked like. I can't now, and I couldn't care less. What I notice is how
           someone treats me and how they talk to me. I am far less distracted by appearances than I was. That is
           not a virtue. It is just what happens when the outside is taken away."""),
        _t("""People put a lot of work into how they look. All of that is lost on me. What is left is how they speak
           and what they do, and I think I read people better for it."""),
        _t("""I also know what it is to be judged by the outside. Many people assume that being blind affects my
           mind, or what I am able to do. I get overlooked a lot. At a restaurant the server will turn to my wife
           and ask, "What will he have?\""""),
        _t("""Now, about a blind man leading a blind man. I have done it many times. I worked at a rehab center for
           the blind, with people who were just learning to get around on their own. When I lead another blind
           person I change how I use my cane. I sweep the whole path, wide enough for both of us, and not just my
           own side. I can lead because I know I do not see, so I check the ground for two. That is how I try to
           make this podcast. I am not always sure of my footing, so I check constantly."""),
        _t("""When someone guides me, I take their arm and tell them to relax and walk normally. I do not worry
           much about how they do it. But I know this: wherever they end up, I end up."""),
        _t("""That is true for you too. Everyone has hold of somebody's arm."""),
        _t("""Jesus never called a blind person a blind guide. He kept that name for men who were sure they could
           see. Not seeing was never the danger. Being sure you see is."""),
        _t("""I do not see the road, and I do not need to. I have hold of the arm of the One who said, "I am the
           light of the world.\""""),
    ],
    "place_and_time": [],
}

ARE_WE_BLIND_TOO = {
    "slug": "are-we-blind-too", "section": "spiritual", "title": "Are we blind too?",
    # Reworked on 24 December 2026 on Brian's direction: lean into the calloused heart, the sower, the disciples'
    # own hard hearts and how they kept asking, God sending "again and again", and the door left open. Plain words.
    "question": _t("""Some Pharisees asked Jesus, "Are we blind too?" The Bible speaks of a calloused heart. What is
                   that, how does a person come by one, and is there a way back?"""),
    "passages": [("John", 9, 35, 41), ("Isaiah", 6, 8, 13), ("Matthew", 13, 1, 23), ("Mark", 8, 14, 21),
                 ("John", 12, 35, 43)],
    "around": _ps(
        """The question on this page is asked at the end of John chapter 9. That chapter was our first episode, The
        Man Born Blind. Jesus gave sight to a man who had been blind from birth, and He did it on a Sabbath. He was brought before the Pharisees, and later called in a second time. His parents were questioned in between. At the end, John says, "they threw him out". Jesus heard
        of it and went and found him. Some Pharisees were near enough to hear what He said next.""",
        """John tells this after the Feast of Tabernacles (John 7) and before the Feast of Dedication, where he
        notes that it was winter (John 10:22). The cross came at the next Passover.""",
        """To follow His answer, this page goes to four other scenes. One idea runs through all of them: a heart
        that has grown hard.""",
        """The oldest scene is in Isaiah chapter 6. "In the year that King Uzziah died", more than seven hundred
        years before Jesus, Isaiah saw the Lord seated on a throne. He heard Him ask who would go, and he said,
        "Here am I. Send me!" The errand he was given is about a calloused heart. The New Testament quotes it
        in all four Gospels and in Acts.""",
        """The second scene is beside the Sea of Galilee, in the north of the country. In Matthew it follows a
        clash. A man who was blind and could not speak was brought to Jesus, and He healed him. That man is in
        episode 4. The crowds asked, "Could this be the Son of David?" The Pharisees said His power came from the
        prince of demons. Matthew goes on with His reply, a demand for a sign, and a visit from His mother and brothers, and then writes, "That same day Jesus
        went out of the house and sat by the sea." So many people came that He got into a boat and taught from
        it, with the crowd standing on the shore. Matthew says, "He told them many things in parables". A
        parable is a short story from everyday life with a meaning under it.""",
        """The third scene is in a boat on that same lake, later on. By then Jesus had fed the five thousand, and after that the four thousand. The feeding of the four thousand is in episode 5, The Blind in the Crowd.
        The disciples had been there both times. Now they were crossing the lake with one loaf of bread in the
        boat. When they landed at Bethsaida, some people brought a blind man to Jesus. That is episode 3.""",
        """The last scene is in Jerusalem, in the final week. Jesus had ridden into the city with the crowd
        shouting "Hosanna!" John chapter 12 gives what He said to the crowd there. Then John stops to sum up how
        the people had answered all that He had done in front of them."""),
    "says": _ps(
        """Start with the question. Jesus says, "For judgment I have come into this world, so that the blind may
        see and those who see may become blind." The first half had just happened. Some Pharisees hear the second
        half and ask, "Are we blind too?" He answers, "If you were blind," and then, "you would not be guilty of
        sin. But since you claim you can see, your guilt remains.\"""",
        """Now Isaiah. He is sent to tell the people, "Be ever hearing, but never understanding; be ever seeing,
        but never perceiving." Then comes the order: "Make the hearts of this people calloused; deafen their ears
        and close their eyes." Otherwise, the Lord says, they might see and hear and understand, "and turn and be
        healed". Isaiah does not argue. He asks, "How long, O Lord?" The answer is hard: until the cities lie
        ruined and the land is left empty. But the chapter's last line is about what will be left. A tree that is
        cut down leaves a stump, and "so the holy seed will be a stump in the land".""",
        """Beside the lake, Jesus tells a story about a farmer sowing seed. The seed lands in four places. "Some
        seed fell along the path, and the birds came and devoured it." Some fell on rocky ground. It came up
        quickly and then withered in the sun "because they had no root". Some fell among thorns, and the thorns
        choked it. And some "fell on good soil and produced a crop". He ends with one line: "He who has ears, let
        him hear.\"""",
        """The disciples come to Him and ask, "Why do You speak to the people in parables?" His answer is not an
        easy one. He tells them the knowledge "has been given to you, but not to them". Then He says, "This is why
        I speak to them in parables", and the reason He gives is in words from Isaiah: "Though seeing, they do not
        see; though hearing, they do not hear or understand." He quotes the prophet directly: "For this people's
        heart has grown callous; they hardly hear with their ears, and they have closed their eyes." Then He says to them: "But blessed are your eyes because they see".""",
        """Then He explains the story to them. The seed is the message. The path is the person who "hears the
        message of the kingdom but does not understand it". Then, He says, "the evil one comes and snatches away
        what was sown in his heart". The rocky ground is the person who takes the word with joy and lasts only a
        short time. The thorns are the worries of this life and the pull of wealth. The good soil is "the one who
        hears the word and understands it".""",
        """Mark adds two things about that day. Jesus spoke to the crowd in parables "to the extent that they could
        understand". And "privately He explained everything to His own disciples". How did that begin? Mark
        says that as soon as Jesus was alone with them, "they asked Him about the parable".""",
        """Now the boat. The disciples have forgotten to bring bread. Jesus warns them about "the leaven of the
        Pharisees and of Herod". Leaven is yeast. They start talking about having no bread. He asks them, "Do you
        still not see or understand? Do you have such hard hearts?" And then, "Having eyes, do you not see? And
        having ears, do you not hear?" He asks how many baskets were left over after the five thousand. "Twelve,"
        they say. And after the four thousand? "Seven." Then: "Do you still not understand?" Mark had already said it outright once before, on the night Jesus walked on the water: "their hearts had been hardened".""",
        """Last, Jerusalem. Jesus tells the crowd, "Walk while you have the Light, so that darkness will not
        overtake you." And again, "While you have the Light, believe in the Light". Then John writes, "He went
        away and was hidden from them." John sums up: "Although Jesus had performed so many signs in their
        presence, they still did not believe in Him." He says, "For this reason they were unable to believe." And
        he gives Isaiah's words this way: "He has blinded their eyes and hardened their hearts". Then John adds
        one more thing: "Nevertheless, many of the leaders believed in Him." They kept quiet about it, "for fear
        that they would be put out of the synagogue". John 9 says that same threat was already in force when
        the man born blind was questioned."""),
    "plain": {
        "title": "A calloused heart, one step at a time",
        "items": [
            ("What a callus is", _t(
                """A callus is a patch of skin that has grown thick and hard. It comes where something rubs the
                same spot over and over, the way a shovel handle rubs the palm of a hand. It builds up slowly, and the spot feels less and less. The Bible's words for the
                heart in these verses are just as plain. Strong's dictionary gives the Hebrew word in Isaiah as to make oily or gross, and the Greek word in Matthew as to thicken. The Greek word in Mark and in
                John, the one translated hardened, it gives as to petrify. It says the word seems to come from the name of a kind of stone.""")),
            ("How it grows: John 9", _t(
                """Watch it happen in one chapter. First the Pharisees hear the man himself. At that point John
                says, "there was division among them". Some of them were asking how a sinner could do such
                signs. Then the parents are sent for, and they say that this is their son and that he was born
                blind. Then the man is called "a second time". By the end he is told, "You were born in utter
                sin, and you are instructing us?" Nobody in that chapter loses any eyesight he had. They had the man in front of them twice, and his parents once. With each round, the answer the man got was harder.""")),
            ("Who does the hardening?", _t(
                """The same verse of Isaiah is worded three ways in the Bible. In Isaiah the prophet is told to
                do it: "close their eyes". In Matthew, where Jesus quotes it, the people have done it: "they have
                closed their eyes". In John it reads, "He has blinded their eyes", and the old books quoted on this page take that to mean God. The Bible keeps all
                three, and so does this page. The story of Pharaoh in Egypt is told in more than one way too. Before Moses goes back to Egypt, God says, "I will harden his heart" (Exodus 4:21). Twice in Exodus 8 we read that Pharaoh "hardened his heart". In the next chapter we read, "the LORD hardened Pharaoh's heart". And later in that chapter Pharaoh "sinned again and hardened his heart".""")),
            ("Again and again", _t(
                """The Bible has its own phrase for how God deals with a people who will not listen. "Again and
                again the LORD, the God of their fathers, sent word to His people through His messengers because
                He had compassion on them". Through Isaiah He says, "All day long I have held out My hands to an
                obstinate people". John's summing up starts in the same place: "so many signs". And in the Temple,
                in the speech we read last time, Jesus says to Jerusalem, "how often I have longed to gather your
                children together" (Matthew 23:37). The Bible does not hide how that long patience ended in the
                days of the kings. They mocked the messengers until His anger "was stirred up beyond
                remedy".""")),
            ("The withdrawing", _t(
                """What does it mean that God blinded their eyes? One way to read it is to look at what John has
                just described. Jesus says, "Walk while you have the Light". Then, John says, "He went away and
                was hidden from them." In that scene nobody is struck blind. The Light goes away. Luke tells of a moment earlier that week. As Jesus rode toward Jerusalem and saw the city, "He wept over it" and
                said, "If only you had known on this day what would bring you peace! But now it is hidden from
                your eyes.\"""")),
            ("Is there a way back?", _t(
                """Several of these hard passages have something after the hard part. Isaiah's chapter ends with a stump and a holy
                seed. John's summing up has the word "Nevertheless" in it: "Nevertheless, many of the leaders
                believed in Him." Later, in that same city, Acts says "a great number of priests became obedient
                to the faith". Mark calls the disciples' hearts hardened, and yet Jesus later sent the eleven out to make disciples of all nations. Through Ezekiel God makes a promise to His people in exile: "I will
                remove your heart of stone and give you a heart of flesh." And the letter to the Hebrews gives a warning with a time in it. "Today, if you hear His voice, do not harden your hearts". The time it names is today.""")),
        ],
    },
    "notice": _ps(
        """Listen for two little phrases in John 9. The men questioning the man born blind tell him, "We know that
        this man is a sinner." He answers, "Whether He is a sinner I do not know. There is one thing I do know: I
        was blind, but now I see!" Later, when Jesus finds him, the man asks a question: "Who is He, Sir?" And
        then, "Tell me so that I may believe in Him." He does not know, he says so, and he asks to be told. And he is told.""",
        """Now put the disciples beside the Pharisees. Mark uses the same Greek word, hardened, for the hearts of the disciples that John uses in "hardened their hearts". And Jesus asks the disciples about eyes that do not see and ears that do not hear. That is the language of the prophets (Jeremiah 5:21), and close to the words Isaiah was given. So a hard heart is not
        something only His enemies had.""",
        """What is different about the disciples? In these passages, they keep coming back and asking. After the
        sower, "they asked Him about the parable". After another story they say, "Explain to us the parable of
        the weeds in the field." After the hand washing in our last episode, Peter says, "Explain this parable to
        us." More than once Jesus asks them, "Do you still not understand?" But they asked, and He explained.""",
        """That changes how the parables look. Everyone on the shore heard the same story. Mark says Jesus spoke
        to them "to the extent that they could understand". The explanation was given in private, and Mark tells
        us who was there: Jesus was alone "with the Twelve and those around Him", and they asked. A parable does not force its meaning on anyone. It can be asked about. Jesus's own words about this are hard, and in Mark they are harder than in Matthew (Mark 4:11-12). This page does not explain that away.""",
        """Think about the path in the story. It is fair to picture ground that feet have packed hard, with the seed lying on top where the birds can take it. It is the same seed that grows in the good soil. Jesus does not use the word calloused for the
        path. But in the same conversation He quotes Isaiah's line about a heart grown callous, and He says the
        path is the hearer who does not understand.""",
        """Why is a person like this so hard to help? Early in His work, some Pharisees complained about the
        company Jesus kept, and He answered, "It is not the healthy who need a doctor, but the sick." A man who
        is sure he is well does not send for the doctor. Read John 9:41 again with that in mind. The guilt is
        tied to the claim: "since you claim you can see". The man born blind made no such claim.""",
        """So the page comes round to something simple. The man born blind said he did not know. He asked, and he
        was told. The disciples asked, and He explained. Jesus made a promise about asking: "Ask, and it will be given to you; seek,
        and you will find; knock, and the door will be opened to you.\""""),
    "assumes": _t("""John 9:41 has something to say about blindness and blame. If they were
                  blind, Jesus says, they "would not be guilty of sin". As this page reads it, He takes real blindness as the picture of a thing nobody can be blamed for. The chapter began the same way. The disciples asked whose sin
                  it was that the man was born blind, and Jesus said, "Neither this man nor his parents sinned,
                  but this happened so that the works of God would be displayed in him." The picture takes one
                  more thing for granted: that a blind person knows he is blind. The man in this story did not
                  pretend otherwise."""),
    "who": _t("""Count who is called blind on this page, or asked whether they are. Some of the Pharisees in
              Jerusalem: "those who see", who "become blind". The people of Judah in Isaiah's day. The crowds
              beside the lake. The crowds in Jerusalem who had watched the signs. And, in the boat, the disciples: "Having eyes, do you not see?" The charge is made against people who can see: "Though
              seeing, they do not see". The one person in these passages who had been blind is not called blind
              in this second sense. And notice the group John adds near the end, the leaders who believed and
              said nothing. John does not call them blind. He says "they loved praise from men more than praise
              from God"."""),
    # Brian's words, drafted with him on screen on 24 December 2026 from what he told me that day. He asked for
    # them to go on the page for his review ("yes, make those changes and push to the site so I can review
    # there"). In the episode they are split in two: the first three paragraphs near the opening, the rest at
    # the close, where the Narrator reads the hymn verse before his last two paragraphs.
    "brian": [
        _t(""""Are we blind too?" I have asked that about myself. And the honest answer is yes, I was. It was back
           when my eyes worked fine."""),
        _t("""When I could see, there were times in my life that were full of darkness. That was my own doing. I
           knew what was right and I chose not to do it."""),
        _t("""It did not feel like a calloused heart. But I was not still. I was not quiet. And I heard His words to
           me far less often than I do now."""),
        _t("""I was not in that dark place when I lost my sight. That life was about ten years behind me. But
           something changed when I went blind. I became more willing to listen. I was less calloused."""),
        _t("""I do not believe my blindness was a punishment. I believe God uses it. It was not the only way He
           reached me, but it has brought me closer to Him. I am not saying God does this to people. I am saying
           what He did with mine."""),
        _t("""I ask for help now. I ask where things are. I say "I don't know" more than I used to. I think that
           is where it starts."""),
        _t("""I see the same thing all the time in people who are losing their vision. The ones who are willing to
           listen, learn and ask questions do a lot better than the ones in denial about it."""),
        _t("""The disciples had hard hearts too. Mark says so. But they kept coming back and asking. The ones who
           asked got answers."""),
        _t("""There is a line in Amazing Grace that everyone knows: "Was blind, but now I see." The man in John 9
           said almost the same words. I change three words when I sing it. I sing, "Am blind, and still I
           see.\""""),
        _t("""Both are true of me. I am blind. And I see more than I did when my eyes worked."""),
    ],
    "place_and_time": [],
}

THE_VEIL = {
    "slug": "the-veil", "section": "spiritual", "title": "The veil", "draft": True,
    # Reworked on 29 December 2026 on Brian's direction: Saul, blinded and then sent to open eyes (Henry's
    # reading), with Elymas the sorcerer as the second scene and Moses and the veil kept. Isaiah's Servant is
    # Jesus, not Paul: Brian asked for care.
    # Brought into line with the finished episode 20 script on 30 December 2026: the veil comes first and runs
    # through every part, most look-backs to earlier episodes and the asides about light are gone, the goads are
    # explained, the reading that the veil began to lift on the road is added and labelled as ours, and Brian's
    # words are the ones he approved for the episode that day. Still marked draft until he has read the page.
    "question": _t("""Moses came down from the mountain and put a veil over his face. Many centuries later Paul
                   wrote about a veil over the heart. Paul had once been a Pharisee named Saul, sure that he was
                   right about Jesus. Then a light on the road left him without sight for three days. What is the
                   veil, and how did it come off the man who wrote about it?"""),
    "passages": [("Exodus", 34, 29, 35), ("2 Corinthians", 3, 12, 18), ("Acts", 9, 1, 22), ("Acts", 26, 12, 18),
                 ("Acts", 13, 6, 12), ("2 Corinthians", 4, 3, 6)],
    "around": _ps(
        """The last page followed a question. Some Pharisees asked Jesus, "Are we blind too?" This page follows
        one Pharisee and one picture. The Pharisee is Saul. Most of us know him by his other name, Paul. The
        picture is a veil.""",
        """A veil is a cloth over the face. It keeps a person from seeing, or from being seen. Paul did not make
        the picture up. He took it from Moses, so this page starts with Moses.""",
        """That part of the story is long before Jesus, at Mount Sinai. Israel has come out of Egypt. Moses has
        been up on the mountain with God, and he comes down carrying the two stone tablets of the Law.""",
        """Many centuries later, Paul wrote a letter to the church at Corinth. In it he writes about people who
        hear Moses read aloud and have not turned to the Lord. He says a veil covers their hearts.""",
        """Paul had been brought up under that reading himself. He was born in Tarsus and brought up in
        Jerusalem. He says he was "educated at the feet of Gamaliel". Acts calls Gamaliel "a teacher of the law
        who was honored by all the people". Paul describes himself in those years this way: "as to the law, a
        Pharisee; as to zeal, persecuting the church; as to righteousness in the law, faultless." He knew the
        Scriptures well, and he was sure the followers of Jesus were wrong. Long afterward he told a king, "I
        too was convinced that I ought to do all I could to oppose the name of Jesus of Nazareth.\"""",
        """His story in Acts comes after the cross and the resurrection. Jesus has gone up to heaven, and the
        number of disciples in Jerusalem is growing.""",
        """We first meet Saul at a killing. A believer named Stephen was brought before the council. He told them,
        "You stiff-necked people with uncircumcised hearts and ears!" They were enraged. Then Stephen said he
        could see heaven open, and the Son of Man standing at the right hand of God. "At this they covered their
        ears", Luke says, and they rushed at him. They dragged him out of the city and stoned him. Luke adds,
        "Meanwhile the witnesses laid their garments at the feet of a young man named Saul." And then: "Saul was
        there, giving approval to Stephen's death.\"""",
        """After that, "Saul began to destroy the church." He went from house to house and put men and women in
        prison. Then he asked the high priest for letters to the synagogues in Damascus, a city far to the north.
        He meant to bring any believers he found there back to Jerusalem as prisoners.""",
        """What happened on that road is told three times in Acts. Luke tells it in chapter 9. Paul tells it
        himself in chapter 22, to a crowd in Jerusalem, and again in chapter 26, to King Agrippa. This page uses
        all three.""",
        """There is one more scene, on the island of Cyprus. By then Saul was one of the teachers in the church
        at Antioch. That church sent him out with Barnabas, and they sailed to Cyprus."""),
    "says": _ps(
        """Start with Moses. When he came down the mountain, "he was unaware that his face had become radiant
        from speaking with the LORD". The people saw his face shining, "and they were afraid to approach him".
        Moses called them back and told them everything the LORD had said. Then: "When Moses had finished
        speaking with them, he put a veil over his face." He took the veil off whenever he went in to speak with
        the LORD. He put it back on after he had come out and told the people what he had been commanded.""",
        """Now Paul's letter. He picks up that veil, and he moves it. First it is on the face of Moses. Then it
        is on the reading: "to this day the same veil remains at the reading of the old covenant". Then it is on
        the people listening: "when Moses is read, a veil covers their hearts". Then he gives the way out: "But
        whenever anyone turns to the Lord, the veil is taken away.\"""",
        """Now the man who wrote that. Saul was near Damascus. Paul says it was "About noon". A light from heaven
        flashed around him, "brighter than the sun". He fell to the ground and heard a voice say, "Saul, Saul,
        why do you persecute Me?\"""",
        """Saul asked two questions. The first was, "Who are You, Lord?" The answer was, "I am Jesus, whom you
        are persecuting". The second was, "What should I do, Lord?" The answer was, "Get up and go into
        Damascus", and then, "There you will be told all that you have been appointed to do.\"""",
        """Then Luke writes: "Saul got up from the ground, but when he opened his eyes he could not see a thing.
        So they led him by the hand into Damascus. For three days he was without sight, and he did not eat or
        drink anything." Paul gives the cause himself: "the brilliance of the light had blinded me". The men with
        him had seen the light too. They were the ones who led him.""",
        """In Damascus there was a disciple named Ananias. The Lord told him to go to a house on Straight Street
        and ask for Saul, "for he is praying". Ananias answered that he had heard about this man and "all the
        harm he has done". The Lord said, "Go!" And He said, "This man is My chosen instrument".""",
        """So Ananias went. He put his hands on the man who had come to arrest people like him, and he said,
        "Brother Saul". He said the Lord Jesus had sent him "so that you may see again and be filled with the
        Holy Spirit". Luke goes on: "At that instant, something like scales fell from Saul's eyes, and his sight
        was restored." Saul was baptized. Then, Luke says, "Saul promptly began to proclaim Jesus in the
        synagogues".""",
        """When Paul tells the story to King Agrippa, he adds what Jesus sent him to do: "I am sending you to them
        to open their eyes, so that they may turn from darkness to light and from the power of Satan to
        God".""",
        """Now Cyprus. At Paphos, Barnabas and Saul met "a Jewish sorcerer and false prophet named Bar-Jesus". His
        other name was Elymas. He was "an attendant of the proconsul, Sergius Paulus". A proconsul was a Roman
        governor. Luke calls this governor "a man of intelligence", and says he sent for the two men "because he
        wanted to hear the word of God".""",
        """Elymas "opposed them and tried to turn the proconsul from the faith". Here Luke writes, "Saul, who was
        also called Paul", and from this point on, when Luke is telling the story, he calls him Paul. Paul looked
        straight at Elymas and said, "Will you never stop perverting the straight ways of the Lord?" Then he
        said, "the hand of the Lord is against you, and for a time you will be blind and unable to see the light
        of the sun.\"""",
        """Luke says, "Immediately mist and darkness came over him, and he groped about, seeking someone to lead
        him by the hand." The governor saw it. "He believed, for he was astonished at the teaching about the
        Lord." Acts says nothing more about Elymas.""",
        """Last, back to Paul's letter. A few lines after the veil over the heart, he uses the picture once more:
        "even if our gospel is veiled, it is veiled to those who are perishing". And he names an enemy: "The god
        of this age has blinded the minds of unbelievers, so they cannot see the light of the gospel of the
        glory of Christ". He finishes the thought this way: "For God, who said, 'Let light shine out of
        darkness,' made His light shine in our hearts"."""),
    "plain": {
        "title": "The veil, one step at a time",
        "items": [
            ("What a veil is", _t(
                """A veil is a piece of cloth worn over the face. Strong's dictionary gives the Greek word Paul
                uses as a cover. That makes it a different kind of picture from the callus of the last page. A
                callus is part of the person. A veil is something laid over, and it can be lifted off. Paul does
                not make it sound harmless, though. In the same place he says, "their minds were closed".""")),
            ("Why Moses wore one", _t(
                """Exodus does not say why Moses put the veil on. It says when. He spoke to the people with his
                face uncovered, and he covered it when he had finished. Paul gives a reason in his letter. Moses
                did it, he says, "to keep the Israelites from gazing at the end of what was fading away". Paul
                says the shine on his face did not last. He calls it a "fleeting glory". Exodus does not mention
                that.""")),
            ("Paul moves the veil", _t(
                """Paul's point is not really about the face of Moses. It is about what happens when the books of
                Moses are read aloud. That happened every week. James says Moses "is read in the synagogues on
                every Sabbath". Paul says a veil lies over that reading, and then he says where it really is: "a
                veil covers their hearts". The words are read and heard, and the hearers do not find Christ in
                them. As this page reads it, Saul had been one of those hearers. He was educated, he says, "in
                strict conformity to the law of our fathers".""")),
            ("Who put it there?", _t(
                """Paul does not say who laid the veil over the reading of Moses. In one line he says only that
                "their minds were closed". Strong's dictionary gives that Greek word as to petrify. It is the
                word John used for hardened hearts on the last page. In another line there is an enemy at work:
                "The god of this age has blinded the minds of unbelievers". And when Paul speaks of his own past,
                he blames nobody else. He says, "I was formerly a blasphemer, a persecutor, and a violent man".
                Then he adds, "I had acted in ignorance and unbelief".""")),
            ("How it comes off", _t(
                """Paul's sentence is short: "whenever anyone turns to the Lord, the veil is taken away". He does
                not say the person pulls it off. And he says, "only in Christ can it be removed". Right after the
                veil he writes, "where the Spirit of the Lord is, there is freedom".""")),
            ("When did it start to come off Saul?", _t(
                """Look at the road again. A veil keeps a person from seeing. But the meeting that tells Saul who
                Jesus is, is the same meeting that leaves him unable to see. The voice says, "I am Jesus". Saul
                calls Him Lord and asks, "What should I do, Lord?" Paul's own rule was that the veil is taken
                away when anyone turns to the Lord. Acts does not use the word veil here. Paul does not say in so
                many words that his own veil came off on the road. So this is our own reading. But we think the
                road is where it began to lift. He could see nothing, and he was beginning to see.""")),
            ("The three days and the scales", _t(
                """In those three days the Lord says of Saul, "he is praying". Ananias calls him "Brother Saul"
                before the scales fall, not after. Then "something like scales fell from Saul's eyes". It is easy to take
                the scales as the moment Saul's eyes were opened in the deeper sense. Matthew Henry, quoted
                further down, takes the falling scales as a sign of that. We do not disagree. But as this page reads it, the veil
                had been lifting for three days by then. It began on the road, when he called Jesus Lord. It
                showed in the praying. The scales are where it could be seen. That is our own reading, and Acts
                does not put a moment on it.""")),
            ("Who takes it away?", _t(
                """Jesus sent Paul "to open their eyes". Does that make Paul the one who lifts the veil? Paul did
                not claim that. God "made His light shine in our hearts", he writes. He says our hearts, so he
                counts himself in. And in the same place he says, "For we do not proclaim ourselves, but Jesus
                Christ as Lord". As this page reads it, the veil is taken away,
                and Paul is not the one who takes it. He was sent to tell people where to turn.""")),
        ],
    },
    "notice": _ps(
        """Notice how little Saul is told on the road in two of the three tellings. In Luke's telling, all he hears
        about what comes next is, "you will be told what you must do". Paul's speech at Jerusalem says much the
        same. In that telling too, the errand is not given on the road. He is led by the hand into a city, and he
        waits. When Paul tells the story to Agrippa, he leaves Ananias out, and the errand comes as the words of
        Jesus on the road.""",
        """Notice who comes to him. It is one of the people he had come to arrest. Ananias has heard about this
        man, and he says so. He is told, "Go!" And his first words to Saul are "Brother Saul". Then he puts two
        things in one sentence: "so that you may see again and be filled with the Holy Spirit".""",
        """During those three days, nobody in the story calls Saul blind in the second sense, the sense this
        series follows. The Lord says "he is praying" and calls him "My chosen instrument". All of that is before
        the scales fall.""",
        """In the Berean Bible, when Paul tells the story to Agrippa, he gives a line that the other two tellings
        leave out: "It is hard for you to kick against the goads." Picture an ox pulling a plow. The farmer walks
        behind with a long stick that has a sharp point. That stick is a goad. A touch of it tells the ox which
        way to go. An ox that does not want to go kicks back at it.""",
        """Here is this page's own reading of that line. The goad comes before the kick. If Saul had been
        kicking, something had been prodding him. Acts does not say what. But Saul was there when Stephen died.
        He was there when Stephen cried out, "Lord, do not hold this sin against them." And he had dragged men
        and women out of their houses. We think those things stayed with him. Years later Paul still spoke of
        that day: "when the blood of Your witness Stephen was shed, I stood there giving my approval".""",
        """In that same telling Jesus gives Paul his errand: "I am sending you to them to open their eyes". The
        man who could not see for three days is sent to open eyes. Matthew Henry saw that connection three
        hundred years ago. His words are further down this page.""",
        """Now put Cyprus beside Damascus. Saul's companions "led him by the hand". Elymas went about "seeking
        someone to lead him by the hand". Saul was without sight for three days. Elymas was to be blind "for a
        time". The words are close. And it is Paul who tells Elymas he will be blind, a man who had once been led
        that way himself. As far as Acts tells us, it is the first miracle done through Paul.""",
        """The two stories are not the same, and the difference matters. Acts does not call Saul's blindness a
        punishment. In those three days the Lord says "he is praying" and calls him "My chosen instrument".
        Elymas's blindness is a judgment, and Paul says so: "the hand of the Lord is against you". Even there, the
        words are "for a time". And we are not told how his story ended.""",
        """One more thing about Elymas, and it is this page's own reading. He stood at the governor's side and
        "tried to turn the proconsul from the faith". He was trying to keep something between the governor and
        what Paul was saying. You could say he was holding a veil in place. Now look at what Luke says came over
        Elymas: "mist and darkness". The man who tried to keep another man covered is covered himself, for a
        time. And the governor is the one who comes to see. "He believed", Luke says."""),
    "assumes": _t("""What do these stories take for granted about a person who cannot see? That he will need
                  someone to lead him on a strange road. Saul's companions led him by the hand, and Elymas went
                  looking for someone to do the same. Saul is not treated as less of a man for it. During his
                  three days the Lord says he is praying and calls him "My chosen instrument". Ananias calls him
                  "Brother Saul" while he still cannot see. One of the two stories does use blindness as a
                  judgment. It is a judgment on one man who was working against the faith, and it is "for a
                  time". The Bible does not say that every blind person is under judgment. When the disciples
                  asked whose sin had made a man blind from birth, Jesus said, "Neither this man nor his parents
                  sinned"."""),
    "who": _t("""Count who is called blind on this page, or veiled. Paul writes of unbelievers, whose minds "the
              god of this age has blinded". He writes of people at the reading of Moses with a veil over their
              hearts. Those are people whose eyes work. Two men on this page lose their eyesight for a time, Saul
              and Elymas. During the three days when Saul could not see, the Lord called him chosen and Ananias
              called him brother. Paul does not use the word blind, in that second sense, for his earlier self. He says he acted "in
              ignorance and unbelief". Matthew Henry was willing to say it for him. As Henry reads it, Saul's
              spiritual blindness was in the years before, when he could see. His words are further down this
              page."""),
    # Brian's words, as he approved them for the episode on 30 December 2026 after reading the whole script.
    "brian": [
        _t("""After I went blind, I sat around for two years and did not do much. I had to be led around, mostly
           by the hand, because I had not learned the right way to take someone's elbow. It drove me nuts. I felt
           helpless, and I felt worthless."""),
        _t("""I did not feel much like eating or drinking either. I was just sad and depressed."""),
        _t("""Jesus did not tell Saul to go and recover. He did not tell him to go and shrink away. He told him
           to get up and go, and that he would be told what to do."""),
        _t("""I never got a direct message like that. But in time I started to feel that I still had many things
           to do."""),
        _t("""Saul did not eat or drink for three days. I think he used that time to fast and pray. I used mine
           to be sad. But I think each of us needed to be worked on before we were ready to begin our new life's
           work."""),
        _t("""A veil is supposed to keep you from seeing. I think Saul's started to come off on the day his eyes
           stopped working."""),
    ],
    "place_and_time": [],
}

SALVE_FOR_YOUR_EYES = {
    "slug": "salve-for-your-eyes", "section": "spiritual", "title": "Salve for your eyes", "draft": True,
    "question": _t("""The church at Laodicea said, "I am rich; I have grown wealthy and need nothing." Christ told
                   it that it was blind. How can God's own people be the blind ones, and not know it?"""),
    "passages": [("Isaiah", 42, 16, 20), ("Isaiah", 43, 8, 10), ("2 Peter", 1, 5, 9), ("Revelation", 3, 14, 22)],
    "around": _t("""Most of the Bible's hard words about blindness are aimed at people on the outside: the teachers
                 who opposed Jesus, the crowds who would not believe, the unbeliever under the veil. The words on
                 this page are aimed at God's own. In Isaiah the Lord is speaking to Israel, the people He calls
                 "My servant" and "My covenant partner". Peter is writing to believers, people who have "been
                 cleansed" from their past sins. And the letter to Laodicea is the last of seven letters to seven
                 churches in the Roman province of Asia, which the risen Christ told John to write down while John
                 was "on the island of Patmos" (Revelation 1:9-11). In it He has not one word of praise for the church."""),
    "says": _t("""In Isaiah 42 the Lord makes a promise first: "I will lead the blind by a way they did not know".
               Two verses later He calls out, "Listen, you deaf ones; look, you blind ones, that you may see!" And
               then He says who He means: "Who is blind but My servant, or deaf like the messenger I am sending?"
               The charge is exact: "Though seeing many things, you do not keep watch." This servant has eyes and
               uses them. He sees many things. What he does not do is watch. In the next chapter the Lord says,
               "Bring out a people who have eyes but are blind", and to these same people, in the very next
               breath, "You are My witnesses". He does not send for better ones. Peter lists seven things a
               believer is to add to his faith, one on top of another, ending in love, and says: "whoever lacks
               these traits is nearsighted to the point of blindness, having forgotten that he has been cleansed
               from his past sins." Then Laodicea. "I know your deeds; you are neither cold nor hot." The church's
               own account of itself is quoted back to it: "I am rich; I have grown wealthy and need nothing." And
               the answer: "But you do not realize that you are wretched, pitiful, poor, blind, and naked." Three
               counsels follow, one for each of the last three words. Buy from Me gold refined by fire. Buy white
               garments. Buy "salve to anoint your eyes so that you may see". Then the voice changes: "Those I
               love I rebuke and discipline." And the best known sentence in the letter: "Behold, I stand at the
               door and knock." It is said to a church, and He is on the outside of the door."""),
    "notice": _t("""The words "you do not realize" carry the whole letter. Laodicea is not rebuked for being poor
                 or blind. It is rebuked for not knowing it. Notice that every one of these passages ends in an
                 invitation. Look, "that you may see". "Make every effort". "Buy from Me". "Be earnest and repent."
                 This is the first blindness in the series that is spoken of as something a person can do
                 something about, and the One who names it is the One offering the cure. He tells people who
                 think they have plenty of money to come and buy. Now the words. Peter's word for nearsighted is
                 myopazo, said moo-ope-AD-zo. It is where the word myopia comes from, and it is found in the
                 New Testament only this once. Strong's gives its sense as to shut the eyes, to blink, to see
                 indistinctly, and the King James Bible has "cannot see afar off". So Peter is not describing
                 total blindness. He is describing a believer who sees what is close, today and what is in front
                 of him, and has lost the distance in both directions: where he came from, for he has "forgotten
                 that he has been cleansed", and where he is going. It is the one place in the New Testament where
                 a sight problem short of blindness is used as a picture. The word for salve is kollourion, said
                 kol-LOO-ree-on. It also is found only here. Strong's connects it with a word for a small cake
                 or roll, which was the shape the medicine was sold in. And in Isaiah, notice the plain statement
                 that the blind servant sees many things. His trouble is not too little light. A watchman has one
                 task, and he has stopped doing it."""),
    "assumes": _t("""Isaiah 42 is careful, and it is worth being as careful as he is. In verse 16 the blind are
                  people God promises to lead, to turn darkness into light in front of them, and never to forsake.
                  In verse 19 the blind one is a servant He rebukes. The first are people who cannot see. The
                  second can. The chapter never mixes them up, and it has nothing but kindness for the first. The
                  letter to Laodicea assumes that sore eyes can be treated with a medicine, which was true of
                  much of the eye trouble of that world and is the reason the picture worked in a town known for its medical school. It also assumes something that is true of blind people and was not true of
                  Laodicea: a person who cannot see knows it. Peter, for his part, uses nearsightedness as a
                  picture of neglect. Nearsightedness is no one's fault. What he is describing is a believer who
                  has stopped looking up from what is right in front of him."""),
    "who": _t("""Count who is called blind on this page. The servant of the LORD, His covenant partner, the
              messenger He is sending. A people who have eyes. A believer who has stopped adding to his faith. A
              whole church, rich and comfortable and sure of itself. For the first time in this series the word
              falls on people who belong to God, and in Laodicea's case on Christians. It still does not fall on
              one person who cannot see. The blind people who appear on this page are in Isaiah 42:16, and what
              is said of them is this: "I will not forsake them.\""""),
    "brian": [],
    "place_and_time": [],
}

EYES_OPENED = {
    "slug": "eyes-opened", "section": "spiritual", "title": "Eyes opened", "draft": True,
    "question": _t("""If the blindness the Bible speaks of most is not in the eyes, what opens it? And what does it
                   mean to walk by faith, not by sight?"""),
    "passages": [("Isaiah", 35, 3, 6), ("Isaiah", 42, 6, 7), ("Luke", 4, 16, 21), ("Luke", 24, 13, 35),
                 ("Luke", 24, 44, 45), ("Ephesians", 1, 17, 18), ("2 Corinthians", 5, 6, 7),
                 ("1 Corinthians", 13, 12, 12), ("Revelation", 22, 3, 5)],
    "around": _t("""Isaiah, who was sent to close the eyes of his own generation, is also the prophet who says most
                 often that eyes will be opened. Jesus began His public work with one of those promises. In the
                 synagogue at Nazareth, where He had grown up, He stood to read, was handed the scroll of Isaiah,
                 and read aloud that He had been sent to proclaim "recovery of sight to the blind". The longest
                 story on this page comes at the other end of the Gospel, on the day He rose. Two of His
                 followers are leaving Jerusalem that afternoon for a village called Emmaus, "about seven miles"
                 away. They have heard the women's report that the tomb is empty. They are walking away from it.
                 After that come three sentences of Paul, written to churches years later, and last a few lines
                 from the final page of the Bible."""),
    "says": _t("""Isaiah 35 says, "Then the eyes of the blind will be opened and the ears of the deaf unstopped."
               Isaiah 42 says the Servant of the LORD will be "a light to the nations, to open the eyes of the
               blind". At Nazareth Jesus read His text, rolled up the scroll, sat down with every eye in the room
               fixed on Him, and said, "Today this Scripture is fulfilled in your hearing." On the road to Emmaus
               "Jesus Himself came up and walked along with them. But their eyes were kept from recognizing Him."
               They could see Him. They talked with Him for miles. They told Him the whole story and got every
               fact right, down to the empty tomb, and ended, "But Him they did not see." He did not say, look at
               Me. He said, "O foolish ones, and slow of heart to believe all that the prophets have spoken!"
               And "beginning with Moses and all the Prophets, He explained to them what was written in all the
               Scriptures about Himself." At the village they pressed Him to stay. At the table "He took bread,
               spoke a blessing and broke it, and gave it to them. Then their eyes were opened and they recognized
               Jesus". In the same breath Luke adds, "and He disappeared from their sight." The moment they knew
               Him was the moment they could no longer see Him, and it did not trouble them at all. "They got up
               that very hour" and went back the whole way to Jerusalem. What they remembered was the road:
               "Were not our hearts burning within us as He spoke with us on the road and opened the Scriptures
               to us?" That night, with the others, "He opened their minds to understand the Scriptures." Paul
               prays for the Christians at Ephesus, who believe already, "that the eyes of your heart may be
               enlightened". He tells the Corinthians, "we walk by faith, not by sight", and "Now we see but a dim
               reflection as in a mirror; then we shall see face to face." And the last chapter of the Bible
               says of God's servants, "They will see His face". There will be no night there, and "they will have
               no need for the light of a lamp or of the sun"."""),
    "notice": _t("""Luke uses one Greek verb three times in his last chapter. It is dianoigo, said dee-an-OY-go,
                 and Strong's gives it as to open thoroughly. Their eyes were opened. He opened the Scriptures. He
                 opened their minds. It is the same word each time. And notice the order. The Scriptures were
                 opened first, out on the road, while their eyes were still held. The word for "kept" is krateo,
                 to hold fast. They heard for seven miles before they saw for a moment. Hearing came before
                 seeing, as it did for the shepherds in the first study of this series. At Nazareth Jesus says the
                 same thing in a few words: the promise of sight is "fulfilled in your hearing". There is
                 something to notice in what He read there too. Our Isaiah 61:1 does not have the words "recovery
                 of sight to the blind". It ends with "freedom to the prisoners". The Hebrew behind that is a
                 single unusual word for an opening, and it is built on paqach, said paw-KAKH, the verb Isaiah
                 uses for opening blind eyes. Opening a prison and opening eyes were one thought to him, and he
                 puts them side by side in chapter 42 as well. The promise itself is meant both ways. When John
                 the Baptist sent to ask whether Jesus was the One, Jesus first "gave sight to many who were
                 blind" and then sent back the answer, "The blind receive sight" (Luke 7:21-22). Those were real
                 eyes. Last, the words this site is named for. "Sight" in 2 Corinthians 5:7 is eidos, which
                 Strong's gives as a view, a form: the thing that is seen. Paul is not praising blindness, and he
                 is not running down eyesight. He is saying what a believer goes by for now, while "away from the
                 Lord", and it is not what is in view. In the next letter over he says how long that lasts:
                 "then we shall see face to face." The series began with people walking in darkness who saw a
                 great light. The Bible ends in a city with no night and no lamp."""),
    "assumes": _t("""Here, at last, the word falls on people who cannot see and means them. The promise of Isaiah
                  35 assumes that blindness is something God intends to undo, and Jesus treated it that way with
                  His own hands. The rest of the page assumes something about everyone else. "We walk by faith,
                  not by sight" is written to people with working eyes, and it tells them that for the present
                  they are going by a word they have heard and a Guide they trust, and not by what they can see
                  ahead. In that one respect the Bible puts every believer where a blind traveler stands. It is
                  not said as an insult or as a hardship to be pitied. Paul says it in the same sentence as "we
                  are always confident"."""),
    "who": _t("""The last count. Nobody on this page is called blind as a rebuke. Cleopas and his friend are
              called "foolish" and "slow of heart", and their eyes are held, not blamed. The blind of Isaiah 35 are
              people who cannot see, and what they are given is a promise. Now add up the series. The first study had a king and his scholars, who knew
              where the light was and did not go. After them, the people the Bible calls blind in these studies are
              the scribes and Pharisees, the watchmen of Israel, the crowds who watched the signs, Saul with his eyes
              wide open, the unbeliever under the veil, the Lord's own servant, and a rich church. Every one of
              them could see. The people in these same pages who could not see are a man born blind, Saul in
              Damascus, and the blind of Isaiah's promises. Not one of them is rebuked for it. They are the ones
              who are found, led by the hand, called brother, and promised."""),
    "brian": [],
    "place_and_time": [],
}

PAGES = [BLIND_GUIDES, ARE_WE_BLIND_TOO, THE_VEIL, SALVE_FOR_YOUR_EYES, EYES_OPENED]


# ---- the place and the time, and the old books. Every phrase in double quotation marks below is in one of the
# shelf files named in "files" (data/raw/shelf), or in the Berean Standard Bible; tests/test_site.py checks each.
HENRY = "Matthew Henry, Commentary on the Whole Bible (1706-1721)"
EDER = "Edersheim, The Life and Times of Jesus the Messiah (1883)"
SKETCHES = "Edersheim, Sketches of Jewish Social Life in the Days of Christ (1876)"
SMITH = "Smith's Bible Dictionary (1884 edition)"
EASTON = "Easton's Bible Dictionary (1897)"
ISBE = "The International Standard Bible Encyclopedia (1915)"
RAMSAY = "W. M. Ramsay, The Letters to the Seven Churches of Asia (1904)"
DELITZSCH = "Franz Delitzsch, Biblical Commentary on the Prophecies of Isaiah (1884 edition)"
AUG = "Augustine, Homilies on the Gospel of John (translated 1873)"
H1, H4, H5, H6 = ("matthew_henry_vol1_genesis_to_deuteronomy.txt", "matthew_henry_vol4.txt",
                  "matthew_henry_vol5_matthew_to_john.txt", "matthew_henry_vol6.txt")
ED, SK = "edersheim_life_and_times.txt", "edersheim_sketches.txt"
SM, EA, RA = "smiths_bible_dictionary.txt", "easton_ebd.txt", "ramsay_seven_churches_1904.txt"
D1, D2 = "delitzsch_isaiah_vol1_1884.txt", "delitzsch_isaiah_vol2_1884.txt"
AU, CONF = "augustine_john_npnf107.txt", "augustine_confessions_pg3296.txt"
JA, JW = "josephus_antiquities_pg2848.txt", "josephus_wars_pg2850.txt"


def _pt(text: str, source: str, *files: str) -> dict:
    return {"text": _t(text), "source": source, "files": list(files)}


BLIND_GUIDES["place_and_time"] = [
    _pt("""Where was this? Matthew says the boat landed at Gennesaret. Smith's dictionary describes it as a "fertile
        crescent-shaped plain on the western shore of the lake", beginning "two or three miles south of
        Capernaum". Easton says the country was divided into three provinces, Judea, Samaria and Galilee, and
        that Galilee "comprehended the whole northern section of the country". The Gospels do not name the spot where the complaint was made. Edersheim's suggestion is that the Pharisees
        met Jesus on the road from the plain to Capernaum, and that He finished explaining in the house there.
        Wherever it was, the men with the complaint had come from the capital in the south to the lakeside in the
        far north.""",
        f"{SMITH}, entry \"Gennesaret\"; {EASTON}, entry \"Galilee\"; {EDER}, Book III, chapter XXXI.", SM, EA, ED),
    _pt("""In Matthew and Mark the complaint about unwashed hands follows soon after Jesus fed five thousand people.
        Mark says the Pharisees had seen some of the disciples eating with unwashed hands. Edersheim thought they
        also had the great meal in mind: "So this was all which these Pharisees and Scribes could see in the miracle of
        Christ's feeding the Multitude - that it had not been done according to Law!" The washing was a rite.
        Water was poured over both hands, and the hands were held up so that it ran down to the wrist. It was openly admitted, he says, to be "not a Law of Moses, but a tradition of the elders". And Edersheim says that
        in the days of Jesus the rule was \"quite new\".""", f"{EDER}, Book III, chapter XXXI.", ED),
    _pt("""How far did people trust these men? Josephus, the Jewish historian of that century, says "the Pharisees
        have the multitude on their side". Edersheim, drawing on the rabbis' own writings, says: "Each Scribe
        outweighed all the common people, who must accordingly pay him every honour." That is the weight behind the disciples' question.""",
        f"Josephus, The Antiquities of the Jews (Whiston's translation, 1737), Book XIII, chapter 10; {EDER}, "
        "Book I, chapter VIII.", JA, ED),
    _pt("""Mark's account gives the word the Pharisees used for the gift: Corban. The old books differ on the
        details of how the vow worked. Smith's dictionary gives the result: "A person might thus exempt himself
        from any inconvenient obligation under plea of corban." A man could say one word, and his father and
        mother could get nothing from him.""",
        f"{SMITH}, entry \"Corban\"; see also {EASTON}, entry \"Corban\", and {EDER}, Book III, chapter XXXI.", SM),
    _pt("""Jesus did not invent the small things He named. Easton's dictionary says that mint was a garden herb,
        and that tithing it kept the Law of Moses. Of the gnat it says: "The custom of filtering wine for this
        purpose was common among the Jews." And Edersheim tells us what made a man a Pharisee in the first place.
        The members were "bound by these two vows", he says: one about tithing and one about staying clean. Both of them come up in Matthew 23: the tithe of mint, and the cleaning of the cup.""",
        f"{EASTON}, entries \"Mint\" and \"Gnat\"; {SKETCHES}, chapter 14.", EA, SK),
    _pt("""Matthew Henry answered this page's question in one sentence, at the place where Jesus calls them
        hypocrites: "The eye of man can perceive open profaneness, but it is only the eye of Christ that can
        discern hypocrisy". On the words Blind Pharisee he wrote: "They thought themselves the seers of the land,
        but (John ix. 39) Christ calls them blind." And he said what kind of blindness it was: "Self-ignorance is
        the most shameful and hurtful ignorance".""", f"{HENRY}, on Matthew 15 and Matthew 23.", H5),
    _pt("""Not every Pharisee was a blind guide, and the old books say so. Smith's dictionary says there were "many
        individuals among them who were upright and pure", and among them it names Nicodemus, Gamaliel and Paul. Matthew Henry says they could have been cured if they had admitted it, and that they would not hear of it: "Though they were blind, if
        they had owned it, and come to Christ for eye-salve, they might have seen".""",
        f"{SMITH}, entry \"Pharisees\"; {HENRY}, on Matthew 15.", SM, H5),
]

ARE_WE_BLIND_TOO["place_and_time"] = [
    _pt("""Isaiah dates his vision by the death of a king. Delitzsch, writing in the 1800s, says "Uzziah reigned
        fifty-two years" and puts his death in 758 B.C. John's Gospel says whose glory Isaiah saw that day, and
        Delitzsch remarks on it: "John, in his Gospel, is bold enough to say that it was Jesus whose glory Isaiah
        saw". Matthew Henry counted how often the New Testament comes back to the words Isaiah was given: "These
        verses are quoted in part, or referred to, six times, in the New Testament". He does not list the six.
        Five are plain: Matthew 13, Mark 4, Luke 8, John 12 and Acts 28.""",
        f"{DELITZSCH}, volume 1, on Isaiah 6:1; {HENRY}, on Isaiah 6.", D1, H4),
    _pt("""Delitzsch translates the order given to Isaiah very plainly: "Make ye the heart of this people greasy,
        and their ears heavy, and their eyes sticky". The last verb, he says, means "to smear thickly, or paste
        over". It is the picture of eyes that are stuck shut in the morning, "firmly closed by the hardening of
        the adhesive substance secreted in the night". And he feels how hard the errand was. A seraph had just
        touched Isaiah's own lips with a burning coal and taken his guilt away. Now, Delitzsch writes, he was sent
        "that he as prophet might not absolve, but harden his people by his word".""",
        f"{DELITZSCH}, volume 1, on Isaiah 6:9-10.", D1),
    _pt("""Why did Jesus turn to teaching the crowds in parables that day? Edersheim says of that day beside the lake: "It appears,
        therefore, to have been the first time that this mode of popular teaching was adopted by him." Before
        that, he says, "All his former teaching had been plain". What had changed was the people listening: "The
        hearers had now ranged themselves into two parties." He could not accept that Jesus told stories in order
        to hide what might have saved people: "it seems impossible to believe, that Jesus had adopted a special
        mode of teaching for the purpose of concealing the truth". He grants that hardening was the effect. The cause, he says, was already in the hearers, and so "their own hardening merged into the judgment of hardening". Edersheim does not rest this on the clash in Matthew 12. He holds that the lake parables came before the enmity of the Pharisees was "fully developed".""",
        f"{EDER}, Book III, chapter XXIII.", ED),
    _pt("""Matthew Henry has a sentence for it: "A parable is a shell that keeps good fruit for the
        diligent, but keeps it from the slothful." Smith's dictionary says the same at more length. Of parables
        it says, "They withdraw the light from those who love darkness." But also: "They leave something even with
        the careless which may be interpreted and understood afterward." And of those who want the truth it says,
        "These ask the meaning of the parable, and will not rest until the teacher has explained it." On the path
        in the story of the sower, Henry notes that farmers had footpaths through their fields, "and the seed
        that fell on them never entered".""",
        f"{HENRY}, on Matthew 13; {SMITH}, entry \"Parable\".", H5, SM),
    _pt("""Matthew Henry did not soften what Jesus said to the twelve in the boat. He calls it a reproof "given
        with some warmth", and he fills out the question about their hearts in his own words: hardened "so as
        that nothing will make any impression upon them". He adds that they did remember the baskets when they
        were asked, "and could tell" the numbers.""",
        f"{HENRY}, on Mark 8.", H5),
    _pt(""""For this reason they were unable to believe." Augustine preached on that sentence more than three hundred years after John wrote it, and he did not pretend it was easy. His first answer was short: "But if I am
        asked why they could not, I reply at once, because they would not". His second was about what it means
        for God to blind anyone: "For God thus blinds and hardens, simply by letting alone and withdrawing His
        aid". But why one person is left and another is helped, he would not try to say. "This is too high for my stature, and too strong for my strength", he said, and
        "God forbid that I should not be still more ready to learn than to teach.\"""",
        f"{AUG}, Tractate LIII.", AU),
    _pt("""Matthew Henry began the same way: "This is a hard saying, who can explain it?" On Isaiah 6 he gives an
        answer in two steps: "those that were wilfully blind should be judicially blinded". First they would not
        see. Then they could not. On Matthew 13 he says it is just for God to deny His grace "to those who have
        long and often refused the proposals of it", and he points to Egypt: "Pharaoh, for a good while, hardened
        his own heart". But the old books also notice that the sentence in Isaiah falls on a nation and not on
        any one person. Delitzsch says it "did not preclude the possibility of the salvation of individuals".
        Henry says the remnant in the chapter's last verse was enough to keep "a door of hope open to particular persons; for each one might say, Why may not I be
        of that remnant?" In today's words: why couldn't I be one of those?""",
        f"{HENRY}, on John 12, Isaiah 6 and Matthew 13; {DELITZSCH}, volume 1, on Isaiah 6:10.", H5, H4, D1),
    _pt("""The man born blind paid for his answers. John says, "they threw him out". Edersheim describes what a ban
        from the synagogue could mean. In one form, "as if he were a leper, people would keep at a distance
        of four cubits from him". In the final and heaviest form: "Henceforth he was like one dead." None of the old books says outright which kind was laid on this man. Augustine had already said it in six words, when he came to the parents' fear: "They cast out, but Christ received." And Edersheim noticed what happened the first time the man saw Jesus: "the first time he
        saw his Deliverer, it was to worship Him".""",
        f"{EDER}, Book IV, chapter IX; {AUG}, Tractate XLIV.", ED, AU),
    _pt("""Edersheim draws the line that this page turns on. Of the Pharisees he says: "It was not the calamity of
        blindness; but it was a blindness in which they were guilty, and for which they were responsible".
        Matthew Henry wrote out their question as they might have said it: "What we? The rabbin, the doctors, the
        learned in the laws, the graduates in the schools, are we blind too?" Then he gave his own verdict: "as
        those are most blind who will not see, so their blindness is most dangerous who fancy they do see. No
        patients are so hardly managed as those in a frenzy who say that they are well, and nothing ails them."
        Augustine had used the same picture about thirteen hundred years before him. They would not go to the
        physician, so they stayed as they were: "ye seek not the physician, ye remain in your blindness".""",
        f"{EDER}, Book IV, chapter IX; {HENRY}, on John 9; {AUG}, Tractate XLIV.", ED, H5, AU),
]

THE_VEIL["place_and_time"] = [
    _pt("""Where is this? Stand at Jerusalem and face north, with north at twelve o'clock. Damascus is ahead of you
        and a little to the right, at about one o'clock. Easton calls it "a long journey of about 130 miles,
        which would occupy perhaps six days". The Sea of Galilee is a little more than halfway there. Beyond it
        stands Mount Hermon. Easton says of that mountain, "It marks the north boundary of Palestine". Damascus
        is past it, in Syria. Smith's dictionary says the city lies "in a plain of vast size and of extreme
        fertility", "on the edge of the desert". So Saul was leaving the country to make his arrests. Acts does
        not name the road he took or the exact spot, and it does not say whether the party rode or walked. Luke
        says only that Saul "drew near to Damascus". The clock direction and the halfway point are worked out
        from the map, in a straight line.""",
        f"{EASTON}, entries \"Paul\" and \"Hermon\"; {SMITH}, entry \"Damascus\"; Acts 9:3.", EA, SM),
    _pt("""Acts speaks of "the synagogues in Damascus", so there was more than one. Josephus tells of a massacre there during the Jewish war, in which the Jews killed were "in number ten thousand". Ananias was sent to a house on Straight Street. Easton describes that street as "a long broad street, running from east to west, about a mile in length". Smith's dictionary is careful about the houses shown to visitors: "little confidence can be placed in
        any of these traditions".""",
        f"{EASTON}, entry \"Street\"; Josephus, The Wars of the Jews (Whiston's translation, "
        f"1737), Book II, chapter 20; {SMITH}, entry \"Damascus\".", EA, JW, SM),
    _pt("""Saul's teacher was one of the most respected men in Jerusalem. Smith's dictionary says he "is generally identified with the very celebrated Jewish doctor Gamaliel, grandson of Hillel". Doctor here means a teacher of the Law. Easton thinks Saul was sent to Jerusalem to study "when about thirteen years of age probably". Smith's sees the irony: "He who was to resist so stoutly the usurpations
        of the law had for his teacher one of the most eminent of all the doctors of the law." Whatever kept Saul
        from seeing who Jesus was, it was not a lack of schooling.""",
        f"{SMITH}, entries \"Gamaliel\" and \"Paul\"; {EASTON}, entry \"Paul\".", SM, EA),
    _pt("""Paul says the veil lies over the reading of Moses, and that reading went on every week. James says so at
        the council in Jerusalem: Moses "is read in the synagogues on every Sabbath" (Acts 15:21). Edersheim adds
        the detail: "every Sabbath at least seven persons were called up to read", each a few verses, with an
        interpreter beside the reader to put the Hebrew into the language people spoke. He also says that the scrolls were kept in an ark, in the innermost part of the synagogue, and that a veil hung before it in imitation of the one in the Temple. About practices like these he gives a caution: "it is impossible to determine what was the exact custom at the time of our Lord". He does not connect that veil with Paul's words. This page only notes that it was there.""",
        f"{SKETCHES}, chapters 16 and 17.", SK),
    _pt("""When did Moses wear the veil? The King James Bible reads as if he wore it while he spoke to the people.
        Easton corrects that: "When Moses spoke to them he was without the veil; only when he ceased speaking he
        put on the veil". The Berean reads the same way: "When Moses had finished speaking with them, he put a
        veil over his face." So the people saw the shining face while the words were being given, and the veil
        came afterwards. That fits what Paul says it was for: "to keep the Israelites from gazing at the end of
        what was fading away".""", f"{EASTON}, entry \"Veil\".", EA),
    _pt("""Matthew Henry said outright what Paul never quite says of himself. "Paul, being a Pharisee, was proud of
        his spiritual eyesight." He goes straight to the question from our last page: "The Pharisees said, Are we
        blind also?" Then he gives his reading of the three days: "Now Paul was thus struck with bodily blindness
        to make him sensible of his spiritual blindness". Sensible here means aware. That is Henry's reading.
        Acts gives the cause, which was the light. It does not give a purpose.""",
        f"{HENRY}, on Acts 22.", H6),
    _pt("""Henry noticed how it was done. Sinners who are being brought to see their sin, he says, are struck blind as Paul was, "not by darkness, but by light". He is not of one mind about the cause, though. Writing on Acts 9 he says, "It was not so much this glaring light", but "a sight of Christ, whom the rest saw not". Paul's own words are that the light blinded him. And he tied the scales to the work Paul was given. Opening eyes was "what Saul was sent
        among the Gentiles to do, by the preaching of the gospel, and therefore must first experience it in
        himself".""", f"{HENRY}, on Acts 9 and Acts 22.", H6),
    _pt("""On being led by the hand, Henry saw a man whose plans had been turned upside down. Saul had meant to
        lead prisoners back to Jerusalem, and now he "was himself led a prisoner and a captive to Christ into
        Damascus". But Henry did not think he was left alone in those three days. "Though Saul was sadly mortified
        when he lay three days blind, yet he was not abandoned." By mortified he means crushed in spirit. He pictures Saul in those days as "suffering God's terrors for his sins". And of Saul's question, What shall I do, Henry says, "never did Christ leave any that were brought
        to that".""", f"{HENRY}, on Acts 9.", H6),
    _pt("""The Lord says of Saul, "he is praying". Matthew Henry stops on that. Saul was a Pharisee, and Henry
        supposes he had made long prayers like the rest of them. But Henry says, "then he said his prayers, now
        he prayed them". And he takes the praying as proof: "There is no question, saith Christ, but he is a true
        convert, for behold he prayeth." That is before the scales fall. Of the cure and the falling scales, Henry says, "This signified the recovering of him", and first of all "From the darkness of his unconverted state". Henry
        does not use the word veil in either place. Joining his words to the veil is this page's own step.""",
        f"{HENRY}, on Acts 9.", H6),
    _pt("""What did the saying about the goads mean? Easton says it "was proverbial for unavailing resistance to
        superior power". In plain words, it was a proverb for fighting something too strong for you. Matthew
        Henry says that kicking like that "will be of fatal consequence to him that does it". And he says who
        does it: "Those kick at the goad that stifle and smother the convictions of conscience". That is close to
        this page's reading that something had been prodding Saul before that day. The King James Bible, which
        Henry and Easton read, has the line in Acts 9 as well. The Berean has it only where Paul speaks to
        Agrippa, in Acts 26.""",
        f"{EASTON}, entry \"Goad\"; {HENRY}, on Acts 9.", EA, H6),
    _pt("""A. T. Robertson, writing in 1915, read Paul's later letter straight back into the Damascus road: "The
        god of this world could blind him no longer." He was moved by what came next: "There is infinite pathos in
        the picture of the blind Saul led by the hand". Augustine needed one sentence for the whole event: "That
        voice from heaven prostrated the persecutor, and raised up the preacher; killed Saul, and quickened
        Paul.\"""",
        f"{ISBE}, article \"Paul, the Apostle\"; Augustine, Homilies on the First Epistle of John, Homily VIII "
        "(printed with his Homilies on the Gospel of John).", "isbe_1915_vol4.txt", AU),
    _pt("""Were there real scales? Luke says "something like scales". The 1915 encyclopedia says there is nothing
        in the text which "compels us to think of literal scales", and the writer of its article on blindness thought Paul's blindness "was doubtless a temporary paralysis of the retinal cells from the bright light". Luke says "his sight was restored". Whether any weakness stayed with him afterward, the Bible does not say. Some have thought that his thorn in the flesh was poor sight. Easton lists several views, and says of this one: "With a great amount of probability, it has been alleged that his malady was defect of sight, consequent on the dazzling light which shone around him at his conversion". The encyclopedia's writer on blindness thought it probable: "It probably left behind a weakness of the eyes". Matthew Henry, nearly two centuries earlier, makes no such link. The Bible leaves it open.""",
        f"{ISBE}, articles \"Scales\" and \"Blindness\"; {EASTON}, entry \"Thorn in the flesh\"; {HENRY}, on "
        "Galatians 4 and 6.", "isbe_1915_vol4.txt", "isbe_1915_vol1.txt", EA, H6),
    _pt("""What is the veil? Augustine: "By the veil he means the covering over of prophecy, so that it was not
        understood." Matthew Henry, writing on Exodus, said the old ceremonies had much of Christ in them under a veil: "beauty veiled, gold in the mine, a pearl in the shell". And when a person turns to
        God, Henry says, "the veil of ignorance is taken away; the blindness of the mind, and the hardness of the
        heart, are cured". Why does he put blindness and hardness together? The King James Bible he was reading does. The Greek word in 2 Corinthians 3:14 and Romans 11:7 comes from turning to stone, and Ephesians 4:18 has a noun made from it. The King James translators gave them as blinded and blindness. Henry: "Blindness and hardness are expressive of
        the same senselessness and stupidity of spirit.\"""",
        f"{AUG}, Tractate IX; {HENRY}, on Exodus 34, 2 Corinthians 3 and Romans 11.", AU, H1, H6),
    _pt("""What was a sorcerer in those days? Luke's Greek word for Elymas is magos. Strong's dictionary gives
        it as a Magian, an Eastern man of learning, and from that a magician. The King James Bible puts the word
        into English two ways: sorcerer for Elymas, and wise man for the Magi who came to Bethlehem. The 1915
        encyclopedia says the word first belonged to the priests of the Persians, and that "the title
        degenerated" when lesser men took it for themselves. Easton says the name Elymas is from an Arabic word
        meaning wise. Men like him were common. "Superstition was extremely prevalent", the encyclopedia says,
        and wonder-workers "of all kinds, whether imposters or honest exponents of some new faith, found their task easy through the credulity of the public". The encyclopedia is fair to such men. Many of them, it says, "were the scientists of their day", and "not merely pretenders or conjurers". It describes the governor
        as "interested in the thought and magic of his times", and says that is why there was such a man on his
        staff. Smith's dictionary says that across the Roman empire "imposture was rampant", and it speaks of
        "the lucrative trade of such men as Simon Magus". Lucrative means it paid well.""",
        f"Strong's Greek Dictionary (1890), entry 3097; {ISBE}, article \"Bar-Jesus\"; {EASTON}, entry "
        f"\"Bar-jesus\"; {SMITH}, entry \"Divination\".", "isbe_1915_vol1.txt", EA, SM, "strongs-greek-dictionary.js"),
    _pt("""Elymas was a Jew, and the Law of Moses forbade what he did. Deuteronomy says, "Let no one be found
        among you" who "practices sorcery". Matthew Henry describes him as "a conjurer", a man who "took on him
        to tell people their fortune". He does not think the governor had sent for him. He writes that Elymas
        "thrust himself upon him", and he has no doubt it was to get money out of him. Then Henry reaches back to Moses. Elymas stood
        against Barnabas and Saul, he says, "as the magicians of Egypt, in Pharaoh's court, withstood Moses and
        Aaron". Paul used the same comparison in a letter, about other men: "Just as Jannes and Jambres opposed
        Moses, so also these men oppose the truth." Those two names are not in Exodus. Paul gives them without
        explaining who they were, and Henry takes them to be Pharaoh's magicians.""",
        f"Deuteronomy 18:10; {HENRY}, on Acts 13 and 2 Timothy 3; 2 Timothy 3:8.", H6),
    _pt("""Was the punishment too hard? Henry weighs it both ways. "It was a suitable punishment", he says,
        because of what Elymas had been doing: "he shut his eyes, the eyes of his mind, against the light of the
        gospel", and "he sought to blind the deputy". Deputy is the King James word for the governor. Then Henry
        turns it over: "Yet it was a moderate punishment". He gives two reasons. Elymas "was only struck blind, when he might most justly have been struck dead". And "it was only for a season". He
        thinks the man's sight was to be given back "to try if he will be led to repentance either by the judgments of God or by his mercies". He also calls it a foretaste of "a much sorer punishment if he repent not". Luke's words are close to the ones he had used of Saul at Damascus.
        Elymas went "seeking someone to lead him by the hand".""",
        f"{HENRY}, on Acts 13; Acts 13:11.", H6),
    _pt("""Whose light is it? Later in the same chapter of Acts, Paul and Barnabas quote Isaiah about their own
        orders: "I have made you a light for the Gentiles". Matthew Henry takes those words as spoken first to
        the Messiah. He writes, "Wherever Christ is designed to be salvation, he is set up to be a light; he
        enlightens the understanding, and so saves the soul." And on Acts 9 Henry writes, "Christ's commission is to open the blind eyes". So, as this page reads it, when Jesus sends Paul to open eyes, Paul goes as a messenger carrying someone else's light.""",
        f"Acts 13:47, quoting Isaiah 49:6; {HENRY}, on Acts 13 and Acts 9.", H6),
]

SALVE_FOR_YOUR_EYES["place_and_time"] = [
    _pt("""Laodicea stood inland from Ephesus, in the valley of the river Lycus. Two other churches were close by,
        and Ramsay gives the distances: "Hierapolis being about six miles north, and Colossae eleven miles east,
        from Laodicea". Laodicea and Hierapolis, he says, "are in full view of one another on opposite sides of
        the glen". Paul's letter to Colossae, written years before, names all three (Colossians 4:13-16). Ramsay
        also worked out the road a messenger from Patmos would take with the seven letters: landing at Ephesus,
        north to Smyrna and Pergamum, then round by Thyatira, Sardis and Philadelphia "and Laodicea, and so back
        to Ephesus". Laodicea was the last stop. Of the seven cities, Ramsay wrote in 1904, "two only are at the
        present day absolutely deserted and uninhabited, Sardis and Laodicea".""",
        f"{RAMSAY}, chapters 14, 15 and 31.", RA),
    _pt("""It was a rich town, and Ramsay says what it was rich from. It was a banking town: "Cicero brought with
        him in 51 B.C. orders to be cashed in Laodicea, as the city of banking and exchange." It was a clothing
        town. The valley produced "a valuable sort of wool, soft in texture and glossy black in colour". And it
        had a school of medicine, with the names of its chief physicians stamped on the town's coins. Now put
        those three beside the three things Christ tells the church to buy from Him: gold, white garments, and
        salve for the eyes. Ramsay does: "in its own gold it would find its wealth, in its own manufactures it
        would make its garments, in its own famous medical school it would seek its cure; it did not feel its
        need, but was content with what it had.\"""", f"{RAMSAY}, chapters 4 and 29.", RA),
    _pt("""Ramsay hears the town itself in the church's boast. In A.D. 60 a great earthquake struck. Rome usually
        sent money after such a disaster. Laodicea, Ramsay says, recovered "without any of that help which the
        Imperial government was generally ready to bestow". So when the church says, in his wording of the verse,
        "I have grown rich, and have need of nothing", it is saying what the town had already said. Ramsay's
        verdict follows: "It has never seen its real condition: it is poor and blind and naked.\"""",
        f"{RAMSAY}, chapter 30.", RA),
    _pt("""What was the salve? Ramsay says the usual word gives the wrong idea: "It was not an ointment, but a
        kollyrium, which had the form of small cylinders compounded of various ingredients, including some
        mineral elements". The little cylinder was ground to powder and smeared on the eye. The physician Galen
        describes an eye medicine made from what he calls the Phrygian stone, and Aristotle speaks of Phrygian
        powder. Laodicea was the great medical town of Phrygia, and Ramsay concludes: "There can be no doubt that
        this Phrygian powder came through Laodicea into general use among the Greeks." That last step is his own.
        He is careful to say that the only medicine the ancient writers call Laodicean by name was an ointment
        for the ears. Levy's book on blindness adds why such medicines mattered so much. The ancient world had no
        spectacles: "That the ancients had no knowledge of glasses for assisting impaired sight, we may conclude
        from their universal silence on this matter".""",
        f"{RAMSAY}, chapters 29 and 30; W. Hanks Levy, Blindness and the Blind (1872), appendix.", RA,
        "levy_blindness_and_the_blind_1872.txt"),
    _pt("""Then Ramsay turns the town's pride round. "The Laodicean Church must also learn that it is blind, but
        yet not incurably blind." Its own doctors cannot help: "the physicians of its famous medical school can do
        nothing for it". Matthew Henry, two hundred years earlier and knowing nothing of the eye powder, saw the
        same thing in the words alone: "they were blind, and yet they thought they saw". They were being told the
        truth, he says, "by one who knew them better than they knew themselves".""",
        f"{RAMSAY}, chapter 30; {HENRY}, on Revelation 3.", RA, H6),
    _pt("""How can the Lord's own servant be the blind one? Delitzsch answers that in Isaiah 42 the same blind
        people are both pitied and blamed. They are "the blind whom Jehovah will lead into the light of liberty",
        and yet "it is their own fault that they do not see". Matthew Henry says why it is worse in them than in
        anyone else: "Blindness and deafness in spiritual things are worse in those that profess themselves to be
        God's servants and messengers than in others." And he describes it in words that fit Peter's nearsighted
        believer just as well: "they perish, not through ignorance, but mere carelessness". The two men part
        company at Isaiah 43:8. Delitzsch takes the blind people who have eyes to be Israel, called into court as
        God's witnesses, and this page follows him. Henry takes them to be the idol-worshiping nations.""",
        f"{DELITZSCH}, volume 2, on Isaiah 42:18-19 and 43:8; {HENRY}, on Isaiah 42 and 43.", D2, H4),
    _pt("""Matthew Henry read Peter's nearsighted man closely. He can see what is near: "This present evil world he
        can see, and dotes upon, but has no discerning at all of the world to come". And the fault runs both ways.
        Such people, Henry says, "are as unable to look backward as forward". They have forgotten where they were
        brought from, and they cannot make out where they are going.""", f"{HENRY}, on 2 Peter 1.", H6),
    _pt("""Is "I stand at the door and knock" said to Laodicea? Readers have differed. Matthew Henry takes the
        closing verses as "great and gracious encouragement to this sinful people". Ramsay thought the letter to
        Laodicea ends at the salve, and that the words about love, the door and the throne close all seven
        letters together. After so sharp a rebuke, he says, "it seems hardly consistent" to rank Laodicea among
        those whom Christ says He loves. This page reads the verses as Henry did: the rebuke and the knock are
        for the same people.""", f"{HENRY}, on Revelation 3; {RAMSAY}, chapter 31.", H6, RA),
    _pt("""Long before anyone studied the ruins of Laodicea, Augustine had used the picture in a sentence about
        Christmas. Preaching on the Word made flesh, he said of Christ: "by His very nativity he made an eye-salve
        to cleanse the eyes of our heart, and to enable us to see His majesty by means of His humility". He was
        speaking on John 1:14 and not on Revelation. But it joins this page to the first study in the series. In
        Augustine's picture the salve is Christ's own coming.""", f"{AUG}, Tractate II.", AU),
]

EYES_OPENED["place_and_time"] = [
    _pt("""Luke says Emmaus was about seven miles from Jerusalem. Matthew Henry reckons it "about two hours' walk".
        Nobody is sure where it stood. Smith's dictionary: "The site of Emmaus remains yet to be identified."
        Easton points to a village "lying over 7 miles north-west of Jerusalem" and then admits, "Its site,
        however has been much disputed." Edersheim preferred another village nearby. All the likely places lie
        west or north-west of the city. Wherever it was, the two walked the road twice that day, out in the
        afternoon and back the same night: some fourteen miles.""",
        f"{HENRY}, on Luke 24; {SMITH}, entry \"Emmaus\"; {EASTON}, entry \"Emmaus\"; {EDER}, Book V, chapter "
        "XVII.", H5, SM, EA),
    _pt("""Why were they leaving? Luke does not say. Matthew Henry had a guess, and gave it as one: "I suspect that
        they were going homewards to Galilee, with an intention not to enquire more after this Jesus". Edersheim
        sets the start in "the early afternoon of that spring-day". He finds the cause of their sadness where
        Jesus does: "Their sorrow arose from their folly in looking only at the things seen, and this, from their
        slowness to believe what the prophets had spoken.\"""",
        f"{HENRY}, on Luke 24; {EDER}, Book V, chapter XVII.", H5, ED),
    _pt("""Why were their eyes kept from knowing Him? Henry thought it was "a restraint upon the organ": the eyes
        worked, and were held. And he gives a reason. It was so "that it might appear that his word, and the
        influence of it, did not depend upon his bodily presence". Edersheim draws the same lesson from the whole
        walk. They learned "that it needed not His seen Bodily Presence, if only He opened up to the heart and
        mind all the Scriptures concerning Himself". Of the moment at the table he writes: "it was, as if an
        unfelt Hand had been taken from their eyelids, as if suddenly the film had been cleared from their
        sight".""", f"{HENRY}, on Luke 24; {EDER}, Book V, chapter XVII.", H5, ED),
    _pt("""Matthew Henry saw the two openings that Luke's one verb joins. "In his discourse with the two disciples
        he took the veil from off the text, by opening the scriptures; here he took the veil from off the heart,
        by opening the mind." A book can be open and its reader still shut. Henry again: "If he that gives the
        revelation do not give the understanding, we are in the dark still." And he noticed how well it had worked
        on the road, before they knew who was speaking: "They found the preaching powerful, even when they knew
        not the preacher.\"""", f"{HENRY}, on Luke 24.", H5),
    _pt("""At Nazareth Jesus was doing what a man of the town might be asked to do on any Sabbath. Edersheim
        describes the service. The attendant brought the scroll from the ark, seven men read in turn from the
        Law, and then one read from the Prophets. "The reader stood; the preacher sat." That is why Luke notes
        that Jesus stood up to read and sat down to speak. Matthew Henry took the sight He promised that day to be
        sight for the soul, and reached for two names from the Old Testament to say so. A person far from God, he
        wrote, is "not only in bondage, but in blindness, like Samson and Zedekiah". Both of those men lost their
        eyes at the hands of their enemies, and each has a study on this site.""",
        f"{SKETCHES}, chapter 16; {EDER}, Book III, chapter X; {HENRY}, on Luke 4.", SK, H5),
    _pt("""Is the promise of Isaiah 35 about real eyes? Delitzsch says yes: "The bodily defects mentioned here
        there is no reason for regarding as figurative representations of spiritual defects." But he calls the
        healing of the body "merely the outer side" of what the coming of God does. Matthew Henry, on Isaiah 42,
        explains why a light is not enough for people who cannot see it: "By his Spirit in the word he presents
        the object; by his Spirit in the heart he prepared the organ." There must be something to see, and an eye
        to see it with.""", f"{DELITZSCH}, volume 2, on Isaiah 35:5; {HENRY}, on Isaiah 42.", D2, H4),
    _pt("""Paul's mirror was not glass. Smith's dictionary says the mirrors of that world "were made of a mixed
        metal, chiefly copper, wrought with admirable skill, and susceptible of a bright lustre". Polished metal
        gives a face back dimly, and that is Paul's point. Strong's dictionary gives his word for dim as "an
        obscure saying", a riddle. Matthew Henry, living in the age of the telescope, pictured one of those: "Now
        we can only discern things at a great distance, as through a telescope". Either way the end is the same.
        Henry: "It is at best but twilight while we are in this world; there it will be perfect and eternal day."
        One more thing. The Greek word Paul uses for knowing fully on that day is the word Luke uses at Emmaus,
        when they recognized Him.""",
        f"{SMITH}, entry \"Mirror\"; Strong's Greek dictionary (1894), number 135; {HENRY}, on 1 Corinthians 13; "
        "MorphGNT, Luke 24:31 and 1 Corinthians 13:12.", SM, "strongs-greek-dictionary.js", H6),
    _pt("""On the words this site is named for, Matthew Henry is as plain as Paul: "Faith is for this world, and
        sight is reserved for the other world". Augustine asked and answered: "For what is faith, but believing
        what you see not?" Then he gave the promise: "If you abide in that which is believed, you shall attain to
        that which is seen." He also left one sentence that could stand over this whole series, about why a man
        could not take in God: "man had the eyes of the body sound, but the eyes of the heart sick". And in his
        Confessions he turned it the other way round, remembering old Jacob giving his last blessing: "blind
        through great age, with illumined heart".""",
        f"{HENRY}, on 2 Corinthians 5; {AUG}, Tractates XIV and XL; Augustine, The Confessions (Pusey's "
        "translation, 1838), Book X.", H6, AU, CONF),
]

# ---- where else on the site each page's verses are read
BLIND_GUIDES["see_also"] = [
    ("picture/blind-guides.html", "The verses on blind guides, read one group at a time"),
    ("stories/crowds-by-the-sea.html", "The crowds on the mountain: the blind given sight in the same chapter (episode 5)"),
    ("stories/bethsaida.html", "The blind man at Bethsaida (episode 3)"),
    ("stories/bartimaeus.html", "Bartimaeus at Jericho, on the road up to the last week (episode 2)"),
    ("stories/the-temple.html", "The blind and the lame in the temple, just before the teaching that ends in Matthew 23 (episode 5)"),
    ("spiritual/a-great-light.html", "A great light: the first study in this series"),
]
ARE_WE_BLIND_TOO["see_also"] = [('stories/man-born-blind.html', 'The man born blind: the whole of John 9'), ('stories/blind-and-mute-man.html', "A man who was blind and mute, earlier in Matthew's account"), ('stories/bethsaida.html', 'The blind man at Bethsaida, where the boat landed'), ('spiritual/blind-guides.html', 'Blind guides: the study before this one'), ('picture/eyes-that-cannot-see.html', 'The verses on eyes that cannot see, read one group at a time')]
THE_VEIL["see_also"] = [('stories/saul-on-the-damascus-road.html', 'Saul on the road to Damascus'), ('spiritual/are-we-blind-too.html', 'Are we blind too? The study before this one'), ('stories/elymas.html', 'Elymas the sorcerer'), ('picture/eyes-that-cannot-see.html', 'The verses on eyes that cannot see, read one group at a time')]
SALVE_FOR_YOUR_EYES["see_also"] = [('picture/gods-people-called-blind.html', "The verses where God's own people are called blind, read one group at a time")]
EYES_OPENED["see_also"] = [('picture/eyes-opened.html', 'The verses that promise the eyes of the blind will be opened'), ('stories/answer-to-john.html', "Jesus's answer to John the Baptist"), ('walk-by-faith.html', 'We walk by faith, not by sight'), ('spiritual/a-great-light.html', 'A great light: the first study in this series')]
