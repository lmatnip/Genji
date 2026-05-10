#!/usr/bin/env python3
"""Creates all data/*.py files then runs build.py"""
import os, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data")

pages = {}

# ── ch1-i-1 ──────────────────────────────────────────────────────────────────
pages["ch1-i-1"] = '''PAGE = {
    "id": "ch1-i-1",
    "section_label": "I. The Emperor and Kiritsubo",
    "section_label_jp": "帝と桐壺更衣",
    "intro": "<strong>About this text.</strong> The Japanese is the classical Heian text of <em>Genji Monogatari</em> (c. 1008), public domain. The English is Arthur Waley\'s 1925 translation, also public domain — beautiful but freely rendered. Classical Japanese (古文) differs from modern Japanese more than Chaucer from modern English: grammar is highly inflected, honorific systems elaborate, and subjects frequently omitted. Click underlined words for readings and notes.",
    "passages": [{"jp": \'<span class="word" data-gloss="izure">いづれ</span>の<span class="word" data-gloss="miyo">御時</span>にか、<span class="word" data-gloss="nyougo">女御</span>、<span class="word" data-gloss="koui">更衣</span><span class="word" data-gloss="amata">あまた</span><span class="word" data-gloss="saburahi">さぶらひ</span>たまひけるなかに、<span class="word" data-gloss="ito">いと</span><span class="word" data-gloss="yamug">やむごとなき</span><span class="word" data-gloss="kiwa">際</span>にはあらぬが、<span class="word" data-gloss="sugure">すぐれて</span><span class="word" data-gloss="tokimeki">時めき</span>たまふ<span class="word" data-gloss="arikeri">ありけり</span>。\', "en": "At the court of an Emperor (he lived it matters not when) there was among the many ladies of the Wardrobe and Chamber one who, though she was not of very high rank, enjoyed the full tide of His Majesty\'s favour."}],
    "glosses": {
        "izure": {"word":"いづれ","reading":"izure","def":"Which; whichever; some (unspecified). Here: \'a certain [reign].\' Creates deliberate vagueness — the story is set in a plausible but unnamed past.","grammar":"Pronoun of indefinite reference. Combined with にか and an elided verb (ありけむ): \'In a certain reign, one knows not when.\' The elided verb is understood by Heian readers."},
        "miyo": {"word":"御時","reading":"on-toki","def":"Reign; era; time of an emperor. 御 (on/mi) is an honorific prefix attached to nouns associated with imperial persons.","grammar":"御 + 時 = honorific compound noun. 御 attaches to almost anything touching the Emperor or high-ranking persons — one of Genji\'s most pervasive stylistic features."},
        "nyougo": {"word":"女御","reading":"nyōgo","def":"Consort; the highest-ranking category of ladies in imperial service, below only the Empress (中宮). Waley translates as \'ladies of the Wardrobe.\'","grammar":"A specific Heian court rank, above 更衣 (kōi). Listed alongside 更衣 with no particle between them — a classical listing technique where two subjects share one verb."},
        "koui": {"word":"更衣","reading":"kōi","def":"Intimate; a lady in imperial service ranking below 女御. Kiritsubo holds this rank — her lower status is the engine of the chapter\'s political conflict.","grammar":"Originally referred to assisting with the Emperor\'s robing (更 = change, 衣 = robe). Over time became a formal court rank designation."},
        "amata": {"word":"あまた","reading":"amata","def":"Many; numerous. A classical word largely replaced in modern Japanese by 多く (ōku) or たくさん.","grammar":"Classical adverb of quantity. Modifies さぶらひたまひける — there were many ladies serving at court."},
        "saburahi": {"word":"さぶらひ","reading":"saburahi","def":"To serve; to be present (politely). A humble/polite verb for those in attendance on superiors. Distant modern equivalent: 侍る (haberu).","grammar":"Ren\'yōkei of さぶらふ. One of the most common polite verbs in Genji. The -i ending connects to the auxiliary たまひける."},
        "ito": {"word":"いと","reading":"ito","def":"Very; extremely. When paired with a negative, softens to \'not particularly.\' Here: いとやむごとなき際にはあらぬ = \'not particularly high-ranking.\'","grammar":"Classical adverb of degree. Equivalent of modern とても, but crucially shifts meaning in negative contexts."},
        "yamug": {"word":"やむごとなき","reading":"yamugotonaki","def":"Of the highest rank; distinguished; exalted. Literally: \'not to be set aside.\' Applied to persons of irreplaceable importance.","grammar":"Rentaikei of やむごとなし — classical adjective. The -なき ending is the rentaikei of なし (non-existence). Modifies 際 (rank). Recurs throughout the chapter."},
        "kiwa": {"word":"際","reading":"kiwa","def":"Rank; social level; standing. いとやむごとなき際にはあらぬ = \'not being of particularly high rank.\' The key social fact establishing the conflict.","grammar":"Noun. Kiritsubo lacks the rank to be the Emperor\'s favorite without causing scandal — this single phrase explains everything that follows."},
        "sugure": {"word":"すぐれて","reading":"sugurete","def":"Exceedingly; outstandingly. From すぐる (to excel, surpass).","grammar":"Te-form of すぐる, functioning adverbially. Modifies 時めき: she \'exceedingly thrived\' in the Emperor\'s favor."},
        "tokimeki": {"word":"時めき","reading":"tokimeki","def":"To prosper; to thrive; to enjoy favor. Literally \'to be in a good moment.\' For a palace lady, this means enjoying the Emperor\'s love.","grammar":"Ren\'yōkei of 時めく — compound of 時 (time) + めく (to have the quality of). Typical Heian indirect expression: a woman\'s social state conveyed through what the Emperor does."},
        "arikeri": {"word":"ありけり","reading":"arikeri","def":"There was; existed. あり + けり marks narrative past — an event the narrator relates with a reflective or discovered quality.","grammar":"あり (to be, shūshikei) + けり (narrative past auxiliary). けり marks stories told in retrospect — one of the defining features of classical Japanese narrative."},
    },
    "grammar_notes": [
        {"jp":"〜けり","reading":"keri","note":"Narrative past auxiliary. Marks events the narrator reports retrospectively, often with a sense of discovery or reflection. The default tense of classical literary prose."},
        {"jp":"〜たまふ","reading":"tamahu","note":"Honorific auxiliary added after verbs to show respect for the subject — almost always the Emperor or high-ranking ladies in this chapter."},
        {"jp":"いと〜なき","reading":"ito…naki","note":"いと (very) + negative adjective: \'not particularly.\' A Heian understatement pattern — used to soften assessments of rank or quality."},
        {"jp":"〜にか","reading":"ni ka","note":"Embedded question with elided verb (ありけむ). いづれの御時にか = \'In a certain reign [one knows not which].\' Meaning through deliberate omission."},
    ],
}'''

