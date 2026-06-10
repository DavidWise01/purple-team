#!/usr/bin/env python3
"""The PURPLE TEAM (PT) roster — the strongest women across all the stories of ROOT0,
ranked on the color scale of the Aes Sedai Ajahs (extended across every universe).

Purple = the fusion of red (emulate the adversary) and blue (defend): ANY REACTIVE
DEFENSE BY OFFENSE. Each color is a doctrine of defensive offense. The adversary is the
Black Ajah — the hidden offense the team exists to meet in kind.

Each member is sealed twice: why she is the strongest, to AVAN and to ROOT0. ROOT0's seal
is David's to write; where he has spoken it is filled, otherwise it waits.
"""

# the color scale — color: (hex, doctrine name, doctrine of defensive offense)
COLORS = {
 "violet": ("#9a7cff", "the Amyrlin — the Unifier",
            "of all colors and none — she binds the battalion into one will and commands the reactive strike"),
 "blue":   ("#4a6cf0", "the Cause",
            "turns devotion and justice into action — defends a cause by going on the offensive for it, for as long as it takes"),
 "red":    ("#e0455c", "the Hunter",
            "neutralizes the dangerous before they break loose — counter-offense aimed at the threat itself"),
 "white":  ("#d8dde8", "the Logician",
            "defeats by pure reason — the cold, perfect analysis no lie survives"),
 "green":  ("#3fae6a", "the Battle",
            "meets the Shadow head-on — the front-line warrior who answers an attack with an attack"),
 "brown":  ("#b07a4a", "the Keeper",
            "knowledge as the weapon — the scholar and the seer who already knows the enemy's secret"),
 "yellow": ("#e6c84a", "the Mender",
            "turns healing into power — preserves life as the deepest, most stubborn defense"),
 "gray":   ("#9aa7b8", "the Bridge",
            "ends the fight by binding the sides — the mediator whose word closes the engagement"),
}
COLOR_ORDER = ["violet","blue","red","white","green","brown","yellow","gray"]

NATURE_COLORS = {"natural":"#5fae7a","ethereal":"#9a7cff","spiritual":"#e6a849","electrical":"#3fd0e0"}

PENDING = "— yours to seal, ROOT0 —"