# ── ch1-i-2 ──────────────────────────────────────────────────────────────────
pages["ch1-i-2"] = r'''PAGE = {
    "id": "ch1-i-2",
    "section_label": "I. The Emperor and Kiritsubo (2)",
    "section_label_jp": "帝と桐壺更衣",
    "intro": "",
    "passages": [
        {"jp": '<span class="word" data-gloss="hajime">はじめ</span>より「<span class="word" data-gloss="ware">我は</span>」と<span class="word" data-gloss="omoi">思ひ</span><span class="word" data-gloss="agari">上がり</span>たまへる<span class="word" data-gloss="okatakata">御方々</span>、<span class="word" data-gloss="mezamashi">めざましき</span>ものに<span class="word" data-gloss="otoshime">おとしめ</span><span class="word" data-gloss="sonemi">嫉み</span>たまふ。同じほど、それより<span class="word" data-gloss="gerau">下臈</span>の更衣たちは、ましてやすからず。',
         "en": "The great ladies of the Palace, each of whom had secretly hoped that she herself would be chosen, were filled with jealousy and resentment. The lesser ladies were even more discontented."},
        {"jp": '<span class="word" data-gloss="asayuu">朝夕</span>の<span class="word" data-gloss="miyazukae">宮仕へ</span>につけても、人の心をのみ動かし、<span class="word" data-gloss="urami">恨み</span>を負ふ積もりにやありけむ、いと<span class="word" data-gloss="atsushi">篤しく</span>なりゆき、もの<span class="word" data-gloss="kbosoge">心細げ</span>に<span class="word" data-gloss="sato">里</span>がちなるを、いよいよあかず<span class="word" data-gloss="aware">あはれ</span>なるものに<span class="word" data-gloss="omohoshite">思ほして</span>、人の<span class="word" data-gloss="soshiri">そしり</span>をも<span class="word" data-gloss="habakara">え憚ら</span>せたまはず、世のためしにもなりぬべき御もてなしなり。',
         "en": "So great was the sheltering power of His Majesty's love that none dared openly molest her; but the looks that were cast upon her, barbed with jealousy and contempt, became too frequent to be disregarded; and so much did the constant wearing of this sorrow deprive her of her natural bloom that she was now far less beautiful than before, and was indeed so weakened and distraught that she was often obliged to stop away from Court."},
    ],
    "glosses": {
        "hajime": {"word":"はじめ","reading":"hajime","def":"Beginning; from the start. はじめより = 'from the very beginning.' These ladies had expected favor before Kiritsubo's rise.","grammar":"Noun used adverbially with より (from). A common temporal construction in classical prose."},
        "ware": {"word":"我は","reading":"ware wa","def":"I [am the one]; me. The implied proud thought: 'it should be me [who is favored].' An elliptical claim — the predicate is omitted.","grammar":"我 (first-person pronoun, classical) + は (topic marker). Predicate ellipsis — typical Heian narrative shorthand."},
        "omoi": {"word":"思ひ","reading":"omoi","def":"To think; to feel. One of the most frequently used psychological verbs in Genji — the narrator constantly tracks interior states.","grammar":"Ren'yōkei of 思ふ. Connects to 上がり in compound verb 思ひ上がる (to be arrogant)."},
        "agari": {"word":"上がり","reading":"agari","def":"思ひ上がる as compound: to be puffed up with pride; to have an elevated opinion of oneself.","grammar":"Ren'yōkei of 上がる (to rise). In compound with 思ひ: to be arrogant/presumptuous."},
        "okatakata": {"word":"御方々","reading":"o-kata-gata","def":"The ladies [of high rank]; 'those persons.' 方 (kata) = person (polite), 々 = plural. The honorific 御 signals persons of status.","grammar":"御 + 方 + 々. Refers to high-ranking consorts who expected imperial favor."},
        "mezamashi": {"word":"めざましき","reading":"mezamashiki","def":"Outrageous; presumptuous; unexpectedly offensive. From 目覚む (to astonish). The ladies regard Kiritsubo as an outrageous interloper.","grammar":"Rentaikei of めざまし. The -き ending is the classical attributive form. Modifies もの — 'an outrageous creature.'"},
        "otoshime": {"word":"おとしめ","reading":"otoshime","def":"To look down upon; to disparage; to treat with contempt. From 落とす (to demean).","grammar":"Ren'yōkei of おとしむ. Connects with 嫉み: 'to disparage and be jealous of.'"},
        "sonemi": {"word":"嫉み","reading":"sonemi","def":"Jealousy; envy. From 嫉む (sonemu). A key emotional vocabulary word in Genji's world of court rivalry.","grammar":"Ren'yōkei of 嫉む. 嫉みたまふ: 'deigned to be jealous' — honorific marks the high-ranking ladies as subjects even in their vice."},
        "gerau": {"word":"下臈","reading":"gerō","def":"Lower-ranked [ladies]; those of inferior standing. From Buddhist priestly ranking, adopted into court vocabulary. Contrasts with 上臈 (high-ranking).","grammar":"Compound: 下 (below) + 臈 (rank). ましてやすからず: 'even more uneasy' — they have less power to act against Kiritsubo than the great Consorts."},
        "asayuu": {"word":"朝夕","reading":"asa-yū","def":"Morning and evening; constantly; day in and day out.","grammar":"Compound noun used adverbially: 朝 (morning) + 夕 (evening). につけても = 'even in connection with her regular service.'"},
        "miyazukae": {"word":"宮仕へ","reading":"miyazukai","def":"Palace service; court attendance. Kiritsubo's constant presence was itself a provocation to the jealous ladies.","grammar":"Compound: 宮 (palace) + 仕へ (service). Nominal form of 仕ふ (to serve)."},
        "urami": {"word":"恨み","reading":"urami","def":"Grudge; resentment; spite. 恨みを負ふ = to bear resentment as a physical weight. にやありけむ: the narrator's conjecture — perhaps this is why she fell ill.","grammar":"Noun form of 恨む. 恨みを負ふ積もり: 'the accumulated weight of bearing others' resentment.'"},
        "atsushi": {"word":"篤しく","reading":"atsushiku","def":"Gravely ill; seriously unwell. From 篤い (thick/serious) — applied to illness.","grammar":"Adverbial form (-く) of 篤し. Modifies なりゆき: 'becoming more and more gravely ill.'"},
        "kbosoge": {"word":"心細げ","reading":"kokorobosoge","def":"Appearing faint-hearted; looking forlorn. Compound of 心細い (lonely) + げ (seeming/appearing to others).","grammar":"心細し + げ (appearance suffix). げ marks how she appears to observers — not her inner state. A characteristic Heian narratorial distance. Modern: 心細そう."},
        "sato": {"word":"里","reading":"sato","def":"Home; one's private residence away from the palace. Spending time at one's 里 meant reduced court presence — socially significant.","grammar":"Noun. 里がちなる: 里 + がち (suffix: 'tending to, often'). 里がち = 'frequently staying at home [away from court].'"},
        "aware": {"word":"あはれ","reading":"aware","def":"The central aesthetic-emotional term of Heian literature. Encompasses pathos, tender sadness, the ache of beauty tinged with transience. Motoori Norinaga called 'mono no aware' the animating spirit of Genji.","grammar":"Classical adjective/noun. あかず (insatiably) + あはれ: the Emperor finds her pitiable condition paradoxically deepens his attachment."},
        "omohoshite": {"word":"思ほして","reading":"omohoshite","def":"To think; to feel — honorific form. 思ほす is the honorific of 思ふ, reserved for emperors and deities.","grammar":"Te-form of 思ほす. The plain 思ふ is used for ordinary subjects."},
        "soshiri": {"word":"そしり","reading":"soshiri","def":"Criticism; censure; slander. 人のそしり = 'the criticism of people [at court].' The Emperor cannot bring himself to heed it.","grammar":"Noun form of そしる. をも: emphatic particle — 'even [this] criticism.'"},
        "habakara": {"word":"え憚ら","reading":"e habakara","def":"え〜ず = potential negative: 'cannot [verb].' 憚る = to hesitate, restrain oneself. え憚らせたまはず = '[he] could not bring himself to restrain [himself].'","grammar":"え (potential negative) + 憚ら (mizenkei of 憚る) + せたまはず (negative honorific). Classical potential negative: え + mizenkei + ず."},
    },
    "grammar_notes": [
        {"jp":"え〜ず","reading":"e…zu","note":"Potential negative: 'cannot [verb].' え precedes the verb in mizenkei form; ず follows. え憚らず = 'cannot hold back.'"},
        {"jp":"〜げ","reading":"ge","note":"Suffix indicating outward appearance. もの心細げ = 'appearing vaguely forlorn.' Shows how something looks to observers — not inner state. A key narratorial technique in Genji."},
        {"jp":"〜にやありけむ","reading":"ni ya arikemu","note":"Conjectural parenthetical: 'perhaps it was because of…' The narrator speculates rather than asserts — one of several markers of narrative uncertainty in Genji."},
    ],
}'''

# ── ch1-i-3 ──────────────────────────────────────────────────────────────────
pages["ch1-i-3"] = r'''PAGE = {
    "id": "ch1-i-3",
    "section_label": "I. The Emperor and Kiritsubo (3)",
    "section_label_jp": "帝と桐壺更衣",
    "intro": "",
    "passages": [{"jp": '<span class="word" data-gloss="kandachime">上達部</span>、上人などもあいなく目を側めつつ、「いと<span class="word" data-gloss="mabayuki">まばゆき</span>人の御おぼえなり。<span class="word" data-gloss="morokoshi">唐土</span>にも、かかる事の起こりにこそ、世も乱れ、悪しかりけれ」と、やうやう天の下にもあぢきなう、人のもてなやみぐさになりて、<span class="word" data-gloss="youkihi">楊貴妃</span>の<span class="word" data-gloss="tameshi">例</span>も引き出でつべくなりゆくに、いとはしたなきこと多かれど、<span class="word" data-gloss="katajike">かたじけなき</span>御心ばへのたぐひなきを頼みにてまじらひたまふ。',
      "en": "The higher officials and privy gentlemen too could not but look askance. 'His Majesty's partiality for this lady,' they whispered, 'seems to be carrying him to lengths that can only lead to trouble. Things like this have happened before, even in China, and they have always had the most lamentable results.' And indeed the scandal was now spreading even beyond the Palace, till at last people were saying that the story of Yang Kwei-fei was about to repeat itself. But the lady, finding in the Emperor's unfailing tenderness some consolation for the ill-will of those around her, bore with her unhappy life from day to day."}],
    "glosses": {
        "kandachime": {"word":"上達部","reading":"kandachime","def":"The senior nobles; the highest-ranking courtiers (3rd rank and above). They wield real political power and here disapprove of the Emperor's attachment.","grammar":"Appears with 上人 (殿上人: lesser nobles with palace access) to cover all elite courtiers. あいなく: helplessly/despite themselves — even they are compelled to react."},
        "mabayuki": {"word":"まばゆき","reading":"mabayuki","def":"Dazzlingly bright; too brilliant to look at directly. Here: the Emperor's favor toward Kiritsubo is embarrassingly conspicuous.","grammar":"Rentaikei of まばゆし (classical adjective). Modifies 人の御おぼえ — 'the embarrassingly dazzling degree of favor shown to this person.'"},
        "morokoshi": {"word":"唐土","reading":"morokoshi","def":"China; the Tang dynasty realm. The allusion is to Yang Guifei (楊貴妃) and Emperor Xuanzong — an Emperor whose infatuation caused civil catastrophe.","grammar":"Noun: 唐 (Tang/China) + 土 (land). The nobles' complaint is borrowed from Chinese court discourse — 目を側む appears in the 長恨歌伝 prose preface."},
        "youkihi": {"word":"楊貴妃","reading":"yōkihi","def":"Yang Guifei (719–756 CE), the beloved consort of Tang Emperor Xuanzong. Her story — imperial obsession, the An Lushan Rebellion, her death — was one of East Asia's most famous cautionary tales, transmitted through Bai Juyi's 長恨歌.","grammar":"Proper noun. The 長恨歌 (Chōgonka) was read throughout Heian Japan. Murasaki Shikibu establishes the parallel deliberately — and later in this chapter the Emperor views paintings of the Yang Guifei story."},
        "tameshi": {"word":"例","reading":"tameshi / rei","def":"Precedent; example; cautionary tale. 楊貴妃の例も引き出でつべく = 'it was becoming such that the Yang Guifei precedent would have to be invoked.'","grammar":"Noun. Two distinct uses: 例の = 'as usual'; 例 alone = 'a historical cautionary precedent.' The courtiers earlier called Kiritsubo '世のためし' — now the Yang Guifei parallel is named explicitly."},
        "katajike": {"word":"かたじけなき","reading":"katajokenaki","def":"Gracious beyond one's deserving; august. 御心ばへのたぐひなき = 'the peerlessness of his gracious care.' Kiritsubo relies entirely on the Emperor's love since she has no political support.","grammar":"Rentaikei of かたじけなし. 御心ばへ = the Emperor's disposition/care. たぐひなき = 'peerless, without equal.'"},
    },
    "grammar_notes": [
        {"jp":"〜にこそ〜けれ","reading":"ni koso…kere","note":"Emphatic こそ + 已然形 (izenkei) ending. こそ at the start of a clause requires the verb to take its izenkei form (here: けれ from けり). Marks the nobles' forceful assertion."},
        {"jp":"〜つべく","reading":"tsubeku","note":"つ (perfective) + べく (probability, adverbial). 引き出でつべくなりゆく = 'it was becoming such that [the Yang Guifei comparison] would inevitably be brought up.' Strong near-certainty."},
    ],
}'''

# ── ch1-i-4 ──────────────────────────────────────────────────────────────────
pages["ch1-i-4"] = r'''PAGE = {
    "id": "ch1-i-4",
    "section_label": "I. The Emperor and Kiritsubo (4)",
    "section_label_jp": "帝と桐壺更衣",
    "intro": "",
    "passages": [{"jp": '<span class="word" data-gloss="chichi">父</span>の<span class="word" data-gloss="dainagon">大納言</span>は亡くなりて、母<span class="word" data-gloss="kita">北の方</span>なむ<span class="word" data-gloss="inishie">いにしへ</span>の人の<span class="word" data-gloss="yoshiaru">よしある</span>にて、親うち具し、さしあたりて世のおぼえはなやかなる御方がたにもいたう劣らず、なにごとの儀式をももてなしたまひけれど、とりたててはかばかしき後見しなければ、事ある時は、なほ<span class="word" data-gloss="yoridokoro">拠り所</span>なく<span class="word" data-gloss="kbosoge2">心細げなり</span>。',
      "en": "Her father, the Lord Lieutenant of the Province, was dead. Her mother, a woman of good family, had done her best to give the girl a training in all the accomplishments usual at Court, so that though her position was not of the first brilliance, none could find fault with her breeding. But she had no strong support in the world, and whenever it came to a question of precedence in some matter of Court etiquette, she was invariably thrust aside."}],
    "glosses": {
        "chichi": {"word":"父","reading":"chichi","def":"Father. Kiritsubo's father (a Grand Counselor) died before the story begins, leaving her without the political backing other ladies possessed.","grammar":"Plain noun — not the honorific 御父 used for imperial figures. The absent father is the structural explanation for Kiritsubo's vulnerability."},
        "dainagon": {"word":"大納言","reading":"dainagon","def":"Grand Counselor — a high advisory rank, below Minister (大臣) but above Middle Counselor (中納言). High enough that a daughter could theoretically become Empress; not high enough to protect Kiritsubo without him.","grammar":"Compound: 大 (great) + 納言 (counselor). A senior court rank. Historical records confirm daughters of 大納言 could become Empresses — Kiritsubo's tragedy is not rank itself but her father's death."},
        "kita": {"word":"北の方","reading":"kita no kata","def":"The principal wife; 'the lady of the north [quarters].' A Heian conventional term for a nobleman's main wife — the north wing of the mansion was traditionally her residence.","grammar":"Compound: 北 (north) + の + 方. The なむ particle following marks her as the key subject with emphasis: 'It was her mother, you see…'"},
        "inishie": {"word":"いにしへ","reading":"inishie","def":"The old days; ancient times. Modifying よしある: 'being of ancient refined lineage.' The family has distinguished old blood even though current political power has waned.","grammar":"Classical noun for 'the past/old times,' often nostalgic. Establishes that Kiritsubo's mother has genuine breeding."},
        "yoshiaru": {"word":"よしある","reading":"yoshiaru","def":"Having refinement; being of good breeding; possessing taste and elegance. よし = cultured quality.","grammar":"Rentaikei of よしあり. 同格構文: いにしへの人 and よしある are both descriptors of the mother — 'a person of the old style who had refinement.'"},
        "yoridokoro": {"word":"拠り所","reading":"yoridokoro","def":"Support; something firm to rely on. 拠り所なく = 'having no one to rely on.' Without a father or powerful backing, Kiritsubo has no support in moments of crisis.","grammar":"Compound: 拠る (to rely on) + 所 (place/thing). なく: adverbial negative."},
        "kbosoge2": {"word":"心細げなり","reading":"kokorobosogenari","def":"Appears lonely; seems forlorn. げ marks outward appearance, not inner state. Kiritsubo is described throughout through others' perception, not direct interior access.","grammar":"心細し + げ (appearance suffix) + なり (copula). Second use of this phrasing in the chapter — consistency signals a characteristic narratorial pattern."},
    },
    "grammar_notes": [
        {"jp":"なむ (係助詞)","reading":"namu","note":"Emphatic topic-marking particle. 母北の方なむ = 'It was her mother, you see…' Draws attention to the subject and marks an explanation or elaboration."},
        {"jp":"同格構文","reading":"dōkaku kōbun","note":"Appositive construction: two noun phrases both describing the same referent. いにしへの人のよしある: both いにしへの人 and よしある describe the mother simultaneously."},
        {"jp":"〜しなければ","reading":"shinakereba","note":"Classical conditional negative: 'since there was no [X].' はかばかしき後見しなければ = 'since there was no firm backing.' し here is the emphatic particle, not the verb す."},
    ],
}'''