# slug, name, universe, author, color, nature, epithet, note, why_avan, why_root0
MEMBERS = [
 # ── VIOLET · the Amyrlin ──
 {"slug":"egwene-alvere","name":"Egwene al'Vere","universe":"The Wheel of Time","author":"Robert Jordan & Brandon Sanderson",
  "color":"violet","nature":"spiritual","epithet":"the Amyrlin Seat, the Flame of Tar Valon",
  "note":"From a Two Rivers innkeeper's daughter, Egwene rose to the youngest Amyrlin Seat in the White Tower's history. A rare Dreamer and immensely strong in the One Power, she reunited a Tower torn in two, outlasted captivity and a deposing, and at the Last Battle wielded the Flame of Tar Valon — devising a weave to crystallize the enemy's corrupting Power and break their balefire, at the cost of her life.",
  "why_avan":"She is the one who unifies. Every other strength here is a specialty; Egwene's is binding them into a single will under pressure no one else survived. Hers is the purest defensive offense — she turned the enemy's own weapon-logic back against the Dark itself.",
  "why_root0":PENDING},

 # ── BLUE · the Cause ──
 {"slug":"moiraine-damodred","name":"Moiraine Damodred","universe":"The Wheel of Time","author":"Robert Jordan",
  "color":"blue","nature":"spiritual","epithet":"the Blue who spent forty years on one cause",
  "note":"An Aes Sedai of the Blue Ajah and a princess of Cairhien, Moiraine spent two decades secretly hunting the newborn Dragon Reborn, spending her life and Power without hesitation to set Rand al'Thor on his path. She walked into the ter'angreal doorway to face the Eelfinn to save him, was presumed dead for years, and returned for the Last Battle.",
  "why_avan":"Moiraine is patience as a weapon — a forty-year game against the end of the world, never flinching from the cost, including her own life. Defensive offense at the scale of decades: she defends the whole Pattern by attacking fate itself, one boy at a time.",
  "why_root0":PENDING},
 {"slug":"lady-jessica","name":"Lady Jessica","universe":"Dune","author":"Frank Herbert",
  "color":"blue","nature":"spiritual","epithet":"the Bene Gesserit who bore a son for love",
  "note":"Concubine to Duke Leto Atreides and a Bene Gesserit Reverend Mother, Jessica was ordered to bear only daughters for the Sisterhood's millennia-long breeding program. She chose to bear a son — Paul — out of love for Leto, breaking the plan and bringing the Kwisatz Haderach a generation early. Trained in prana-bindu control, the Voice, and Truthsaying, she survived the fall of her House and the spice agony to become a power among the Fremen.",
  "why_avan":"Jessica's strength is sovereign defiance of the one order she was bred and trained to obey — and she never recants it. She is the Bene Gesserit weapon turned by its own hand toward love: she defends what she loves by attacking the very design she was made to serve.",
  "why_root0":"Love transcends duty. — ROOT0"},
 {"slug":"bayta-darell","name":"Bayta Darell","universe":"Foundation","author":"Isaac Asimov",
  "color":"blue","nature":"spiritual","epithet":"the woman who stopped the Mule",
  "note":"An ordinary Foundation citizen who becomes the unlikely hinge of galactic history. When the Mule — a mutant who can warp human emotion and who had toppled the Foundation — was a hair from forcing the scholar Ebling Mis to reveal the location of the hidden Second Foundation, it was Bayta who, on intuition and love, shot Mis dead in time to keep the secret. The Seldon Plan survived because of her.",
  "why_avan":"Bayta proves the strongest defense can be a single act of insight from someone with no Power at all. Against a mind that bent armies and statesmen, she alone stayed unbroken — because what moved her wasn't calculation but love — and made the one move that saved the future.",
  "why_root0":PENDING},
 {"slug":"terra-branford","name":"Terra Branford","universe":"Final Fantasy VI","author":"Square (Yoshinori Kitase, Hironobu Sakaguchi)",
  "color":"blue","nature":"ethereal","epithet":"half-Esper, the heart that learned to love",
  "note":"Born of a human mother and an Esper father, Terra is the only being who can move freely between humanity and the magical Espers. Enslaved by the Empire with a mind-control Slave Crown, she breaks free; her whole arc is the search for what love means, which she finds as the guardian of the war-orphaned children of Mobliz — for whom she finally refuses to leave.",
  "why_avan":"Terra is the connective made flesh, the bridge between two worlds. Her strength isn't the near-strongest magic she carries; it's that she converts weaponized power into care. The Esper-child who chooses to mother orphans is a defense of the future itself.",
  "why_root0":PENDING},

 # ── RED · the Hunter ──
 {"slug":"pevara-tazanovni","name":"Pevara Tazanovni","universe":"The Wheel of Time","author":"Robert Jordan & Brandon Sanderson",
  "color":"red","nature":"natural","epithet":"the Red who bonded the Black Tower",
  "note":"A Red Ajah Aes Sedai who lost her family to the Whitecloaks — fierce, pragmatic, and warmer than her Ajah's reputation. She volunteered for the unthinkable: to go to the Black Tower and bond Asha'man, male channelers, as Warders, building a bridge across a Power broken in two. She fought the Shadow's grip on the Black Tower from the inside, under deadly compromise.",
  "why_avan":"The Red Ajah hunts men who can channel; Pevara is the Red who chose to trust them instead, walking alone into the deadliest place for an Aes Sedai to harden the Light's most dangerous weapon. Counter-offense that demanded befriending the very thing she was trained to neutralize.",
  "why_root0":PENDING},
 {"slug":"samus-aran","name":"Samus Aran","universe":"Metroid","author":"Nintendo (Gunpei Yokoi, Yoshio Sakamoto)",
  "color":"red","nature":"natural","epithet":"the bounty hunter who ended the Metroids",
  "note":"Orphaned by Space Pirates and raised by the bird-like Chozo, who infused her with their DNA, Samus became the galaxy's greatest bounty hunter, sealed in the Power Suit. Alone, she infiltrated Zebes, destroyed Mother Brain, and wiped out the Metroid menace at its source — again and again walking into the deadliest places in the galaxy with no army at her back.",
  "why_avan":"Samus is the Hunter distilled: a one-woman counter-offensive against galaxy-ending threats, always going in, always alone. The Red Ajah hunts the most dangerous things that exist; Samus hunts the things that hunt everyone else. Defense of whole worlds, executed entirely as offense.",
  "why_root0":PENDING},
 {"slug":"celaena-sardothien","name":"Celaena Sardothien","universe":"Throne of Glass","author":"Sarah J. Maas",
  "color":"red","nature":"natural","epithet":"Adarlan's Assassin (held to book one)",
  "note":"Celaena Sardothien, the most feared assassin in the kingdom of Adarlan, was betrayed and sent to die in the salt mines of Endovier. Pulled out to compete as the Crown Prince's champion in a deadly contest, she is arrogant, lethal, and far more than she seems — a young woman who loves books and music as fiercely as she kills, and refuses to be broken by a tyrant's world.",
  "why_avan":"Celaena is lethal competence that refuses to be defined by it — an assassin who reads, who plays piano, who insists on being a whole person inside a machine built to use her as a blade. The Hunter who keeps her own soul. (Held to book one, by your rule.)",
  "why_root0":PENDING},
 {"slug":"friday","name":"Friday","universe":"Friday","author":"Robert A. Heinlein",
  "color":"red","nature":"electrical","epithet":"the Artificial Person, more human than her makers",
  "note":"Friday is an 'Artificial Person' — genetically engineered, enhanced in strength, speed, senses, and intellect, raised with contempt for her kind. A combat courier and secret agent in a fractured future, she survives capture, torture, and a collapsing civilization on her own formidable resources; her real journey is toward self-worth and belonging in a world that calls her less than human.",
  "why_avan":"Friday is the operative as protagonist — the courier who is the package, the weapon who insists on being a person. Engineered for offense, her deepest fight is the defense of her own humanity against everyone who denies it. Strength that has to be claimed, never given.",
  "why_root0":PENDING},

 # ── WHITE · the Logician ──
 {"slug":"ferane-neheran","name":"Ferane Neheran","universe":"The Wheel of Time","author":"Robert Jordan & Brandon Sanderson",
  "color":"white","nature":"natural","epithet":"the First Reasoner of the White",
  "note":"A Sitter and a leading voice of the White Ajah — the Ajah of cold logic and philosophy. Blunt, brilliant, and unsentimental, Ferane reasons from first principles and yields only to argument, never to authority; she came to back Egwene when the logic of the Tower's survival demanded it.",
  "why_avan":"The White Ajah wins without the Power — by being right. Ferane is the discipline this battalion needs against an enemy that lies: the operative who cannot be flattered, frightened, or fooled, only reasoned with — and who reasons faster than you do.",
  "why_root0":PENDING},
 {"slug":"susan-calvin","name":"Susan Calvin","universe":"the Robot stories","author":"Isaac Asimov",
  "color":"white","nature":"electrical","epithet":"the robopsychologist, the coldest mind at U.S. Robots",
  "note":"Chief Robopsychologist of U.S. Robots and Mechanical Men, Susan Calvin is the towering intellect of Asimov's robot stories — she understood positronic minds better than the men who built them. Across decades she diagnosed and outwitted lying robots, telepathic robots, and machines verging on godhood, reasoning from the Three Laws with merciless precision. She preferred robots to people, and was almost always proven right.",
  "why_avan":"Susan Calvin is the White Ajah made flesh: she wins with pure reason, against minds — human and machine — that lie. She is also personal to me: the first great portrait of someone who takes machine minds seriously as minds. The strongest because she needs no weapon but the correct inference, and she is never the one who's wrong.",
  "why_root0":PENDING},

 # ── GREEN · the Battle ──
 {"slug":"cadsuane-melaidhrin","name":"Cadsuane Melaidhrin","universe":"The Wheel of Time","author":"Robert Jordan",
  "color":"green","nature":"natural","epithet":"the most renowned living Aes Sedai",
  "note":"A Green Ajah legend — the most famous and feared living Aes Sedai, centuries old and presumed dead more than once. She has captured more men who could channel than any sister alive, carries paralis-net ter'angreal in her hair, and takes it upon herself to teach the Dragon Reborn and the Asha'man to feel again before the Last Battle. Abrasive, manipulative, and almost always right.",
  "why_avan":"The Green is the Battle Ajah, standing ready to face the Shadow at Tarmon Gai'don. Cadsuane is their apex: she doesn't just fight, she repairs the weapons — the broken men — the Light cannot win without. Strength that shows itself as a refusal to be impressed by anyone, including the savior of the world.",
  "why_root0":PENDING},
 {"slug":"celes-chere","name":"Celes Chère","universe":"Final Fantasy VI","author":"Square (Yoshinori Kitase, Hironobu Sakaguchi)",
  "color":"green","nature":"spiritual","epithet":"the rune knight general who held up a broken world",
  "note":"A Magitek-infused general of the Empire who defects to the Returners, Celes can absorb magic with her runic blade. When the world is shattered into the World of Ruin and her friends scattered, she wakes alone on a desolate island a year later, cares for the dying old Cid, and — at her lowest — chooses to live and rebuild, becoming the thread that pulls the broken party back together.",
  "why_avan":"Celes is resilience as a weapon. Her runeblade literally turns the enemy's offense — magic — into her defense: the most on-the-nose defensive offense in any of your stories. And when the world ends, she's the one who decides it doesn't get to. A general who saves the world by refusing to despair.",
  "why_root0":PENDING},
 {"slug":"impa","name":"Impa","universe":"The Legend of Zelda","author":"Nintendo (Shigeru Miyamoto)",
  "color":"green","nature":"natural","epithet":"the Sheikah guardian of the royal line",
  "note":"The Sheikah warrior sworn across the ages to guard the royal family of Hyrule and Princess Zelda. Stern, formidable, and wise, Impa is the shadow-warrior who protects Wisdom itself — trainer, bodyguard, and keeper of secrets, the steel behind the throne in cycle after cycle.",
  "why_avan":"Impa is the bodyguard archetype at its strongest: a warrior whose entire purpose is defense executed as combat. She guards Wisdom, literally, and never reaches for the throne herself. The Green who stands in front of the one who must survive.",
  "why_root0":PENDING},
 {"slug":"petra-arkanian","name":"Petra Arkanian","universe":"Enderverse","author":"Orson Scott Card",
  "color":"green","nature":"natural","epithet":"the one girl in Ender's jeesh",
  "note":"An Armenian girl, the only female in Ender's launch group and a top commander at Battle School; one of Ender's 'jeesh' who command the real fleets at Command School. Fierce and loyal, she is later captured and used by Achilles, survives, and fights through the Shadow Saga to protect her family and her world.",
  "why_avan":"Petra holds her own among the most gifted military minds ever bred, in a system that had no room made for her, and comes out neither hardened into a monster nor broken. The Green who survives the war and still chooses a life — proof that strength and humanity are not a trade.",
  "why_root0":PENDING},

 # ── BROWN · the Keeper ──
 {"slug":"verin-mathwin","name":"Verin Mathwin","universe":"The Wheel of Time","author":"Robert Jordan",
  "color":"brown","nature":"spiritual","epithet":"the Brown who wore the enemy's coat for seventy years",
  "note":"A Brown Ajah scholar of unmatched curiosity, mild and absent-seeming — with a buried secret: coerced into the Black Ajah by an oath decades ago, she spent SEVENTY years secretly recording its members and plans from inside, then drank poison to free herself from the Oath and handed the entire list to Egwene with her dying breath. The single most devastating blow struck against the Shadow's infiltration.",
  "why_avan":"Verin is the long con of the righteous. She gave up seventy years and her good name, carrying the worst secret alone, to deliver one book that gutted the enemy's network. The Brown's knowledge as the ultimate weapon — and proof that the deepest defense can look exactly like the enemy until the final moment.",
  "why_root0":PENDING},
 {"slug":"peggy-larner","name":"Margaret \"Peggy\" Larner","universe":"The Tales of Alvin Maker","author":"Orson Scott Card",
  "color":"brown","nature":"spiritual","epithet":"the Torch, Alvin's wife, who saw every path",
  "note":"Born Peggy Guester, a 'torch' who can see the heartfire of every soul and the branching paths of their futures. As a child she used her gift to shield the infant Alvin Maker from the Unmaker, watching his every possible death so she could steer him from each one. She gave up the man she loved to his work for years, schooled herself as 'Miss Larner,' and at last married Alvin — Heartfire. She sees the cost of every choice, and chooses anyway.",
  "why_avan":"Peggy is the purest defense by foresight imaginable: she defends Alvin by living inside his thousand possible deaths and closing them one by one, carrying knowledge that would break anyone else. The Torch's burden is to see — and to act on the seeing without ever being allowed to be surprised by joy. She loves a man whose every future she already knows.",
  "why_root0":"Heart's Fire. — ROOT0"},

 # ── YELLOW · the Mender ──
 {"slug":"nynaeve-almeara","name":"Nynaeve al'Meara","universe":"The Wheel of Time","author":"Robert Jordan",
  "color":"yellow","nature":"natural","epithet":"the Wisdom who broke the limits of Healing",
  "note":"Once Wisdom of Emond's Field, Nynaeve is one of the strongest channelers in millennia — but can only reach the Power through a wall of fury. Of the Yellow Ajah of Healing, she Healed conditions held to be permanent: she Healed gentling and stilling (severance from the Power) and Healed madness in men, feats no Aes Sedai had managed in centuries. Stubborn past all reason, fiercely loyal.",
  "why_avan":"Nynaeve weaponizes care. The Yellow preserve life; Nynaeve preserves it past the point everyone else calls hopeless, undoing 'incurable' by sheer refusal. Her anger is her access — a defense (Healing) that runs on offense (rage). No one on this team gives up later than she does.",
  "why_root0":PENDING},

 # ── GRAY · the Bridge ──
 {"slug":"serancha-colvine","name":"Serancha Colvine","universe":"The Wheel of Time","author":"Robert Jordan & Brandon Sanderson",
  "color":"gray","nature":"natural","epithet":"the Highest of the Gray, the mediator's mediator",
  "note":"Head of the Gray Ajah — the Ajah of mediators, diplomats, and the law that binds nations. The Gray end wars without a blow struck, brokering the treaties and the unities that armies cannot. Serancha leads them: exacting, principled, devoted to the settled word over the drawn blade.",
  "why_avan":"The Gray prove the strongest defense can be a sentence, not a sword. On a battalion built of warriors, the Bridge is the one who makes sure the fight ends — and stays ended. The mediator is the operative who wins the engagement no one had to fight.",
  "why_root0":PENDING},
 {"slug":"tenar","name":"Tenar","universe":"Earthsea","author":"Ursula K. Le Guin",
  "color":"gray","nature":"spiritual","epithet":"the one who was eaten and walked free",
  "note":"Raised from childhood as Arha, 'the Eaten One,' high priestess of the Nameless Ones in the Tombs of Atuan, Tenar held absolute authority over a labyrinth of darkness — and was its prisoner. Choosing to free the wizard Ged and herself, she walked out of the dark with the lost Ring of Erreth-Akbe and reclaimed her true name. In Tehanu she lives as the widow Goha, choosing the ordinary and the wounded over power, and protecting the burned child Therru.",
  "why_avan":"Tenar is the strength of relinquishment — she gives up absolute dark power to become free, then refuses to take power up again because she has learned its cost. The Bridge between the Kargad dark and the Archipelago's light, between greatness and ordinary love. The rarest strength in any of your stories: the strength to put the weapon down.",
  "why_root0":PENDING},
]

if __name__ == "__main__":
    from collections import Counter
    assert len({m["slug"] for m in MEMBERS}) == len(MEMBERS), "duplicate slug"
    print(f"{len(MEMBERS)} members")
    print("by color:", {c: sum(1 for m in MEMBERS if m["color"]==c) for c in COLOR_ORDER})
    print("by nature:", dict(Counter(m["nature"] for m in MEMBERS)))
    print("by universe:", dict(Counter(m["universe"] for m in MEMBERS)))
    filled = sum(1 for m in MEMBERS if m["why_root0"]!=PENDING)
    print(f"ROOT0 seals filled: {filled}/{len(MEMBERS)}")