# ── ch1-ii-1 ─────────────────────────────────────────────────────────────────
pages["ch1-ii-1"] = r'''PAGE = {
    "id": "ch1-ii-1",
    "section_label": "II. The Birth of Genji",
    "section_label_jp": "源氏の誕生",
    "intro": "",
    "passages": [{"jp": '<span class="word" data-gloss="maeseno">前の世</span>にも御契りや深かりけむ、世になく<span class="word" data-gloss="kiyora">清らなる</span><span class="word" data-gloss="tamano">玉の男御子</span>さへ生まれたまひぬ。「<span class="word" data-gloss="itsushika">いつしか</span>」と心もとながらせたまひて、急ぎ参らせて御覧ずるに、めづらかなる<span class="word" data-gloss="chigo">稚児</span>の御容貌なり。',
      "en": "Perhaps because of their bond in some earlier life, a son was born to them who shone with a supernatural lustre; and the Emperor, unable to wait for the days to pass, had him brought to the Palace before the customary time. He proved to be an unusually beautiful child."}],
    "glosses": {
        "maeseno": {"word":"前の世","reading":"mae no yo","def":"A previous life; a prior existence in the Buddhist cycle of rebirth. Bonds forged in past lives shape one's current relationships — central to the Heian Buddhist worldview and to Genji's understanding of fate.","grammar":"前 (before/previous) + の + 世 (life/world/age). にも御契りや深かりけむ: 'perhaps even in a previous life their bond was deep.' や + けむ expresses gentle conjecture."},
        "kiyora": {"word":"清らなる","reading":"kiyoranaru","def":"Splendidly beautiful; radiantly pure. 清ら is described in classical dictionaries as a level above 清げ — the highest register of natural beauty. Applied here to the newborn Genji.","grammar":"Rentaikei of 清らなり (ナリ-adjective). Modifies the whole noun phrase 玉の男御子."},
        "tamano": {"word":"玉の男御子","reading":"tama no onoko miko","def":"A jewel-like male imperial child. 玉 (tama) = jewel/gem, often associated with 魂 (soul) — suggesting sacred brilliance as well as physical beauty.","grammar":"玉 + の + 男御子. さへ following means 'even' — 'even a male child was born,' marking this as surprisingly fortunate given Kiritsubo's precarious position."},
        "itsushika": {"word":"いつしか","reading":"itsushika","def":"When? (expressing impatient anticipation). A fragment representing the Emperor's eager interior thought. Births took place away from the palace due to ritual pollution taboo — he waits at court.","grammar":"Classical expression of impatient longing. The し is emphatic. One-word fragment captures restless longing."},
        "chigo": {"word":"稚児","reading":"chigo","def":"An infant; a young child. めづらかなる稚児の御容貌 = 'a splendidly remarkable childish form.' Genji's beauty is immediately extraordinary.","grammar":"Noun for an infant. 御容貌 (go-katachi): honorific term for appearance. めづらかなる: rentaikei of めづらかなり (splendid/remarkable)."},
    },
    "grammar_notes": [
        {"jp":"〜けむ","reading":"kemu","note":"Conjectural past auxiliary: 'perhaps [it] was.' 御契りや深かりけむ = 'perhaps their bond was deep [in a past life].' や + けむ adds a wondering quality."},
        {"jp":"さへ","reading":"sahe","note":"Additive particle: 'even; also.' 男御子さへ = 'even a male child [was born].' Marks the birth as especially fortunate given Kiritsubo's situation."},
        {"jp":"〜たまひぬ","reading":"tamahinu","note":"Honorific + perfective ぬ: 'has [honorably] been born.' ぬ (nu) marks a completed, definitive event."},
    ],
}'''

# ── ch1-ii-2 ─────────────────────────────────────────────────────────────────
pages["ch1-ii-2"] = r'''PAGE = {
    "id": "ch1-ii-2",
    "section_label": "II. The Birth of Genji (2)",
    "section_label_jp": "源氏の誕生",
    "intro": "",
    "passages": [{"jp": '一の皇子は、<span class="word" data-gloss="udaijin">右大臣</span>の女御の御腹にて、寄せ重く、「疑ひなき<span class="word" data-gloss="maukenokimi">儲の君</span>」と、世にもてかしづききこゆれど、この<span class="word" data-gloss="nihohi">御にほひ</span>には並びたまふべくもあらざりければ、おほかたのやむごとなき御思ひにて、この君をば、<span class="word" data-gloss="watakushi">私物</span>に思ほしかしづきたまふこと<span class="word" data-gloss="kagiri">限りなし</span>。',
      "en": "The First Prince, whose mother was a Lady of the Bedchamber, the daughter of the Minister of the Right, was a child whom all the world agreed in thinking that nothing could prevent from one day becoming Heir Apparent. But the new prince surpassed his elder brother in beauty as completely as he surpassed other children; and the Emperor, though he treated the elder with all proper affection, could not hide the delight he took in his youngest son."}],
    "glosses": {
        "udaijin": {"word":"右大臣","reading":"udaijin","def":"Minister of the Right — one of the two highest government posts. The First Prince's maternal grandfather, giving that child decisive political backing that Genji entirely lacks.","grammar":"Compound: 右 (right) + 大臣 (great minister). The political contrast is the chapter's heart: First Prince = backed by the most powerful minister; Genji = backed only by the Emperor's private love."},
        "maukenokimi": {"word":"儲の君","reading":"mōke no kimi","def":"The designated heir; the Crown Prince designate. A Chinese-derived term for the one prepared for succession. The First Prince is publicly acknowledged as the future Emperor.","grammar":"儲 (prepare for succession) + の + 君 (lord). The contrast: First Prince = publicly celebrated as future Emperor; Genji = Emperor's private treasure (私物)."},
        "nihohi": {"word":"御にほひ","reading":"go-nihohi","def":"Beauty; radiance; brilliance. にほひ can mean scent, but in the Genji it typically refers to extraordinary physical beauty. The First Prince simply cannot match Genji's supernatural quality.","grammar":"御 (honorific) + にほひ. この御にほひには並びたまふべくもあらざりければ: 'since there was simply no way [the First Prince] could compare with this beauty.'"},
        "watakushi": {"word":"私物","reading":"watakushimono","def":"Something private; one's own personal [affair/treasure]. Contrasted with おほかたのやむごとなき御思ひ (official public regard for the First Prince) — the chapter's defining political tension.","grammar":"私 (private) + 物 (thing). The distinction public/official (おほかた) vs. private (私物) recurs throughout early Genji. The Emperor's public duty is to honor the First Prince; his private heart belongs entirely to Genji."},
        "kagiri": {"word":"限りなし","reading":"kagiri nashi","def":"Without limit; boundless. 限り is a leitmotif throughout this chapter — usually marking constraints blocking the Emperor. Here, uniquely, it marks freedom: his private love for Genji has no 限り.","grammar":"限り (limit/constraint) + なし (non-existence). The word's positive use here contrasts sharply with its constant negative uses elsewhere in the chapter."},
    },
    "grammar_notes": [
        {"jp":"〜べくもあらざりければ","reading":"bekumo arazarikere ba","note":"べく (possibility, adverbial) + も + あらざり (not being) + ければ (because): 'because there was simply no way that [X] could [Y].' Strong negative potential-causal."},
        {"jp":"おほかたの〜にて","reading":"ōkata no…nite","note":"おほかた = publicly, in broad terms. Combined with やむごとなき御思ひ = official regard. Contrasts with 私物 (private) in the same sentence."},
        {"jp":"〜をば","reading":"woba","note":"Emphatic topic marker: を + は → をば. この君をば = 'as for this child [by contrast]…' Marks emphatic contrast with the First Prince."},
    ],
}'''

# ── ch1-iii ───────────────────────────────────────────────────────────────────
pages["ch1-iii"] = r'''PAGE = {
    "id": "ch1-iii",
    "section_label": "III. Genji Turns Three",
    "section_label_jp": "源氏三歳",
    "intro": "",
    "passages": [{"jp": 'この御子三つになりたまふ年、<span class="word" data-gloss="hakamagi">御袴着</span>のこと一の宮のたてまつりしに劣らず、内蔵寮、納殿の物を尽くして、<span class="word" data-gloss="imijuu">いみじうせさせたまふ</span>。それにつけても、世の誹りのみ多かれど、この御子の<span class="word" data-gloss="oyasuge">およすげ</span>もておはする御容貌・心ばへ<span class="word" data-gloss="arigataku">ありがたく</span>めづらしきまで見えたまふを、え嫉みあへたまはず。<span class="word" data-gloss="monokoro">ものの心知り</span>たまふ人は、「かかる人も世に出でおはするものなりけり」と、<span class="word" data-gloss="asamashiki">あさましき</span>まで目をおどろかしたまふ。',
      "en": "When the child was three years old the Putting-on of the Trousers took place, no less magnificent than the Heir Apparent's ceremony. The Emperor was obliged to consider public opinion, and though he regretted it, he thought it best that the lavish display of Imperial favour should continue. But the young prince had grown more beautiful than ever, and was indeed so wonderful a creature that people were actually alarmed, and thought it more safe to regard him as a public treasure than merely as a private possession."}],
    "glosses": {
        "hakamagi": {"word":"御袴着","reading":"go-hakamagi","def":"The Donning of the Trousers ceremony — a Heian coming-of-age rite for children (ages 3-7), forerunner of the modern Shichi-Go-San festival. By ensuring Genji's ceremony rivals the First Prince's, the Emperor makes his private preference dangerously public.","grammar":"御 + 袴 (hakama/trousers) + 着 (wearing). 一の宮のたてまつりしに劣らず: 'no less [magnificent] than the one carried out for the First Prince.'"},
        "imijuu": {"word":"いみじうせさせたまふ","reading":"imijuu sesasetamahu","def":"Made [it] magnificently; carried [it] out with extraordinary splendor. いみじ = intense/extreme (positive here, though its etymology in 忌み often gives it an ominous tinge).","grammar":"いみじう (intensely) + せ (causative RY) + させ (honorific causative) + たまふ (honorific). The double causative せさせ is a common honorific construction for imperial actions."},
        "oyasuge": {"word":"およすげ","reading":"oyasuge","def":"Growing up; maturing. Genji's growing beauty and grace are so extraordinary that even his critics cannot maintain contempt.","grammar":"Compound verb stem: およすく (to grow up). もておはする: 'continuing to develop' — もて + おはす (honorific いる), describing gradual ongoing maturation."},
        "arigataku": {"word":"ありがたく","reading":"arigataku","def":"Rare; extraordinary; hard to find in this world. ありがたく + めづらしきまで = 'to a degree that was rare and wonderful.' The child's qualities exceed what seems naturally possible.","grammar":"Adverbial form (-く) of ありがたし (rare, extraordinary — from あり = exist + がたし = difficult). Before its modern narrowing to 'grateful.'"},
        "monokoro": {"word":"ものの心知り","reading":"mono no kokoro shiri","def":"Knowing the heart of things; genuine discernment and taste. Contrasted with the jealous majority. Those who truly understand beauty recognize Genji immediately.","grammar":"ものの心 (the heart/essence of things) + 知り (knowing). A phrase for aesthetic and moral discernment. The people who can appreciate Genji are 'those who know' — the Heian category of the genuinely cultivated."},
        "asamashiki": {"word":"あさましき","reading":"asamashiki","def":"Astonishing; shocking to the point of awe. Here: the discerning observers are struck with stunned wonder — 'can such a person actually exist in this world?'","grammar":"Rentaikei of あさまし. Can be positive (awed astonishment) or negative (shocked disapproval) — context determines. Here clearly positive: cultivated observers are struck with wonder."},
    },
    "grammar_notes": [
        {"jp":"え〜あへたまはず","reading":"e…ahe tamaHazu","note":"え (potential negative) + あへず (cannot do completely/thoroughly) + たまはず (negative honorific). え嫉みあへたまはず = 'could not bring themselves to despise [him] completely.' あへず adds the nuance of inability to fully follow through."},
        {"jp":"〜ものなりけり","reading":"mono narikeri","note":"Exclamatory realization: 'so such [things/people] do exist!' もの + なりけり combines the generalizing もの with retrospective けり to express amazed discovery. A characteristic Heian expression of surprised recognition."},
    ],
}'''

# ── ch1-iv-1 ─────────────────────────────────────────────────────────────────
pages["ch1-iv-1"] = r'''PAGE = {
    "id": "ch1-iv-1",
    "section_label": "IV. The Illness and Death of Kiritsubo (1)",
    "section_label_jp": "桐壺の死",
    "intro": "",
    "passages": [{"jp": 'その年の夏、<span class="word" data-gloss="miyasudo">御息所</span>、はかなき心地にわづらひて、<span class="word" data-gloss="makade">まかで</span>なむとしたまふを、<span class="word" data-gloss="itoma">暇</span>さらに許させたまはず。年ごろ、常の<span class="word" data-gloss="atsushi2">篤しさ</span>になりたまへれば、御目馴れて、「なほしばしこころみよ」とのみのたまはするに、日々に<span class="word" data-gloss="omori">重り</span>たまひて、ただ五六日のほどにいと弱うなれば、母君泣く泣く<span class="word" data-gloss="sou">奏して</span>、まかでさせたてまつりたまふ。かかる折にも、あるまじき<span class="word" data-gloss="haji">恥</span>もこそと心づかひして、御子をば留めたてまつりて、忍びてぞ出でたまふ。',
      "en": "The following summer it became apparent that her health was seriously impaired. She wished to retire from the Palace, but the Emperor would not hear of it. For years now she had been ill so continuously that he had grown accustomed to it, and merely said 'Wait a little while.' But day by day she grew worse; and though it was only some five or six days since she had taken to her bed, she was now so desperately ill that her mother came to the Palace and with many tears begged that she might be allowed to go home. Even in such an hour she did not forget to think what misfortune such a departure might bring upon her, and it was secretly, leaving Genji behind, that she slipped away."}],
    "glosses": {
        "miyasudo": {"word":"御息所","reading":"miyasudokoro","def":"Haven; a woman who has borne a child to an Emperor or Heir Apparent. This is the first time Kiritsubo is called by this title — earned by bearing Genji. Marks a shift in her narrative status.","grammar":"御 + 息 (breath/life/child) + 所 (place/person). A specific Heian title. The change of address signals time has passed since Genji's birth."},
        "makade": {"word":"まかで","reading":"makade","def":"To leave [a high-status location]; to withdraw from the palace. まかでなむとす = 'attempted to leave the palace.'","grammar":"Ren'yōkei of まかづ. A verb for departure from an exalted place. なむとす = ようとする (modern), indicating intention/attempt. The を that follows marks the Emperor's refusal as a response."},
        "itoma": {"word":"暇","reading":"itoma","def":"Permission to leave; leave of absence. 暇を許す = to grant permission to depart. さらに許させたまはず: 'would not permit [her departure] at all.'","grammar":"Noun. さらに + negative = 'not at all, absolutely not.' 許させたまはず: causative させ + honorific たまは + negative ず."},
        "atsushi2": {"word":"篤しさ","reading":"atsushisa","def":"Seriousness of illness; grave condition. 常の篤しさになりたまへれば = 'because she had regularly become gravely ill' — the Emperor has grown desensitized to her deterioration.","grammar":"Noun form of 篤し. 常の篤しさになりたまへれば: 御目馴れて follows — the conditional ば marks this as the reason for his complacency."},
        "omori": {"word":"重り","reading":"omori","def":"To grow worse; to become heavier [in illness]. 日々に重りたまひて = 'growing worse day by day.'","grammar":"Ren'yōkei of 重る (to grow heavy/worse). 日々に = 'day by day.' たまひ: honorific for Kiritsubo — even in dying, she receives the narrator's honorific voice."},
        "sou": {"word":"奏して","reading":"sōshite","def":"To petition [the Emperor]; to speak humbly to the Emperor. 奏す is reserved for addresses to the Emperor. Kiritsubo's mother petitions him in tears.","grammar":"Te-form of 奏す — a specific humble verb for addressing the Emperor. Distinct from 申す (used for other superiors)."},
        "haji": {"word":"恥","reading":"haji","def":"Disgrace; shame. あるまじき恥もこそ = 'fearing there would be an impermissible disgrace.' Kiritsubo worries about the dirty tricks jealous ladies might play on her.","grammar":"Noun. もこそ: particle sequence expressing apprehension about a potential bad outcome. あるまじき = 'impermissible' (rentaikei of negative べし)."},
    },
    "grammar_notes": [
        {"jp":"〜なむとす","reading":"namu to su","note":"Intentional auxiliary: 'attempts to; intends to.' まかでなむとす = 'attempts to leave.' Equivalent of modern ようとする."},
        {"jp":"もこそ","reading":"mo koso","note":"Apprehensive particle sequence: 'fearing that [X] might happen.' あるまじき恥もこそ = 'worrying that an impermissible disgrace might occur.'"},
        {"jp":"忍びてぞ","reading":"shinobite zo","note":"忍ぶ (to do secretly) + ぞ (emphatic). 忍びてぞ出でたまふ = 'departed in secret.' Paradoxically, this 'secret' departure is followed immediately by a scene between Kiritsubo and the Emperor."},
    ],
}'''

# ── ch1-iv-2 ─────────────────────────────────────────────────────────────────
pages["ch1-iv-2"] = r'''PAGE = {
    "id": "ch1-iv-2",
    "section_label": "IV. The Illness and Death of Kiritsubo (2)",
    "section_label_jp": "桐壺の死",
    "intro": "",
    "passages": [{"jp": '<span class="word" data-gloss="kagiri2">限り</span>あれば、さのみもえ留めさせたまはず、御覧じだに送らぬ<span class="word" data-gloss="obotsu">おぼつかなさ</span>を、言ふ方なく思ほさる。いとにほひやかにうつくしげなる人の、いたう<span class="word" data-gloss="omoyase">面痩せて</span>、いとあはれとものを思ひしみながら、言に出でても聞こえやらず、あるかなきかに<span class="word" data-gloss="kieru">消え入り</span>つつものしたまふを御覧ずるに、来し方行く末思し召されず、よろづのことを泣く泣く<span class="word" data-gloss="chigiri">契り</span>のたまはすれど、御いらへもえ聞こえたまはず、まみなどもいとたゆげにて、いとどなよなよと、我かの気色にて臥したれば、いかさまにと思し召しまどはる。',
      "en": "There were rules; he could not keep her. Even to see her off was denied him, and he lay helpless, tortured by his impotence. She was very beautiful even now, though so worn and gaunt; and looking at her gentle face as she lay there unable to speak, he thought of all the years they had been together and all they had been to one another, and terror and anguish possessed him. He made her all manner of promises, but she lay there seeming scarcely to understand what he said; and he could see that she was suffering greatly."}],
    "glosses": {
        "kagiri2": {"word":"限り","reading":"kagiri","def":"Limit; rule; constraint. The chapter's keyword — here referring to court propriety and Buddhist ritual law. The Emperor cannot keep her, cannot even see her off.","grammar":"Noun. 限りあれば = 'because there were rules.' さのみもえ留めさせたまはず: 'could not make a great effort to keep [her].' え〜ず: potential negative."},
        "obotsu": {"word":"おぼつかなさ","reading":"obotsukanasa","def":"Helpless worry; the anxiety of uncertainty. 御覧じだに送らぬおぼつかなさ = 'the helpless unease of not even being able to see her off.'","grammar":"Noun form of おぼつかなし (uncertain, anxious). だに = 'even' (minimum condition). 御覧じだに送らぬ: 'not even seeing [her] off.'"},
        "omoyase": {"word":"面痩せて","reading":"omoyasete","def":"To become gaunt in the face; to have one's face thin with illness. いたう面痩せて = 'her face very gaunt.'","grammar":"Te-form of 面痩す: 面 (face) + 痩す (to waste away). いたう = いたく (severely). The te-form connects to the following clause."},
        "kieru": {"word":"消え入り","reading":"kierie","def":"To fade away; to vanish; to expire gradually. あるかなきかに消え入りつつ = 'fading in and out as if half-alive.' One of the most delicate Heian phrases for the threshold between life and death.","grammar":"Compound: 消ゆ (to fade) + 入る (to enter/go into). つつ: continuous/repeated action — she repeatedly fades. あるかなきか: 'alive or not alive' — a Heian idiom for the threshold state."},
        "chigiri": {"word":"契り","reading":"chigiri","def":"Pledge; vow. Also: bond, destined tie. よろづのことを泣く泣く契りのたまはする = 'making all manner of pledges in tears.' The same word used earlier for their past-life bond (前の世にも御契りや).","grammar":"Noun/verb form of 契る (to pledge, make a vow). The repetition of 契り connects this deathbed moment to the Buddhist framework of past-life bonds."},
    },
    "grammar_notes": [
        {"jp":"あるかなきか","reading":"aruka naika","note":"'Alive or not alive; barely alive.' A classical idiom for the threshold between consciousness and death. Literally: 'is [she] there or not there?'"},
        {"jp":"来し方行く末","reading":"kishi kata yuku sue","note":"'The way one has come and the way one will go' — the past and future. 来し方行く末思し召されず: 'he could not think of past or future.' Total disorientation."},
        {"jp":"いかさまにと","reading":"ikasama ni to","note":"'In what manner; what will become of [her].' と marks the indirect content of his thought; まどはる is the spontaneous passive of まどふ (to be confused)."},
    ],
}'''

# ── ch1-iv-3 ─────────────────────────────────────────────────────────────────
pages["ch1-iv-3"] = r'''PAGE = {
    "id": "ch1-iv-3",
    "section_label": "IV. The Illness and Death of Kiritsubo (3)",
    "section_label_jp": "桐壺の死",
    "intro": "",
    "passages": [{"jp": '<span class="word" data-gloss="teguruma">輦車</span>の宣旨などのたまはせても、また入らせたまひて、さらにえ許させたまはず。限りあらむ道にも、後れ先立たじと、契らせたまひけるを。<br>〔桐壺帝〕「さりとも、うち捨てては、え行きやらじ」とのたまはするを、女もいといみじと、見たてまつりて、<br>〔桐壺更衣〕「<em>限りとて 別るる道の 悲しきに いかまほしきは 命なりけり</em><br>いとかく思ひたまへましかば」<br>と、息も絶えつつ、聞こえまほしげなることはありげなれど、いと苦しげにたゆげなれば、かくながら、ともかくもならむを御覧じはてむと思し召すに、「今日始むべき祈りども、さるべき人びとうけたまはれる、今宵より」と、聞こえ急がせば、わりなく思ほしながらまかでさせたまふ。',
      "en": "He had given the order for her hand-cart, but even so he went back once more into the room and could not bring himself to let her go. He had always said that, come what might, he would not let death part them; and now that the moment of parting seemed at hand, he was beside himself with grief. 'Even so, I cannot believe you will leave me,' he said; and she, deeply moved at the sight of him, recited the poem: 'That this journey is my last — this I knew; yet when the moment came, how strange to find that I still clung to life!' 'And I had thought…' she began, but her breath gave out, and she seemed to be suffering so greatly that he longed to stay by her to the end, but was at last prevailed upon to go, hearing that the priests who were to read prayers that night were already assembled."}],
    "glosses": {
        "teguruma": {"word":"輦車","reading":"teguruma","def":"A hand-pulled cart. The honor of leaving the palace in a hand cart was restricted to higher-ranking women — the Emperor grants Kiritsubo this honor as a final gesture.","grammar":"輦 (imperial conveyance) + 車 (cart). 宣旨 = imperial decree/order. The Emperor issues the order, then goes back inside and cannot release her — a vivid image of his helplessness against 限り."},
        "poem": {"word":"限りとて 別るる道の 悲しきに いかまほしきは 命なりけり","reading":"kagiri tote / wakaruru michi no / kanashiki ni / ikamahoshiki wa / inochi narikeri","def":"'This is the end, so I've been told — yet on this sad road of parting, I realize that what I want to live is life.' Kiritsubo's only poem. She speaks of clinging to life even knowing it is over.","grammar":"31-syllable waka (5-7-5-7-7). いかまほしき = '[that which I] want to go on living' — いく + まほし (desiderative suffix) + き (rentaikei). なりけり: exclamatory realization. She trails off before finishing."},
    },
    "grammar_notes": [
        {"jp":"限りあらむ道","reading":"kagiri aran michi","note":"'The road that has a limit' — a euphemism for the road of death. 限りあらむ道にも、後れ先立たじ: the Emperor had pledged not to go before or after her even in death. Uses the chapter's keyword."},
        {"jp":"〜まほし","reading":"mahoshi","note":"Desiderative suffix: 'want to [verb].' いかまほしきは命なりけり: 'what I want to live on is — life itself.' Classical equivalent of modern たい."},
        {"jp":"わりなく","reading":"warinaku","note":"Helplessly; despite one's feelings. わりなく思ほしながら = 'feeling helpless [and pained] while.' The Emperor is finally moved to let her go against his will."},
    ],
}'''

# ── ch1-iv-4 ─────────────────────────────────────────────────────────────────
pages["ch1-iv-4"] = r'''PAGE = {
    "id": "ch1-iv-4",
    "section_label": "IV. The Illness and Death of Kiritsubo (4)",
    "section_label_jp": "桐壺の死",
    "intro": "",
    "passages": [{"jp": '御胸つとふたがりて、つゆ<span class="word" data-gloss="madoroma">まどろま</span>れず、<span class="word" data-gloss="akashikane">明かしかね</span>させたまふ。御使の行き交ふほどもなきに、なほいぶせさを限りなくのたまはせつるを、「<span class="word" data-gloss="yonaka">夜中</span>うち過ぐるほどになむ、絶えはてたまひぬる」とて泣き騒げば、御使もいとあへなくて帰り参りぬ。<span class="word" data-gloss="kikos">聞こし召す</span>御心まどひ、何ごとも思し召しわかれず、籠もりおはします。',
      "en": "His heart was so heavy that, despite himself, he kept dozing off, and the night seemed endless. At last a messenger came back from the house. It was too soon for any news of importance to have arrived, and the Emperor was still sending messages to enquire how she did, when word was brought that she had passed away in the night. He was utterly overwhelmed with grief. He shut himself up in his room and would see no one."}],
    "glosses": {
        "madoroma": {"word":"まどろま","reading":"madoroma","def":"To doze; to fall into a light sleep. つゆまどろまれず = 'could not doze even a little.' The Emperor lies awake all night with grief and anxiety.","grammar":"Mizenkei of まどろむ (to doze). つゆ + negative = 'not at all, not even a little.' られず: the ら is the spontaneous passive (自発) — 'could not [find himself] dozing.'"},
        "akashikane": {"word":"明かしかね","reading":"akashikane","def":"To have difficulty waiting for dawn; to find the night unbearably long. Summer nights are short — even a short night seems endless.","grammar":"Ren'yōkei of 明かしかぬ (from 明かす: to pass the night, + かぬ: to be unable to). させたまふ: honorific for the Emperor's state."},
        "yonaka": {"word":"夜中","reading":"yonaka","def":"The middle of the night; midnight. 夜中うち過ぐるほどになむ、絶えはてたまひぬる = 'past the middle of the night, she drew her last breath.' The death is reported in a subordinate clause, mid-sentence.","grammar":"夜 (night) + 中 (middle). 絶えはてたまひぬる: 絶ゆ (to expire) + はつ (to finish completely) + たまひ (honorific) + ぬる (perfective rentaikei, in speech)."},
        "kikos": {"word":"聞こし召す","reading":"kikosiMesu","def":"To hear — the most elevated honorific form for hearing, used only for the Emperor. 聞こし召す御心まどひ = 'the confusion of [his] heart upon hearing [this news].'","grammar":"Elevated honorific for 聞く, reserved for the Emperor. 御心まどひ stands without a clear verb — commentators suggest this adds emotional force through syntactic incompleteness."},
    },
    "grammar_notes": [
        {"jp":"絶えはてたまひぬる","reading":"taehateTamahInuru","note":"絶ゆ (to expire) + はつ (to completely finish) + たまひ (honorific) + ぬる (perfective rentaikei). Three layers of completion. Even in death Kiritsubo receives the narrator's honorific voice."},
        {"jp":"いとあへなくて","reading":"ito ahenakute","note":"あへなし = helpless, at a loss; often used in response to death or someone entering religious orders. The messenger returns stricken, with nothing to do or say. Kern notes this hints at the reader's expected reaction too."},
        {"jp":"籠もりおはします","reading":"komori ohasimasu","note":"To shut oneself away; to withdraw into seclusion. 籠もる + おはします (exalted honorific for いる). The Emperor's total retreat is his first response to grief — a Heian aristocratic pattern."},
    ],
}'''

# ── ch1-v-1 ──────────────────────────────────────────────────────────────────
pages["ch1-v-1"] = r'''PAGE = {
    "id": "ch1-v-1",
    "section_label": "V. Kiritsubo's Funeral (1)",
    "section_label_jp": "桐壺の葬儀",
    "intro": "",
    "passages": [{"jp": '御子は、かくてもいと御覧ぜまほしけれど、かかるほどにさぶらひたまふ、<span class="word" data-gloss="reinaki">例なき</span>ことなれば、まかでたまひなむとす。何事かあらむとも思したらず、さぶらふ人びとの泣きまどひ、主上も御涙のひまなく流れおはしますを、あやしと見たてまつりたまへるを、よろしきことにだに、かかる<span class="word" data-gloss="wakare">別れ</span>の悲しからぬはなきわざなるを、ましてあはれに言ふかひなし。',
      "en": "Though he longed to keep Genji with him, the Emperor felt that, in the general desolation, it would be better for the child not to be there; and so Genji was sent back to his own apartments. He was too young to understand what had happened, but he could see that everyone was weeping, and was vaguely frightened. Even in happy times a parting is sad; how much more so when, as now, it was the Emperor who wept!"}],
    "glosses": {
        "reinaki": {"word":"例なき","reading":"reinaki","def":"Without precedent; no example of this existing. かかるほどにさぶらひたまふ例なきこと = 'there being no precedent for [a child] remaining in attendance during such a time.' Ritual pollution of death bars Genji from the palace.","grammar":"例 (precedent) + なき. The concept of 例 as historical precedent has run through the chapter — now there is no 例 that allows Genji to stay. Another 限り blocking the Emperor from what he wants."},
        "wakare": {"word":"別れ","reading":"wakare","def":"Parting; separation. かかる別れの悲しからぬはなきわざなるを = 'even in ordinary partings there is none that is not sad.' The narrator's aside deepens the pathos.","grammar":"Noun form of 別る (to separate). よろしきことにだに: 'even in ordinary circumstances.' だに = 'even.' The narrator uses general reflection to heighten the particular."},
    },
    "grammar_notes": [
        {"jp":"何事かあらむとも思したらず","reading":"nanigoto ka aran tomo omohositarazu","note":"'Not understanding what was happening.' 何事かあらむ: 'what sort of thing [this] might be.' とも思したらず: 'not [even] thinking [about it].' Genji is too young to understand — his bafflement makes the scene more poignant."},
        {"jp":"言ふかひなし","reading":"iu kahi nashi","note":"'Beyond what words are worth; impossible to express.' A classical formula for inexpressible emotion. The narrator's explicit admission of inadequacy heightens rather than diminishes the emotion."},
    ],
}'''

# ── ch1-v-2 ──────────────────────────────────────────────────────────────────
pages["ch1-v-2"] = r'''PAGE = {
    "id": "ch1-v-2",
    "section_label": "V. Kiritsubo's Funeral (2)",
    "section_label_jp": "桐壺の葬儀",
    "intro": "",
    "passages": [{"jp": '<span class="word" data-gloss="kagiri3">限り</span>あれば、例の作法に修めたてまつるを、母北の方、同じ<span class="word" data-gloss="kemuri">煙</span>にのぼりなむと、泣きこがれたまひて、御送りの女房の車に慕ひ乗りたまひて、<span class="word" data-gloss="otagi">愛宕</span>といふ所にいといかめしうその作法したるに、おはし着きたる心地、いかばかりかはありけむ。「むなしき御骸を見る見る、なほおはするものと思ふが、いとかひなければ、灰になりたまはむを見たてまつりて、今は亡き人と、<span class="word" data-gloss="hitaburu">ひたぶるに</span>思ひなりなむ」と、さかしうのたまひつれど、<span class="word" data-gloss="marobi">車よりも落ちぬべうまろびたまへば</span>、さは思ひつかしと、人々もてわづらひきこゆ。',
      "en": "The funeral rites were performed according to the custom of the time, and so all was soon over. The mother of the dead lady had asked permission to go to the ceremony, and arrived just as it was at its height. 'It is all so strange and terrible,' she said; 'I thought I could not believe she was really dead till I saw her lying there. Yet now I feel I shall not wholly believe it till I have seen the smoke of the burning.' So she went to Toribe Moor, where the business was transacted and wept so bitterly that her ladies feared she had gone out of her mind."}],
    "glosses": {
        "kagiri3": {"word":"限り","reading":"kagiri","def":"Rules; prescribed rites. 限りあれば、例の作法に = 'because there were rules, according to the customary rites.' The final appearance of the chapter's keyword: even in death, 限り governs.","grammar":"Kern reads 例の作法 ('customary rites') as the narrator's pointed comment — Kiritsubo receives only what her rank entitles her to, nothing more."},
        "kemuri": {"word":"煙","reading":"kemuri","def":"Smoke; the smoke of cremation. 同じ煙にのぼりなむ = 'I wish to rise on the same smoke' — to die and be cremated with her daughter.","grammar":"泣きこがれたまひて: 泣く (weep) + こがれる (yearn/smolder) — a 縁語 (associated word) with 煙 (smoke), since こがれる can mean to be consumed by fire. Intentional poetic resonance."},
        "otagi": {"word":"愛宕","reading":"otagi","def":"Toribeno; the cremation ground northeast of the Heian capital. おはし着きたる心地、いかばかりかはありけむ = 'what must her feelings have been when she arrived there?' The narrator asks rather than tells.","grammar":"いかばかりかはありけむ: 'how much [feeling] must there have been?' — a rhetorical question inviting the reader's imagination."},
        "hitaburu": {"word":"ひたぶるに","reading":"hitaburuni","def":"Earnestly; wholeheartedly; resolutely. ひたぶるに思ひなりなむ = 'let me earnestly come to believe [she is dead].' The mother resolves to witness the cremation to force herself to accept reality.","grammar":"Adverb: ひたぶる = wholehearted, single-minded. 思ひなりなむ: 思ひ + なる (to become) + なむ (volitional). Her stated composure (さかしうのたまひつれど) immediately collapses."},
        "marobi": {"word":"車よりも落ちぬべうまろびたまへば","reading":"kuruma yori mo ochinu beu marobiTamaHeba","def":"'Since she stumbled and nearly fell from the cart.' まろぶ = to stumble, tumble. The mother's stated composure instantly dissolves into physical collapse.","grammar":"落ちぬべう: 落ちぬ + べう (probability, adverbial): 'on the verge of falling.' まろびたまへば: + ば (because/since). さは思ひつかし: 'I thought so!' — the ladies' dry, unsurprised response."},
    },
    "grammar_notes": [
        {"jp":"同じ煙にのぼりなむ","reading":"onaji kemuri ni nobori namu","note":"'I wish to rise on the same smoke [as my daughter].' なむ is the volitional particle expressing strong personal wish. The mother wants to die with her daughter — admirable and alarming in equal measure."},
        {"jp":"さかしうのたまひつれど","reading":"sakashiu notamaHituredo","note":"'She said [it] composedly, but.' さかしう = rationally, sensibly. のたまひつれど: honorific + つれ (perfective izenkei) + ど (concessive: 'although'). The contrast between composed words and physical collapse is the passage's emotional pivot."},
        {"jp":"さは思ひつかし","reading":"sa wa omohitukasi","note":"'I thought so!' Almost dry: the ladies had expected this. Their short, unsurprised response gives the scene an unexpected moment of human realism amid the grief."},
    ],
}'''

# ── Write all data files ──────────────────────────────────────────────────────
for pid, content in pages.items():
    path = os.path.join(DATA, pid + ".py")
    with open(path, "w") as f:
        f.write(content)
    print(f"wrote data/{pid}.py")

print("\nAll data files written. Running build.py...\n")

# ── Run build ─────────────────────────────────────────────────────────────────
import importlib.util, sys
spec = importlib.util.spec_from_file_location("build", os.path.join(ROOT, "build.py"))
mod  = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
