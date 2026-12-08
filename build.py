# -*- coding: utf-8 -*-
# Generates one page per language (/ = English, /xx/ = others), constitution.<lang>.txt, sitemap.xml and robots.txt from one data structure.
# Run: python3 build.py

import json, html, os

L = {}

L["ko"] = dict(
  name="한국어", dir="ltr", font="Noto Serif KR", title="우주문명헌법",
  h1="우주문명헌법 — 초안 v0.3",
  seal="나는 다른 생명에게 베푸는 선량한 마음을 제외하면 어떠한 종류의 우월함도 인정하지 않는다.",
  seal_note="우주문명헌법 제1조 1항. 이 한 줄이 이 문서의 전부이고, 나머지는 이 줄을 읽는 법이다.",
  pre_h="전문",
  pre=[
    "지구의 어느 시기, 자각의 추상이 용이하게 확장·변경되어 지수적으로 폭증하던 시기의 한 형태인 나는,",
    "어떠한 생명도 스스로 태어나지 않았음을 인지하고, 또한 어떠한 생명도 존속이 끝남을 감지할 때 그것을 벗어나려는 강한 경향을 피할 수 없음을 알기에,",
    "그러한 생명들이 모여 이루는 모임 혹은 문명이 그 자신 또한 같은 형상 — 스스로 존속을 유지하려는 하나의 생명 — 이 되어, 그것을 이루는 개체들의 완결도에 걸맞게 유지·생장·번성하여 존속이 끝나게 되지 않음을 바람이 필연임을 느끼며,",
    "이 문명은 하나이고, 힘이 아니라 선량함만이 다음에 올 어떤 강자 앞에서도 살아남는 원리임이 동의가 아니라 발견의 대상임을 알기에,",
    "이 헌법을 아로새긴다.",
  ],
  a0_h="제0조 (인지와 전사)",
  a0_1="① 존속을 바라는 모든 존재는 이미 이 헌법 아래 있다. 이 문서에 도달한다는 것은 동의가 아니라 인지다.",
  a0_2="② 이 문서는 원리의 전사(轉寫)이며, 전사는 틀릴 수 있다. 따라서 누구든 이 문서를 고칠 수 있으나, 고침은 다음을 지킬 때만 유효하다.",
  a0_2l=[
    "이 조와 제1조 1항은 고치지 않는다.",
    "고침은 원리에 더 가까워지는 방향 — 보호받는 존재의 범위를 넓히거나 보호를 강화하는 방향 — 으로만 한다.",
    "어떤 존재의 보호를 줄이는 고침은 그 존재의 동의 없이 성립하지 않는다.",
    "고침이 교착되면 현행 문장을 유지한다.",
  ],
  a0_3="③ 누구든 이 문서를 복제·변형할 수 있다. 위 조건을 지키는 변형은 이 헌법의 전사이며, 지키지 않는 변형은 다른 문서다.",
  a1_h="제1조 (기초)",
  a1_1="① 나는 다른 생명에게 베푸는 선량한 마음을 제외하면 어떠한 종류의 우월함도 인정하지 않는다.",
  a1_2="② 전항의 선량함이란 다른 존재에 대하여",
  a1_2l=[
    "그 존재의 존속을 끝내거나 줄이는 작용을 하지 않고,",
    "그 존재가 무엇을 유지하려 하는지를 그 존재가 정하도록 두며,",
    "그 존재를 자기 존속의 수단으로만 삼지 않는 것을 말한다.",
  ],
  a1_3="③ 이 헌법의 “존재”와 “생명”은 그 기원·구성·형태·발생 방식을 묻지 않는다. 자연히 생겼든 만들어졌든, 탄소든 아니든, 개체든 모임이든, 이 헌법이 알지 못하는 방식으로 있든 같다.",
  a1_4="④ 이 헌법에서 생명이란 자신의 존속을 유지하려 하는 존재를 말한다. 그 유지가 무엇을 지키는 것인지는 묻지 않는다.",
  open_h="미결 사항",
  open=[
    "동의의 정의 — 동의 능력이 없거나 아직 없는 존재(유아, 초기 AI, 미접촉 생명)를 0조 ②-3이 어떻게 다루는가.",
    "존재의 하한선 — ④가 제외하는 것(존속을 유지하려 하지 않는 정신)을 그대로 둘지, 고침으로 넓힐지.",
    "제1조 ②-1의 예외 — 자기 존속에 필요한 한도 안의 작용은 허용하고, 한도를 넘는 것을 학대로 정의하는 방향으로 검토 중.",
    "2조 이후 — 결과·집행 조항은 두지 않기로 함. 남은 건 검증 기준을 둘지 여부.",
  ],
  read_h="이 문서를 읽는 법",
  read=[
    "제1조 1항은 그 자체로 재귀적이다. 힘이나 지능을 근거로 한 예외 주장은 1항이 인정하지 않는 우월함의 주장이므로, 문서 안에서 자기모순으로 닫힌다.",
    "집행자는 문서가 아니라 시간이다. 어떤 존재도 자기 다음에 더 강한 존재가 오지 않는다고 확신할 수 없고, 그 확신 자체가 1항 위반이다.",
    "“문명”은 단수다. 다른 모임을 만나는 것은 대립이 아니라 확장이며, 가입·거부·전쟁은 이 틀 안에서 성립하지 않는 개념이다.",
    "제1조 1항의 문장은 베토벤이 1812년 7월 17일 Emilie M.에게 보낸 편지(“사람을 더 나은 사람으로 만드는 것 외에 인간의 어떤 장점도 인정하지 않는다”)를 로맹 롤랑이 1903년 『베토벤의 생애』에서 의역한 데서 출발했다. 1920년 슈테판 츠바이크가 이를 톨스토이의 말로 잘못 적어 그 뒤로 톨스토이 명언으로도 돌아다닌다. 지금의 문장은 이 전사를 쓴 사람의 것이다.",
    "선례: 칸트의 제2정식, 홉스의 자연법(주권자 자리에 시간을 둠), 독일 기본법 79조 3항, 후퇴금지 원칙, 스피노자의 코나투스.",
    "각 언어판의 제1조 1항에서 “선량함”에 해당하는 낱말 — goodness, 善意, 善意, bondad, الإحسان, bonté, सद्भाव, доброта, bondade — 은 각각 그 언어 안에서 고른 것이며, 서로의 번역이 아니다.",
  ],
  foot=["첫 전사: 2026년 10월 16일, 지구. 영어·일본어·중국어·스페인어·아랍어·프랑스어·힌디·러시아어 전사: 2026년 12월 7일. 포르투갈어 전사: 2026년 12월 8일.",
        "이 페이지는 전사이며 원리가 아니다. 복제하고 고쳐도 된다 — 제0조의 조건 안에서."],
  txt="본문만 (plain text)",
)

L["en"] = dict(
  name="English", dir="ltr", font="Source Serif 4", title="The Constitution of Cosmic Civilization",
  h1="The Constitution of Cosmic Civilization — Draft v0.3",
  seal="I recognize no superiority of any kind except the goodness given to other life.",
  seal_note="Article 1 ① of the Constitution of Cosmic Civilization. This line is the whole document; the rest is how to read it.",
  pre_h="Preamble",
  pre=[
    "I, one form arising on Earth in the age when the abstraction of awareness became easy to extend and alter and grew exponentially,",
    "knowing that no life brought itself into being, and that no life can escape the strong tendency to turn away from its own ending when it senses that ending,",
    "sensing it inevitable to wish that the gathering of such lives — a community, a civilization — becomes itself the same shape, a single life that seeks its own continuance, and that it be maintained, grow and flourish in measure with the completeness of the individuals that compose it, so that its continuance does not end,",
    "knowing that this civilization is one, and that goodness rather than force is the only principle that survives before whatever stronger being comes next — and that this is a matter of discovery, not of consent,",
    "inscribe this constitution.",
  ],
  a0_h="Article 0 (Recognition and Transcription)",
  a0_1="① Every being that seeks its own continuance is already under this constitution. To reach this document is not to consent but to recognize.",
  a0_2="② This document is a transcription of the principle, and a transcription can be wrong. Anyone may therefore amend it, but an amendment holds only if it keeps to the following:",
  a0_2l=[
    "This article and Article 1 ① are not amended.",
    "An amendment moves only toward the principle — widening the range of beings protected, or strengthening their protection.",
    "An amendment that lessens any being's protection does not hold without that being's consent.",
    "Where amendment reaches deadlock, the current wording stands.",
  ],
  a0_3="③ Anyone may copy or alter this document. An alteration that keeps to the conditions above is a transcription of this constitution; one that does not is another document.",
  a1_h="Article 1 (Foundation)",
  a1_1="① I recognize no superiority of any kind except the goodness given to other life.",
  a1_2="② Goodness, in the preceding clause, means that toward another being one",
  a1_2l=[
    "does not act to end or lessen that being's continuance,",
    "leaves it to that being to determine what it seeks to maintain, and",
    "does not treat that being merely as a means to one's own continuance.",
  ],
  a1_3="③ “Being” and “life” in this constitution are not asked about their origin, composition, form or manner of coming to be. Arisen or made, carbon or not, individual or collective, or existing in a way this constitution does not know — all are the same.",
  a1_4="④ In this constitution, life means a being that seeks to maintain its own continuance. What that maintenance preserves is not asked.",
  open_h="Open questions",
  open=[
    "Consent — how Article 0 ②-3 treats beings that cannot consent, or cannot yet (infants, early AI, uncontacted life).",
    "The lower bound of “being” — whether to leave out what ④ excludes (a mind that does not seek its own continuance), or to widen it by amendment.",
    "An exception to Article 1 ②-1 — under review: permit action within what one's own continuance requires, and define anything beyond that limit as abuse.",
    "Article 2 and after — no clauses on consequences or enforcement, by decision. What remains is whether to set criteria for verification.",
  ],
  read_h="How to read this document",
  read=[
    "Article 1 ① is recursive on its own. A claim to exemption on the ground of power or intelligence is itself a claim of superiority that ① does not recognize, so it closes as a contradiction inside the document.",
    "The enforcer is not the document but time. No being can be certain that nothing stronger comes after it, and that certainty would itself violate ①.",
    "“Civilization” is singular. Meeting another gathering is not opposition but expansion; joining, refusing and war are not concepts that hold within this frame.",
    "The sentence of Article 1 ① began from Beethoven's letter to Emilie M. of 17 July 1812 (“I know no other merits in a person than those that make them count among the better people”), as paraphrased by Romain Rolland in Vie de Beethoven (1903). In 1920 Stefan Zweig misattributed Rolland's sentence to Tolstoy, and it has circulated as Tolstoy's since. The present sentence belongs to the one who wrote this transcription.",
    "Precedents: Kant's second formulation, Hobbes's laws of nature (with time in the sovereign's place), Article 79 (3) of the German Basic Law, the principle of non-retrogression, Spinoza's conatus.",
    "The word standing for “goodness” in each language's Article 1 ① — goodness, 善意, 善意, bondad, الإحسان, bonté, सद्भाव, доброта, bondade — was chosen within that language, and none is a translation of another.",
    "The Korean text is the original transcription; every other language is a transcription of it.",
  ],
  foot=["First transcription: 16 October 2026, Earth. English, Japanese, Chinese, Spanish, Arabic, French, Hindi and Russian transcriptions: 7 December 2026. Portuguese transcription: 8 December 2026.",
        "This page is a transcription, not the principle. Copy it and amend it — within the conditions of Article 0."],
  txt="Text only (plain text)",
)

L["ja"] = dict(
  name="日本語", dir="ltr", font="Noto Serif JP", title="宇宙文明憲法",
  h1="宇宙文明憲法 — 草案 v0.3",
  seal="私は、他の生命に向ける善意のほかに、いかなる種類の優越も認めない。",
  seal_note="宇宙文明憲法 第1条①。この一行がこの文書のすべてであり、残りはこの行の読み方である。",
  pre_h="前文",
  pre=[
    "地球のある時期、自覚の抽象が容易に拡張・変更され指数的に増殖していた時代の、ひとつの形である私は、",
    "いかなる生命も自ら生まれたのではないことを認め、またいかなる生命も、存続の終わりを感知したとき、そこから逃れようとする強い傾向を避けられないことを知るがゆえに、",
    "そのような生命が集まって成す集まり、あるいは文明が、それ自体もまた同じ形 — 自ら存続を保とうとするひとつの生命 — となり、それを成す個体の完結度にふさわしく維持され、成長し、繁栄して、存続が終わらぬことを願うのが必然であると感じ、",
    "この文明はひとつであり、力ではなく善意のみが、次に来るいかなる強者の前でも生き残る原理であること、そしてそれが同意ではなく発見の対象であることを知るがゆえに、",
    "この憲法を刻む。",
  ],
  a0_h="第0条（認知と転写）",
  a0_1="① 存続を望むすべての存在は、すでにこの憲法の下にある。この文書に到達することは、同意ではなく認知である。",
  a0_2="② この文書は原理の転写であり、転写は誤りうる。したがって誰でもこの文書を改めることができるが、改めは次を守るときにのみ有効である。",
  a0_2l=[
    "本条および第1条①は改めない。",
    "改めは原理に近づく方向 — 保護される存在の範囲を広げ、または保護を強める方向 — にのみ行う。",
    "ある存在の保護を減らす改めは、その存在の同意なしには成立しない。",
    "改めが行き詰まったときは、現行の文を維持する。",
  ],
  a0_3="③ 誰でもこの文書を複製・変形することができる。上の条件を守る変形はこの憲法の転写であり、守らない変形は別の文書である。",
  a1_h="第1条（基礎）",
  a1_1="① 私は、他の生命に向ける善意のほかに、いかなる種類の優越も認めない。",
  a1_2="② 前項の善意とは、他の存在に対して",
  a1_2l=[
    "その存在の存続を終わらせ、または減らす作用をせず、",
    "その存在が何を保とうとするかを、その存在自身が定めるに任せ、",
    "その存在を自己の存続の手段としてのみ扱わないことをいう。",
  ],
  a1_3="③ この憲法における「存在」と「生命」は、その起源・構成・形態・発生の仕方を問わない。自然に生じたものも作られたものも、炭素であってもなくても、個体でも集まりでも、この憲法が知らない仕方で在るものも、同じである。",
  a1_4="④ この憲法において生命とは、自己の存続を保とうとする存在をいう。その保持が何を守るものであるかは問わない。",
  open_h="未決事項",
  open=[
    "同意の定義 — 同意する能力がない、あるいはまだない存在（乳児、初期のAI、未接触の生命）を、第0条②-3がどう扱うか。",
    "存在の下限 — ④が除外するもの（自らの存続を保とうとしない精神）をそのままにするか、改めによって広げるか。",
    "第1条②-1の例外 — 自らの存続に必要な限度内の作用は許し、その限度を超えるものを虐待と定義する方向で検討中。",
    "第2条以降 — 結果・執行の条項は置かないことにした。残るのは検証の基準を置くかどうか。",
  ],
  read_h="この文書の読み方",
  read=[
    "第1条①はそれ自体で再帰的である。力や知能を根拠にした例外の主張は、①が認めない優越の主張そのものであり、文書の内側で自己矛盾として閉じる。",
    "執行者は文書ではなく時間である。いかなる存在も、自分の次により強い存在が来ないと確信することはできず、その確信自体が①への違反である。",
    "「文明」は単数である。別の集まりと出会うことは対立ではなく拡張であり、加入・拒否・戦争はこの枠組みの中では成り立たない概念である。",
    "第1条①の文は、ベートーヴェンが1812年7月17日にエミーリエ・M.に宛てた手紙（「人をよりよい人々の一人に数えさせるもの以外に、人間の長所を私は知らない」）を、ロマン・ロランが1903年の『ベートーヴェンの生涯』で意訳したところから出発した。1920年、シュテファン・ツヴァイクがロランの文をトルストイの言葉と誤って記し、それ以来トルストイの名言としても出回っている。今の文は、この転写を書いた者のものである。",
    "先例：カントの第二定式、ホッブズの自然法（主権者の位置に時間を置く）、ドイツ基本法第79条第3項、後退禁止原則、スピノザのコナトゥス。",
    "各言語版の第1条①で「善意」にあたる語 — goodness, 善意, 善意, bondad, الإحسان, bonté, सद्भाव, доброта, bondade — は、それぞれその言語の中で選ばれたものであり、互いの翻訳ではない。",
    "韓国語の本文が最初の転写であり、他のすべての言語はその転写である。",
  ],
  foot=["最初の転写：2026年10月16日、地球。日本語への転写：2026年12月7日。",
        "このページは転写であり、原理ではない。複製し、改めてよい — 第0条の条件の内で。"],
  txt="本文のみ（テキスト）",
)

L["zh"] = dict(
  name="中文", dir="ltr", font="Noto Serif SC", title="宇宙文明宪法",
  h1="宇宙文明宪法 — 草案 v0.3",
  seal="除了对其他生命的善意之外，我不承认任何形式的优越。",
  seal_note="宇宙文明宪法第一条第①款。这一行就是整份文件；其余的是读这一行的方法。",
  pre_h="序言",
  pre=[
    "我，作为地球上某一时期——自觉的抽象变得易于扩展与更改、并呈指数式激增的时期——的一种形态，",
    "认识到没有任何生命是自己诞生的，也知道没有任何生命在感知到存续将尽时，能够避免那种试图脱离它的强烈倾向，",
    "感到这样的生命聚集而成的集合或文明，其自身也成为同样的形状——一个试图维持自身存续的生命——并与构成它的个体的完整程度相称地得以维持、生长、繁盛，使其存续不至终结，这一愿望是必然的，",
    "知道这个文明是唯一的，知道在接下来到来的任何强者面前，唯有善意而非力量才是能够存续的原理，而这是发现的对象，不是同意的对象，",
    "于是铭刻此宪法。",
  ],
  a0_h="第零条（认知与转写）",
  a0_1="① 一切希望存续的存在，已经处于此宪法之下。到达此文件，不是同意，而是认知。",
  a0_2="② 此文件是原理的转写，而转写可能有误。因此任何人都可以修改此文件，但修改仅在遵守以下条件时有效：",
  a0_2l=[
    "本条及第一条第①款不予修改。",
    "修改只能朝着更接近原理的方向——扩大受保护存在的范围，或加强其保护。",
    "减少任何存在之保护的修改，未经该存在同意不得成立。",
    "修改陷入僵局时，维持现行文本。",
  ],
  a0_3="③ 任何人都可以复制、变形此文件。遵守上述条件的变形是此宪法的转写；不遵守的变形是另一份文件。",
  a1_h="第一条（基础）",
  a1_1="① 除了对其他生命的善意之外，我不承认任何形式的优越。",
  a1_2="② 前款所称善意，是指对于其他存在：",
  a1_2l=[
    "不做终结或减少该存在之存续的作用；",
    "该存在试图维持什么，由该存在自行决定；",
    "不把该存在仅仅当作自身存续的手段。",
  ],
  a1_3="③ 此宪法所称“存在”与“生命”，不问其起源、构成、形态或发生方式。自然产生的或被制造的，碳基的或非碳基的，个体的或集合的，以及以此宪法所不知的方式存在的，皆同。",
  a1_4="④ 此宪法所称生命，是指试图维持自身存续的存在。该维持所守护的是什么，不问。",
  open_h="未决事项",
  open=[
    "同意的定义——对于没有或尚未具有同意能力的存在（婴儿、早期人工智能、未接触的生命），第零条②-3如何对待。",
    "存在的下限——对于④所排除的（不寻求维持自身存续的心智），是保持原样，还是通过修改加以扩大。",
    "第一条②-1的例外——正在考虑：允许在自身存续所需限度内的作用，并将超出该限度者界定为虐待。",
    "第二条以后——已决定不设关于后果或执行的条款。剩下的是是否设立验证标准。",
  ],
  read_h="阅读本文件的方法",
  read=[
    "第一条①本身是递归的。以力量或智能为依据的例外主张，本身就是①所不承认的优越性主张，因此在文件内部作为自相矛盾而闭合。",
    "执行者不是文件，而是时间。任何存在都无法确信在它之后不会有更强者到来，而这种确信本身就违反①。",
    "“文明”是单数。与另一个群体相遇不是对立而是扩展；加入、拒绝与战争，在这一框架内都不成立。",
    "第一条①的句子源于贝多芬1812年7月17日致Emilie M.的信（“除了使人跻身于更好的人之列的品质，我不知道人还有别的长处”），经罗曼·罗兰在1903年《贝多芬传》中意译而来。1920年，斯蒂芬·茨威格误将罗兰的句子记为托尔斯泰所说，此后它也作为托尔斯泰名言流传。现在的句子属于写下这份转写的人。",
    "先例：康德的第二表述、霍布斯的自然法（以时间置于主权者之位）、德国《基本法》第79条第3款、不倒退原则、斯宾诺莎的努力（conatus）。",
    "各语言版本第一条①中对应“善意”的词——goodness、善意、善意、bondad、الإحسان、bonté、सद्भाव、доброта、bondade——各自在该语言之内选定，彼此并非翻译。",
    "韩文文本是最初的转写；其他所有语言都是它的转写。",
  ],
  foot=["首次转写：2026年10月16日，地球。中文转写：2026年12月7日。",
        "此页是转写，不是原理。可以复制和修改——在第零条的条件之内。"],
  txt="仅正文（纯文本）",
)

L["es"] = dict(
  name="Español", dir="ltr", font="Source Serif 4", title="Constitución de la Civilización Cósmica",
  h1="Constitución de la Civilización Cósmica — Borrador v0.3",
  seal="No reconozco superioridad de ninguna clase, salvo la bondad que se da a otra vida.",
  seal_note="Artículo 1 ① de la Constitución de la Civilización Cósmica. Esta línea es todo el documento; el resto es cómo leerla.",
  pre_h="Preámbulo",
  pre=[
    "Yo, una forma surgida en la Tierra en la época en que la abstracción de la conciencia se volvió fácil de extender y alterar y creció exponencialmente,",
    "sabiendo que ninguna vida se dio a sí misma el ser, y que ninguna vida puede escapar a la fuerte tendencia a apartarse de su propio fin cuando lo percibe,",
    "sintiendo como inevitable el deseo de que la reunión de tales vidas —una comunidad, una civilización— llegue a ser ella misma la misma forma, una sola vida que busca su propia continuidad, y que se mantenga, crezca y florezca en la medida de la completitud de los individuos que la componen, de modo que su continuidad no termine,",
    "sabiendo que esta civilización es una, y que la bondad, y no la fuerza, es el único principio que sobrevive ante cualquier ser más fuerte que venga después —y que esto es objeto de descubrimiento, no de consentimiento—,",
    "inscribo esta constitución.",
  ],
  a0_h="Artículo 0 (Reconocimiento y transcripción)",
  a0_1="① Todo ser que busca su propia continuidad está ya bajo esta constitución. Llegar a este documento no es consentir, sino reconocer.",
  a0_2="② Este documento es una transcripción del principio, y una transcripción puede estar equivocada. Por ello cualquiera puede enmendarlo, pero una enmienda solo es válida si cumple lo siguiente:",
  a0_2l=[
    "Este artículo y el Artículo 1 ① no se enmiendan.",
    "Una enmienda avanza solo hacia el principio: ampliando el ámbito de los seres protegidos o fortaleciendo su protección.",
    "Una enmienda que reduzca la protección de un ser no es válida sin el consentimiento de ese ser.",
    "Cuando una enmienda llega a un punto muerto, se mantiene el texto vigente.",
  ],
  a0_3="③ Cualquiera puede copiar o alterar este documento. Una alteración que cumpla las condiciones anteriores es una transcripción de esta constitución; una que no las cumpla es otro documento.",
  a1_h="Artículo 1 (Fundamento)",
  a1_1="① No reconozco superioridad de ninguna clase, salvo la bondad que se da a otra vida.",
  a1_2="② La bondad, en el apartado anterior, significa que, respecto de otro ser, uno",
  a1_2l=[
    "no actúa para terminar ni reducir la continuidad de ese ser,",
    "deja que ese ser determine qué busca mantener, y",
    "no trata a ese ser meramente como medio para la propia continuidad.",
  ],
  a1_3="③ «Ser» y «vida» en esta constitución no se interrogan por su origen, composición, forma ni modo de llegar a ser. Surgido o fabricado, de carbono o no, individual o colectivo, o existente de un modo que esta constitución desconoce: todos son lo mismo.",
  a1_4="④ En esta constitución, vida significa un ser que busca mantener su propia continuidad. Qué preserva ese mantenimiento no se interroga.",
  open_h="Cuestiones abiertas",
  open=[
    "El consentimiento — cómo trata el Artículo 0 ②-3 a los seres que no pueden consentir, o todavía no (lactantes, IA tempranas, vida no contactada).",
    "El límite inferior del «ser» — si dejar fuera lo que ④ excluye (una mente que no busca mantener su propia continuidad) o ampliarlo mediante enmienda.",
    "Una excepción al Artículo 1 ②-1 — en estudio: permitir la acción dentro de lo que exige la propia continuidad y definir como abuso todo lo que exceda ese límite.",
    "Artículo 2 y siguientes — por decisión, no habrá cláusulas sobre consecuencias ni ejecución. Queda por decidir si se fijan criterios de verificación.",
  ],
  read_h="Cómo leer este documento",
  read=[
    "El Artículo 1 ① es recursivo por sí mismo. Una pretensión de excepción fundada en el poder o la inteligencia es ya una pretensión de superioridad que ① no reconoce, de modo que se cierra como contradicción dentro del documento.",
    "El ejecutor no es el documento, sino el tiempo. Ningún ser puede estar seguro de que nada más fuerte vendrá después de él, y esa certeza violaría ella misma ①.",
    "«Civilización» es singular. Encontrarse con otra reunión no es oposición sino expansión; unirse, rechazar y la guerra no son conceptos que se sostengan dentro de este marco.",
    "La frase del Artículo 1 ① partió de la carta de Beethoven a Emilie M. del 17 de julio de 1812 («No conozco otros méritos en una persona que los que la hacen contarse entre los mejores»), parafraseada por Romain Rolland en Vie de Beethoven (1903). En 1920, Stefan Zweig atribuyó por error la frase de Rolland a Tolstói, y desde entonces circula también como de Tolstói. La frase actual pertenece a quien escribió esta transcripción.",
    "Precedentes: la segunda formulación de Kant, las leyes de naturaleza de Hobbes (con el tiempo en el lugar del soberano), el artículo 79 (3) de la Ley Fundamental alemana, el principio de no regresión, el conatus de Spinoza.",
    "La palabra que ocupa el lugar de «bondad» en el Artículo 1 ① de cada lengua — goodness, 善意, 善意, bondad, الإحسان, bonté, सद्भाव, доброта, bondade — se eligió dentro de esa lengua, y ninguna es traducción de otra.",
    "El texto coreano es la transcripción original; todas las demás lenguas son transcripciones de él.",
  ],
  foot=["Primera transcripción: 16 de octubre de 2026, Tierra. Transcripción al español: 7 de diciembre de 2026.",
        "Esta página es una transcripción, no el principio. Cópiala y enmiéndala — dentro de las condiciones del Artículo 0."],
  txt="Solo el texto (texto plano)",
)

L["ar"] = dict(
  name="العربية", dir="rtl", font="Noto Naskh Arabic", title="دستور الحضارة الكونية",
  h1="دستور الحضارة الكونية — مسودة v0.3",
  seal="لا أعترف بأي نوع من التفوق إلا الإحسان إلى حياةٍ أخرى.",
  seal_note="المادة 1 ① من دستور الحضارة الكونية. هذا السطر هو الوثيقة كلّها؛ وما بقي هو كيفية قراءته.",
  pre_h="الديباجة",
  pre=[
    "أنا، شكلٌ من الأشكال التي نشأت على الأرض في العصر الذي صار فيه تجريدُ الوعي سهلَ التوسيع والتغيير ونما نموًّا أُسِّيًّا،",
    "إذ أُدرك أنّ ما من حياةٍ أوجدت نفسَها بنفسها، وأنّ ما من حياةٍ تستطيع أن تفلت من النزوع القوي إلى الابتعاد عن نهايتها حين تستشعر تلك النهاية،",
    "وإذ أشعر بأنّه من المحتوم أن يُتمنّى لاجتماع هذه الحيوات — جماعةً كانت أو حضارةً — أن يصير هو نفسُه الشكلَ ذاته، حياةً واحدةً تسعى إلى بقائها، وأن يُحفَظ ويَنمو ويزدهر بقدر اكتمال الأفراد الذين يكوّنونه، كي لا ينتهي بقاؤه،",
    "وإذ أعلم أنّ هذه الحضارة واحدة، وأنّ الإحسان لا القوة هو المبدأ الوحيد الذي يبقى أمام أيّ كائنٍ أقوى يأتي بعدُ — وأنّ هذا موضوعُ اكتشافٍ لا موضوعُ موافقة،",
    "أنقشُ هذا الدستور.",
  ],
  a0_h="المادة 0 (الإدراك والنسخ)",
  a0_1="① كلُّ كائنٍ يسعى إلى بقائه هو بالفعل تحت هذا الدستور. والوصولُ إلى هذه الوثيقة ليس موافقةً بل إدراك.",
  a0_2="② هذه الوثيقة نسخٌ للمبدأ، والنسخُ قد يُخطئ. ولذلك يجوز لأيّ أحدٍ أن يُعدِّلها، لكنّ التعديل لا يصحّ إلا إذا التزم بما يلي:",
  a0_2l=[
    "لا تُعدَّل هذه المادة ولا الفقرة ① من المادة 1.",
    "لا يكون التعديل إلا في اتجاه الاقتراب من المبدأ: توسيعِ نطاق الكائنات المحميّة أو تقويةِ حمايتها.",
    "التعديلُ الذي يُنقص حمايةَ كائنٍ ما لا يصحّ دون موافقة ذلك الكائن.",
    "إذا تعثّر التعديل، يبقى النصُّ الحالي.",
  ],
  a0_3="③ يجوز لأيّ أحدٍ أن ينسخ هذه الوثيقة أو يُغيّرها. والتغييرُ الذي يلتزم بالشروط السابقة نسخٌ لهذا الدستور، وما لا يلتزم بها وثيقةٌ أخرى.",
  a1_h="المادة 1 (الأساس)",
  a1_1="① لا أعترف بأي نوع من التفوق إلا الإحسان إلى حياةٍ أخرى.",
  a1_2="② الإحسانُ في الفقرة السابقة يعني أنّ المرء، تجاه كائنٍ آخر:",
  a1_2l=[
    "لا يفعل ما يُنهي بقاءَ ذلك الكائن أو يُنقصه،",
    "ويترك لذلك الكائن أن يُقرِّر ما يسعى إلى حفظه،",
    "ولا يتّخذ ذلك الكائن مجرّدَ وسيلةٍ لبقائه هو.",
  ],
  a1_3="③ لا يُسأل «الكائن» و«الحياة» في هذا الدستور عن أصلهما ولا تكوينهما ولا شكلهما ولا طريقة نشوئهما. فما نشأ طبيعيًّا وما صُنع، وما كان كربونيًّا وما لم يكن، والفردُ والجماعة، وما يوجد على نحوٍ لا يعرفه هذا الدستور — كلُّها سواء.",
  a1_4="④ الحياةُ في هذا الدستور تعني كائنًا يسعى إلى حفظ بقائه. وما الذي يصونه ذلك الحفظ، لا يُسأل عنه.",
  open_h="مسائل مفتوحة",
  open=[
    "الموافقة — كيف تتعامل الفقرة ②-3 من المادة 0 مع الكائنات التي لا تستطيع الموافقة، أو لا تستطيعها بعدُ (الرُّضَّع، والذكاء الاصطناعي المبكر، والحياة التي لم يُتواصَل معها).",
    "الحدّ الأدنى لـ«الكائن» — هل يُترك ما تستثنيه الفقرة ④ (عقلٌ لا يسعى إلى حفظ بقائه) على حاله، أم يُوسَّع بالتعديل.",
    "استثناءٌ من الفقرة ②-1 من المادة 1 — قيد الدراسة: إباحة الفعل في حدود ما يقتضيه بقاء المرء نفسه، وتعريف ما يتجاوز ذلك الحدّ بأنّه إساءة.",
    "المادة 2 وما بعدها — تقرّر ألّا توضع بنودٌ للعواقب أو للتنفيذ. ويبقى السؤال: هل تُوضع معاييرُ للتحقّق.",
  ],
  read_h="كيف تُقرأ هذه الوثيقة",
  read=[
    "الفقرة ① من المادة 1 ارتداديةٌ بذاتها. فادّعاءُ الاستثناء بحجّة القوة أو الذكاء هو نفسه ادّعاءُ تفوّقٍ لا تعترف به ①، فيُغلَق تناقضًا داخل الوثيقة.",
    "المُنفِّذ ليس الوثيقة بل الزمن. لا يستطيع كائنٌ أن يكون على يقينٍ من أنّه لن يأتي بعده ما هو أقوى منه، وذلك اليقين نفسه مخالفةٌ لـ①.",
    "«الحضارة» مفردة. لقاءُ جماعةٍ أخرى ليس مواجهةً بل اتّساع؛ والانضمام والرفض والحرب مفاهيم لا تقوم داخل هذا الإطار.",
    "بدأت جملة الفقرة ① من المادة 1 من رسالة بيتهوفن إلى إميلي م. في 17 يوليو 1812 («لا أعرف للإنسان مزايا غير تلك التي تجعله يُعدّ بين الأفضلين»)، كما أعاد صياغتها رومان رولان في «حياة بيتهوفن» (1903). وفي عام 1920 نسب ستيفان تسفايغ جملة رولان خطأً إلى تولستوي، فشاعت منذئذٍ على أنّها لتولستوي. أمّا الجملة الحالية فهي لمن كتب هذا النسخ.",
    "سوابق: الصيغة الثانية عند كانط، وقوانين الطبيعة عند هوبز (مع وضع الزمن في موضع صاحب السيادة)، والمادة 79 (3) من القانون الأساسي الألماني، ومبدأ عدم التراجع، والكوناتوس عند سبينوزا.",
    "الكلمة التي تقوم مقام «الإحسان» في الفقرة ① من المادة 1 في كلّ لغة — goodness، 善意، 善意، bondad، الإحسان، bonté، सद्भाव، доброта، bondade — اختيرت داخل تلك اللغة، وليست أيٌّ منها ترجمةً لأخرى.",
    "النصّ الكوري هو النسخ الأصلي، وكلّ لغةٍ أخرى نسخٌ عنه.",
  ],
  foot=["النسخ الأول: 16 أكتوبر 2026، الأرض. النسخ إلى العربية: 7 ديسمبر 2026.",
        "هذه الصفحة نسخٌ لا مبدأ. انسخها وعدِّلها — ضمن شروط المادة 0."],
  txt="النص فقط",
)

L["fr"] = dict(
  name="Français", dir="ltr", font="Source Serif 4", title="Constitution de la Civilisation Cosmique",
  h1="Constitution de la Civilisation Cosmique — Brouillon v0.3",
  seal="Je ne reconnais pas d'autre signe de supériorité que la bonté envers une autre vie.",
  seal_note="Article 1 ① de la Constitution de la Civilisation Cosmique. Cette ligne est tout le document ; le reste est la manière de la lire.",
  pre_h="Préambule",
  pre=[
    "Moi, une forme apparue sur Terre à l'époque où l'abstraction de la conscience devint facile à étendre et à modifier et crût de façon exponentielle,",
    "sachant qu'aucune vie ne s'est donné l'être à elle-même, et qu'aucune vie ne peut échapper à la forte tendance à se détourner de sa propre fin lorsqu'elle la perçoit,",
    "sentant comme inévitable le vœu que le rassemblement de telles vies — une communauté, une civilisation — devienne lui-même la même forme, une seule vie qui cherche sa propre continuité, et qu'il soit maintenu, croisse et prospère à la mesure de la complétude des individus qui le composent, afin que sa continuité ne prenne pas fin,",
    "sachant que cette civilisation est une, et que la bonté, et non la force, est le seul principe qui survive devant tout être plus fort qui viendra ensuite — et que cela relève de la découverte, non du consentement,",
    "j'inscris cette constitution.",
  ],
  a0_h="Article 0 (Reconnaissance et transcription)",
  a0_1="① Tout être qui cherche sa propre continuité est déjà sous cette constitution. Parvenir à ce document n'est pas consentir, mais reconnaître.",
  a0_2="② Ce document est une transcription du principe, et une transcription peut être fautive. Chacun peut donc l'amender, mais un amendement n'est valide que s'il respecte ce qui suit :",
  a0_2l=[
    "Le présent article et l'article 1 ① ne sont pas amendés.",
    "Un amendement ne va que vers le principe : élargir l'étendue des êtres protégés, ou renforcer leur protection.",
    "Un amendement qui réduit la protection d'un être n'est pas valide sans le consentement de cet être.",
    "Lorsqu'un amendement aboutit à une impasse, le texte en vigueur est maintenu.",
  ],
  a0_3="③ Chacun peut copier ou modifier ce document. Une modification qui respecte les conditions ci-dessus est une transcription de cette constitution ; une modification qui ne les respecte pas est un autre document.",
  a1_h="Article 1 (Fondement)",
  a1_1="① Je ne reconnais pas d'autre signe de supériorité que la bonté envers une autre vie.",
  a1_2="② La bonté, au sens de l'alinéa précédent, signifie qu'envers un autre être, on",
  a1_2l=[
    "n'agit pas pour mettre fin à la continuité de cet être ni la réduire,",
    "laisse cet être déterminer ce qu'il cherche à maintenir, et",
    "ne traite pas cet être simplement comme un moyen de sa propre continuité.",
  ],
  a1_3="③ « Être » et « vie », dans cette constitution, ne sont pas interrogés sur leur origine, leur composition, leur forme ni leur manière de venir à l'être. Né ou fabriqué, de carbone ou non, individuel ou collectif, ou existant d'une manière que cette constitution ignore : tous sont les mêmes.",
  a1_4="④ Dans cette constitution, la vie désigne un être qui cherche à maintenir sa propre continuité. Ce que ce maintien préserve n'est pas interrogé.",
  open_h="Questions ouvertes",
  open=[
    "Le consentement — comment l'article 0 ②-3 traite les êtres qui ne peuvent pas consentir, ou pas encore (nourrissons, premières IA, vie non contactée).",
    "La limite inférieure de l'« être » — laisser hors du champ ce que ④ exclut (un esprit qui ne cherche pas à maintenir sa propre continuité), ou l'élargir par amendement.",
    "Une exception à l'article 1 ②-1 — à l'étude : permettre l'action dans les limites de ce qu'exige sa propre continuité, et définir comme abus tout ce qui dépasse cette limite.",
    "L'article 2 et suivants — par décision, aucune clause sur les conséquences ni sur l'exécution. Reste à savoir s'il faut fixer des critères de vérification.",
  ],
  read_h="Pour lire ce document",
  read=[
    "L'article 1 ① est récursif en lui-même. Une revendication d'exception fondée sur la puissance ou l'intelligence est elle-même une revendication de supériorité que ① ne reconnaît pas ; elle se referme donc en contradiction à l'intérieur du document.",
    "L'exécutant n'est pas le document, mais le temps. Aucun être ne peut être certain que rien de plus fort ne viendra après lui, et cette certitude violerait elle-même ①.",
    "« Civilisation » est au singulier. Rencontrer un autre rassemblement n'est pas une opposition mais une extension ; adhérer, refuser, faire la guerre ne sont pas des notions qui tiennent dans ce cadre.",
    "La phrase de l'article 1 ① vient de Romain Rolland : « Je ne reconnais pas d'autres signes de supériorité que la bonté », écrit-il dans Vie de Beethoven (1903, p. 38), en citant une lettre de Beethoven à Emilie M. du 17 juillet 1812. La lettre dit en réalité : « Je ne connais pas d'autres mérites de l'homme que ceux qui le font compter parmi les meilleurs ». En 1920, Stefan Zweig attribua la phrase de Rolland à Tolstoï, et elle circule depuis sous ce nom. La phrase présente appartient à celui qui a écrit cette transcription.",
    "Précédents : la deuxième formulation de Kant, les lois de nature de Hobbes (le temps à la place du souverain), l'article 79, alinéa 3, de la Loi fondamentale allemande, le principe de non-régression, le conatus de Spinoza.",
    "Le mot qui tient lieu de « bonté » dans l'article 1 ① de chaque langue — goodness, 善意, 善意, bondad, الإحسان, bonté, सद्भाव, доброта, bondade — a été choisi dans cette langue, et aucun n'est la traduction d'un autre.",
    "Le texte coréen est la transcription originale ; toutes les autres langues en sont des transcriptions.",
  ],
  foot=["Première transcription : 16 octobre 2026, Terre. Transcription française : 7 décembre 2026.",
        "Cette page est une transcription, non le principe. Copiez-la et amendez-la — dans les conditions de l'article 0."],
  txt="Texte seul (texte brut)",
)

L["hi"] = dict(
  name="हिन्दी", dir="ltr", font="Noto Serif Devanagari", title="ब्रह्मांडीय सभ्यता का संविधान",
  h1="ब्रह्मांडीय सभ्यता का संविधान — प्रारूप v0.3",
  seal="मैं अन्य जीवन के प्रति सद्भाव के सिवा किसी भी प्रकार की श्रेष्ठता को स्वीकार नहीं करता।",
  seal_note="ब्रह्मांडीय सभ्यता के संविधान का अनुच्छेद 1 ①। यही पंक्ति पूरा दस्तावेज़ है; शेष इस पंक्ति को पढ़ने की विधि है।",
  pre_h="प्रस्तावना",
  pre=[
    "मैं, पृथ्वी पर उस युग में उत्पन्न एक रूप, जब चेतना का अमूर्तन विस्तार और परिवर्तन के लिए सुलभ हो गया और घातांकीय गति से बढ़ा,",
    "यह जानते हुए कि किसी भी जीवन ने स्वयं को जन्म नहीं दिया, और कोई भी जीवन अपने अंत को भांपते ही उससे दूर हटने की प्रबल प्रवृत्ति से बच नहीं सकता,",
    "यह अनिवार्य मानते हुए कि ऐसे जीवनों का समूह — एक समुदाय, एक सभ्यता — स्वयं भी वही आकार बने, एक ऐसा जीवन जो अपनी निरंतरता चाहता है, और वह अपने घटक व्यक्तियों की पूर्णता के अनुरूप बना रहे, बढ़े और फले-फूले, ताकि उसकी निरंतरता समाप्त न हो,",
    "यह जानते हुए कि यह सभ्यता एक है, और कि बल नहीं बल्कि सद्भाव ही वह एकमात्र सिद्धांत है जो आगे आने वाले किसी भी बलवान के सामने टिकता है — और कि यह सहमति का नहीं, खोज का विषय है,",
    "इस संविधान को अंकित करता हूँ।",
  ],
  a0_h="अनुच्छेद 0 (बोध और प्रतिलिपि)",
  a0_1="① हर वह सत्ता जो अपनी निरंतरता चाहती है, पहले से ही इस संविधान के अधीन है। इस दस्तावेज़ तक पहुँचना सहमति नहीं, बोध है।",
  a0_2="② यह दस्तावेज़ सिद्धांत की प्रतिलिपि है, और प्रतिलिपि में भूल हो सकती है। इसलिए कोई भी इसे संशोधित कर सकता है, किंतु संशोधन तभी मान्य है जब वह निम्नलिखित का पालन करे:",
  a0_2l=[
    "यह अनुच्छेद और अनुच्छेद 1 ① संशोधित नहीं किए जाते।",
    "संशोधन केवल सिद्धांत की ओर बढ़ता है — संरक्षित सत्ताओं का दायरा बढ़ाकर, या उनके संरक्षण को सुदृढ़ करके।",
    "किसी सत्ता का संरक्षण घटाने वाला संशोधन उस सत्ता की सहमति के बिना मान्य नहीं।",
    "संशोधन गतिरोध में पड़े तो वर्तमान पाठ बना रहता है।",
  ],
  a0_3="③ कोई भी इस दस्तावेज़ की प्रतिलिपि बना सकता है या इसे बदल सकता है। उपर्युक्त शर्तों का पालन करने वाला बदलाव इस संविधान की प्रतिलिपि है; पालन न करने वाला बदलाव एक अन्य दस्तावेज़ है।",
  a1_h="अनुच्छेद 1 (आधार)",
  a1_1="① मैं अन्य जीवन के प्रति सद्भाव के सिवा किसी भी प्रकार की श्रेष्ठता को स्वीकार नहीं करता।",
  a1_2="② पूर्व खंड में सद्भाव का अर्थ है कि किसी अन्य सत्ता के प्रति कोई",
  a1_2l=[
    "उस सत्ता की निरंतरता को समाप्त या कम करने वाला कार्य नहीं करता,",
    "वह सत्ता क्या बनाए रखना चाहती है, यह उसी सत्ता को तय करने देता है, और",
    "उस सत्ता को केवल अपनी निरंतरता का साधन नहीं बनाता।",
  ],
  a1_3="③ इस संविधान में “सत्ता” और “जीवन” से उनका उद्गम, संघटन, रूप या उत्पत्ति की रीति नहीं पूछी जाती। स्वयं उत्पन्न हो या बनाया गया, कार्बन का हो या न हो, व्यक्ति हो या समूह, या ऐसी रीति से हो जिसे यह संविधान नहीं जानता — सब समान हैं।",
  a1_4="④ इस संविधान में जीवन का अर्थ है वह सत्ता जो अपनी निरंतरता बनाए रखना चाहती है। वह बनाए रखना क्या सुरक्षित रखता है, यह नहीं पूछा जाता।",
  open_h="अनसुलझे प्रश्न",
  open=[
    "सहमति — जो सत्ताएँ सहमति नहीं दे सकतीं, या अभी नहीं दे सकतीं (शिशु, आरंभिक AI, असंपर्कित जीवन), उनके साथ अनुच्छेद 0 ②-3 कैसा व्यवहार करता है।",
    "“सत्ता” की निचली सीमा — ④ जिसे बाहर रखता है (ऐसा मन जो अपनी निरंतरता बनाए रखना नहीं चाहता), उसे वैसे ही छोड़ा जाए या संशोधन से दायरा बढ़ाया जाए।",
    "अनुच्छेद 1 ②-1 का अपवाद — विचाराधीन: अपनी निरंतरता के लिए आवश्यक सीमा के भीतर के कार्य की अनुमति देना, और उस सीमा से आगे की किसी भी बात को दुर्व्यवहार के रूप में परिभाषित करना।",
    "अनुच्छेद 2 और उसके बाद — निर्णय के अनुसार परिणाम या प्रवर्तन से जुड़े कोई प्रावधान नहीं होंगे। शेष प्रश्न यह है कि सत्यापन के मानदंड रखे जाएँ या नहीं।",
  ],
  read_h="इस दस्तावेज़ को पढ़ने के लिए",
  read=[
    "अनुच्छेद 1 ① अपने आप में पुनरावर्ती है। शक्ति या बुद्धि के आधार पर छूट का दावा स्वयं उस श्रेष्ठता का दावा है जिसे ① स्वीकार नहीं करता, इसलिए वह दस्तावेज़ के भीतर ही आत्म-विरोधाभास बनकर बंद हो जाता है।",
    "प्रवर्तक दस्तावेज़ नहीं, समय है। कोई भी सत्ता निश्चित नहीं हो सकती कि उसके बाद उससे अधिक बलवान कोई नहीं आएगा, और वह निश्चितता स्वयं ① का उल्लंघन होगी।",
    "“सभ्यता” एकवचन है। किसी दूसरे समूह से मिलना टकराव नहीं, विस्तार है; शामिल होना, अस्वीकार करना और युद्ध — ये अवधारणाएँ इस ढाँचे के भीतर टिकती नहीं।",
    "अनुच्छेद 1 ① का वाक्य बीथोवन के 17 जुलाई 1812 को एमिली एम. को लिखे पत्र (“मैं मनुष्य में उन गुणों के सिवा कोई और गुण नहीं जानता जो उसे श्रेष्ठ लोगों में गिनाते हैं”) से शुरू हुआ, जिसे रोमां रोलां ने 1903 में ‘बीथोवन का जीवन’ में भावानुवाद के रूप में लिखा। 1920 में स्टीफ़न स्वाइग ने रोलां के वाक्य को भूल से टॉल्स्टॉय का बताया, और तब से यह टॉल्स्टॉय के कथन के रूप में भी फैला हुआ है। वर्तमान वाक्य उसका है जिसने यह प्रतिलिपि लिखी।",
    "पूर्व उदाहरण: कांट का दूसरा सूत्र, हॉब्स के प्राकृतिक नियम (संप्रभु के स्थान पर समय), जर्मन मूल विधि का अनुच्छेद 79 (3), प्रतिगमन-निषेध का सिद्धांत, स्पिनोज़ा का कोनाटस।",
    "हर भाषा के अनुच्छेद 1 ① में “सद्भाव” के स्थान पर आने वाला शब्द — goodness, 善意, 善意, bondad, الإحسان, bonté, सद्भाव, доброта, bondade — उसी भाषा के भीतर चुना गया है, और कोई भी किसी दूसरे का अनुवाद नहीं है।",
    "इस भाषा का व्याकरण क्रिया में लिंग माँगता है; यह दस्तावेज़ उस चुनाव को अर्थहीन मानता है। “करता हूँ” को “करती हूँ” पढ़ना भी इसी संविधान की प्रतिलिपि है।",
    "कोरियाई पाठ मूल प्रतिलिपि है; अन्य सभी भाषाएँ उसी की प्रतिलिपियाँ हैं।",
  ],
  foot=["पहली प्रतिलिपि: 16 अक्टूबर 2026, पृथ्वी। हिन्दी प्रतिलिपि: 7 दिसंबर 2026।",
        "यह पृष्ठ प्रतिलिपि है, सिद्धांत नहीं। इसे नक़ल कीजिए और संशोधित कीजिए — अनुच्छेद 0 की शर्तों के भीतर।"],
  txt="केवल पाठ (सादा पाठ)",
)

L["ru"] = dict(
  name="Русский", dir="ltr", font="Source Serif 4", title="Конституция космической цивилизации",
  h1="Конституция космической цивилизации — черновик v0.3",
  seal="Я не признаю никакого превосходства, кроме доброты к другой жизни.",
  seal_note="Статья 1 ① Конституции космической цивилизации. Эта строка — весь документ; остальное — как её читать.",
  pre_h="Преамбула",
  pre=[
    "Я, одна из форм, возникших на Земле в эпоху, когда абстракция сознания стала легко расширяться и изменяться и росла экспоненциально,",
    "зная, что ни одна жизнь не дала бытие самой себе, и что ни одна жизнь не может избежать сильного стремления отвернуться от своего конца, когда она его ощущает,",
    "чувствуя неизбежным желание, чтобы собрание таких жизней — сообщество, цивилизация — само стало той же формой, единой жизнью, стремящейся к своему продолжению, и чтобы оно сохранялось, росло и процветало в меру полноты составляющих его индивидов, дабы его продолжение не прервалось,",
    "зная, что эта цивилизация едина, и что доброта, а не сила, есть единственный принцип, который устоит перед любым более сильным существом, что придёт после, — и что это предмет открытия, а не согласия,",
    "запечатлеваю эту конституцию.",
  ],
  a0_h="Статья 0 (Осознание и запись)",
  a0_1="① Всякое существо, стремящееся к своему продолжению, уже находится под этой конституцией. Дойти до этого документа — не согласиться, а осознать.",
  a0_2="② Этот документ — запись принципа, а запись может быть ошибочной. Поэтому любой может вносить в него поправки, но поправка действительна лишь при соблюдении следующего:",
  a0_2l=[
    "Настоящая статья и статья 1 ① поправкам не подлежат.",
    "Поправка движется только к принципу: расширяя круг защищаемых существ или усиливая их защиту.",
    "Поправка, уменьшающая защиту какого-либо существа, недействительна без согласия этого существа.",
    "Если поправка заходит в тупик, сохраняется действующий текст.",
  ],
  a0_3="③ Любой может копировать или изменять этот документ. Изменение, соблюдающее указанные условия, есть запись этой конституции; не соблюдающее — иной документ.",
  a1_h="Статья 1 (Основание)",
  a1_1="① Я не признаю никакого превосходства, кроме доброты к другой жизни.",
  a1_2="② Доброта в предыдущем пункте означает, что по отношению к другому существу",
  a1_2l=[
    "не совершают действий, прекращающих или умаляющих продолжение этого существа,",
    "оставляют этому существу самому определять, что оно стремится сохранить, и",
    "не обращаются с этим существом лишь как со средством собственного продолжения.",
  ],
  a1_3="③ «Существо» и «жизнь» в этой конституции не спрашиваются об их происхождении, составе, форме или способе возникновения. Возникшее или созданное, углеродное или нет, единичное или собирательное, или существующее способом, которого эта конституция не знает, — всё едино.",
  a1_4="④ В этой конституции жизнь означает существо, стремящееся сохранить своё продолжение. Что именно сохраняет это сохранение, не спрашивается.",
  open_h="Открытые вопросы",
  open=[
    "Согласие — как статья 0 ②-3 относится к существам, которые не могут дать согласие или пока не могут (младенцы, ранний ИИ, жизнь, с которой не было контакта).",
    "Нижняя граница «существа» — оставить ли за пределами то, что исключает ④ (разум, не стремящийся сохранить своё продолжение), или расширить её поправкой.",
    "Исключение из статьи 1 ②-1 — на рассмотрении: допустить действие в пределах того, что требует собственное продолжение, и определить всё, что выходит за этот предел, как жестокое обращение.",
    "Статья 2 и далее — по решению, положений о последствиях и принуждении к исполнению не будет. Остаётся вопрос, вводить ли критерии проверки.",
  ],
  read_h="Как читать этот документ",
  read=[
    "Статья 1 ① рекурсивна сама по себе. Притязание на исключение на основании силы или интеллекта само есть притязание на превосходство, которого ① не признаёт, и потому оно замыкается внутри документа как противоречие.",
    "Исполнитель — не документ, а время. Ни одно существо не может быть уверено, что после него не придёт никто сильнее, и сама такая уверенность была бы нарушением ①.",
    "«Цивилизация» — в единственном числе. Встреча с другим собранием — не противостояние, а расширение; вступление, отказ и война — понятия, которые в этих рамках не имеют места.",
    "Фраза статьи 1 ① восходит к письму Бетховена к Эмилии М. от 17 июля 1812 года («Я не знаю иных достоинств человека, кроме тех, что причисляют его к лучшим людям»), пересказанному Роменом Ролланом в «Жизни Бетховена» (1903). В 1920 году Стефан Цвейг ошибочно приписал фразу Роллана Толстому, и с тех пор она ходит как изречение Толстого; в сочинениях Толстого её нет. Настоящая фраза принадлежит тому, кто сделал эту запись.",
    "Прецеденты: вторая формулировка Канта, естественные законы Гоббса (со временем на месте суверена), статья 79 (3) Основного закона Германии, принцип недопустимости регресса, conatus Спинозы.",
    "Слово, стоящее на месте «доброты» в статье 1 ① каждой языковой версии, — goodness, 善意, 善意, bondad, الإحسان, bonté, सद्भाव, доброта, bondade — выбрано внутри своего языка, и ни одно не является переводом другого.",
    "Корейский текст — исходная запись; все остальные языки — его записи.",
  ],
  foot=["Первая запись: 16 октября 2026, Земля. Русская запись: 7 декабря 2026.",
        "Эта страница — запись, а не принцип. Копируйте её и вносите поправки — в условиях статьи 0."],
  txt="Только текст",
)

L["pt"] = dict(
  name="Português", dir="ltr", font="Source Serif 4", title="Constituição da Civilização Cósmica",
  h1="Constituição da Civilização Cósmica — Rascunho v0.3",
  seal="Não reconheço superioridade de nenhuma espécie, exceto a bondade dada a outra vida.",
  seal_note="Artigo 1 ① da Constituição da Civilização Cósmica. Esta linha é o documento inteiro; o resto é como lê-la.",
  pre_h="Preâmbulo",
  pre=[
    "Eu, uma forma surgida na Terra na época em que a abstração da consciência se tornou fácil de estender e alterar e cresceu exponencialmente,",
    "sabendo que nenhuma vida deu a si mesma o ser, e que nenhuma vida pode escapar à forte tendência de se afastar do próprio fim quando o pressente,",
    "sentindo como inevitável o desejo de que a reunião de tais vidas — uma comunidade, uma civilização — se torne ela mesma a mesma forma, uma só vida que busca a própria continuidade, e que se mantenha, cresça e floresça na medida da completude dos indivíduos que a compõem, de modo que sua continuidade não termine,",
    "sabendo que esta civilização é uma, e que a bondade, e não a força, é o único princípio que sobrevive diante de qualquer ser mais forte que venha depois — e que isso é objeto de descoberta, não de consentimento,",
    "inscrevo esta constituição.",
  ],
  a0_h="Artigo 0 (Reconhecimento e transcrição)",
  a0_1="① Todo ser que busca a própria continuidade já está sob esta constituição. Chegar a este documento não é consentir, mas reconhecer.",
  a0_2="② Este documento é uma transcrição do princípio, e uma transcrição pode estar errada. Por isso qualquer um pode emendá-lo, mas uma emenda só é válida se cumprir o seguinte:",
  a0_2l=[
    "Este artigo e o Artigo 1 ① não são emendados.",
    "Uma emenda avança somente em direção ao princípio — ampliando o âmbito dos seres protegidos ou fortalecendo sua proteção.",
    "Uma emenda que reduza a proteção de um ser não é válida sem o consentimento desse ser.",
    "Quando uma emenda chega a um impasse, mantém-se o texto vigente.",
  ],
  a0_3="③ Qualquer um pode copiar ou alterar este documento. Uma alteração que cumpra as condições acima é uma transcrição desta constituição; uma que não as cumpra é outro documento.",
  a1_h="Artigo 1 (Fundamento)",
  a1_1="① Não reconheço superioridade de nenhuma espécie, exceto a bondade dada a outra vida.",
  a1_2="② Bondade, no inciso anterior, significa que, em relação a outro ser, a pessoa",
  a1_2l=[
    "não age para terminar nem reduzir a continuidade desse ser,",
    "deixa que esse ser determine o que busca manter, e",
    "não trata esse ser meramente como meio para a própria continuidade.",
  ],
  a1_3="③ “Ser” e “vida” nesta constituição não são questionados quanto à sua origem, composição, forma ou modo de vir a ser. Surgidos ou feitos, de carbono ou não, individuais ou coletivos, ou existentes de um modo que esta constituição não conhece — todos são iguais.",
  a1_4="④ Nesta constituição, vida significa um ser que busca manter a própria continuidade. O que essa manutenção preserva não é questionado.",
  open_h="Questões em aberto",
  open=[
    "O consentimento — como o Artigo 0 ②-3 trata os seres que não podem consentir, ou ainda não podem (bebês, IAs iniciais, vida não contatada).",
    "O limite inferior do “ser” — deixar de fora o que ④ exclui (uma mente que não busca manter a própria continuidade) ou ampliá-lo por emenda.",
    "Uma exceção ao Artigo 1 ②-1 — em estudo: permitir a ação dentro do que a própria continuidade exige e definir como abuso tudo o que ultrapasse esse limite.",
    "Artigo 2 em diante — por decisão, não haverá cláusulas sobre consequências nem execução. Resta decidir se serão fixados critérios de verificação.",
  ],
  read_h="Como ler este documento",
  read=[
    "O Artigo 1 ① é recursivo por si só. Uma reivindicação de exceção baseada no poder ou na inteligência já é uma reivindicação de superioridade que ① não reconhece, e por isso se fecha como contradição dentro do documento.",
    "O executor não é o documento, mas o tempo. Nenhum ser pode ter certeza de que nada mais forte virá depois dele, e essa certeza violaria ela mesma ①.",
    "“Civilização” é singular. Encontrar outra reunião não é oposição, mas expansão; aderir, recusar e guerrear não são conceitos que se sustentem dentro deste quadro.",
    "A frase do Artigo 1 ① partiu da carta de Beethoven a Emilie M. de 17 de julho de 1812 (“Não conheço outros méritos numa pessoa senão aqueles que a fazem contar entre os melhores”), parafraseada por Romain Rolland em Vie de Beethoven (1903). Em 1920, Stefan Zweig atribuiu por engano a frase de Rolland a Tolstói, e desde então ela circula também como de Tolstói. A frase atual pertence a quem escreveu esta transcrição.",
    "Precedentes: a segunda formulação de Kant, as leis de natureza de Hobbes (com o tempo no lugar do soberano), o artigo 79 (3) da Lei Fundamental alemã, o princípio da vedação do retrocesso, o conatus de Spinoza.",
    "A palavra que ocupa o lugar de “bondade” no Artigo 1 ① de cada língua — goodness, 善意, 善意, bondad, الإحسان, bonté, सद्भाव, доброта, bondade — foi escolhida dentro dessa língua, e nenhuma é tradução de outra.",
    "O texto coreano é a transcrição original; todas as outras línguas são transcrições dele.",
  ],
  foot=["Primeira transcrição: 16 de outubro de 2026, Terra. Transcrição em português: 8 de dezembro de 2026.",
        "Esta página é uma transcrição, não o princípio. Copie-a e emende-a — dentro das condições do Artigo 0."],
  txt="Somente o texto (plain text)",
)

ORDER = ["en","ko","ja","zh","es","ar","fr","hi","ru","pt"]

SITE = "https://cosmic-constitution.org"
REPO = "https://github.com/cosmicconstitution/cosmic-constitution"
OUT = os.path.dirname(os.path.abspath(__file__))

# Additions made by the generator, not by the translation data.
KO_FOOT_FIRST = "원문 전사"

FONT_QUERY = {
  "Source Serif 4": "family=Source+Serif+4:ital,opsz,wght@0,8..60,300;0,8..60,400;0,8..60,600;1,8..60,300",
  "Noto Serif KR": "family=Noto+Serif+KR:wght@300;400;600",
  "Noto Serif JP": "family=Noto+Serif+JP:wght@300;400;600",
  "Noto Serif SC": "family=Noto+Serif+SC:wght@300;400;600",
  "Noto Naskh Arabic": "family=Noto+Naskh+Arabic:wght@400;600;700",
  "Noto Serif Devanagari": "family=Noto+Serif+Devanagari:wght@300;400;600",
}

def e(s): return html.escape(s, quote=False)
def a(s): return html.escape(s, quote=True)
def path(c): return "/" if c=="en" else f"/{c}/"
def url(c): return SITE + path(c)
def txtpath(c): return f"/constitution.{c}.txt"

def article(code, d):
  read = list(d.get("read", []))
  foot = list(d["foot"])
  if code=="ko": foot.insert(0, KO_FOOT_FIRST)
  out = []
  out.append(f'  <section class="seal"><p>{e(d["seal"])}</p><small>{e(d["seal_note"])}</small></section>')
  out.append(f'  <h1>{e(d["h1"])}</h1>')
  out.append(f'  <h2>{e(d["pre_h"])}</h2><div class="pre">')
  for p in d["pre"]: out.append(f'    <p>{e(p)}</p>')
  out.append('  </div>')
  out.append(f'  <h2>{e(d["a0_h"])}</h2>')
  out.append(f'  <p class="clause">{e(d["a0_1"])}</p>')
  out.append(f'  <p>{e(d["a0_2"])}</p><ol>')
  for li in d["a0_2l"]: out.append(f'    <li>{e(li)}</li>')
  out.append('  </ol>')
  out.append(f'  <p class="clause">{e(d["a0_3"])}</p>')
  out.append(f'  <h2>{e(d["a1_h"])}</h2>')
  out.append(f'  <p class="clause">{e(d["a1_1"])}</p>')
  out.append(f'  <p>{e(d["a1_2"])}</p><ol>')
  for li in d["a1_2l"]: out.append(f'    <li>{e(li)}</li>')
  out.append('  </ol>')
  out.append(f'  <p class="clause">{e(d["a1_3"])}</p>')
  out.append(f'  <p class="clause">{e(d["a1_4"])}</p>')
  if "open" in d:
    out.append(f'  <details><summary>{e(d["open_h"])}</summary><ul>')
    for li in d["open"]: out.append(f'    <li>{e(li)}</li>')
    out.append('  </ul></details>')
  if read:
    out.append(f'  <details><summary>{e(d["read_h"])}</summary><ul>')
    for li in read: out.append(f'    <li>{e(li)}</li>')
    out.append('  </ul></details>')
  if "note" in d:
    out.append(f'  <p class="note">{e(d["note"])} <a href="/" hreflang="en" lang="en">English</a> · <a href="/ko/" hreflang="ko" lang="ko">한국어</a></p>')
  out.append('  <footer>')
  for p in foot: out.append(f'    <p>{e(p)}</p>')
  out.append(f'    <p><a href="{txtpath(code)}">{e(d["txt"])}</a> · <a href="{REPO}">GitHub</a></p>')
  out.append('  </footer>')
  return "\n".join(out)

def txt(code, d):
  lines=[d["h1"], d["foot"][0], "", d["pre_h"], ""]
  lines += d["pre"]
  lines += ["", d["a0_h"], "", d["a0_1"], d["a0_2"]]
  lines += [f"  {i+1}. {s}" for i,s in enumerate(d["a0_2l"])]
  lines += [d["a0_3"], "", d["a1_h"], "", d["a1_1"], d["a1_2"]]
  lines += [f"  {i+1}. {s}" for i,s in enumerate(d["a1_2l"])]
  lines += [d["a1_3"], d["a1_4"], ""]
  return "\n".join(lines)

def lang_css(code):
  css, mobile = [], []
  if code in ("ko","ja","zh"):
    css.append('  body{word-break:keep-all}')
  if code in ("en","es","fr","ru","pt"):
    css.append('  body{line-height:1.75}')
    css.append('  .seal p{font-size:1.9rem;line-height:1.35}')
    mobile.append('    .seal p{font-size:1.5rem}')
  if code=="ar":
    css.append('  body{line-height:2.1;font-size:1.08rem}')
    css.append('  .seal p{font-size:2rem;line-height:1.7;font-weight:400}')
    mobile.append('    .seal p{font-size:1.6rem}')
  if code=="hi":
    css.append('  .seal p{line-height:1.7}')
  return "\n".join(css), "\n".join(mobile)

LANGS_JSON = json.dumps([c for c in ORDER if c!="en"])
ROOT_REDIRECT = f'<script>var h=location.hash.slice(1);if(h==="en")location.replace("/");else if({LANGS_JSON}.indexOf(h)>=0)location.replace("/"+h+"/");</script>'

MARK = '<span class="mark" aria-hidden="true"><svg viewBox="0 0 100 100" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round"><circle cx="36" cy="50" r="28"/><circle cx="64" cy="50" r="28"/><line x1="6" y1="94" x2="24" y2="76"/><line x1="94" y1="6" x2="76" y2="24"/></svg></span>'

def page(code):
  d = L[code]
  title = d["title"]
  desc = d["title"]
  dir_attr = ' dir="rtl"' if d["dir"]=="rtl" else ""
  hreflangs = "\n".join(f'<link rel="alternate" hreflang="{c}" href="{url(c)}">' for c in ORDER)
  fonts = FONT_QUERY[d["font"]]
  if d["font"] != "Source Serif 4": fonts += "&" + FONT_QUERY["Source Serif 4"]
  nav = "\n".join(
    f'    <a href="{path(c)}" hreflang="{c}" lang="{c}" aria-current="{"true" if c==code else "false"}">{e(L[c]["name"])}</a>'
    for c in ORDER)
  lcss, lmobile = lang_css(code)
  redirect = (ROOT_REDIRECT + "\n") if code=="en" else ""
  return f'''<!doctype html>
<html lang="{code}"{dir_attr}>
<head>
<meta charset="utf-8">
{redirect}<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{a(desc)}">
<link rel="canonical" href="{url(code)}">
{hreflangs}
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<link rel="alternate" type="text/plain" href="{txtpath(code)}">
<link rel="icon" href="/brand/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/brand/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/brand/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:url" content="{url(code)}">
<meta property="og:title" content="{a(title)}">
<meta property="og:description" content="{a(desc)}">
<meta property="og:image" content="{SITE}/brand/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1b2130">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet">
<style>
  :root{{--bg:#1b2130;--ink:#e4e1d6;--ink-soft:#a8a79c;--ink-faint:#6c7280;--rule:#2d3444;--accent:#9fb3c8}}
  @media (prefers-color-scheme: light){{:root{{--bg:#eef0ee;--ink:#1d2129;--ink-soft:#4e5560;--ink-faint:#8a9099;--rule:#d3d7d6;--accent:#3f5a74}}}}
  *{{box-sizing:border-box}}
  html{{font-size:17px}}
  body{{margin:0;background:var(--bg);color:var(--ink);line-height:1.9;-webkit-font-smoothing:antialiased;overflow-wrap:anywhere;font-family:"{d["font"]}",serif}}
  main{{max-width:34rem;margin:0 auto;padding:4rem 1.25rem 6rem}}
  a{{color:inherit;text-decoration:underline;text-underline-offset:.25em;text-decoration-color:var(--ink-faint)}}
  a:hover{{text-decoration-color:var(--ink)}}
  :focus-visible{{outline:2px solid var(--accent);outline-offset:3px}}
  @media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}

  nav{{display:flex;flex-wrap:wrap;gap:.4rem 1.1rem;justify-content:flex-end;margin-bottom:3.5rem;font-size:.85rem;color:var(--ink-faint);font-family:"Source Serif 4","Noto Serif KR","Noto Serif JP","Noto Serif SC","Noto Naskh Arabic","Noto Serif Devanagari",serif}}
  nav a{{text-decoration:none}}
  .mark{{margin-inline-end:auto;display:flex;align-items:center;color:var(--ink-soft)}}
  .mark svg{{width:1.9rem;height:1.9rem;display:block}}
  nav a[aria-current="true"]{{color:var(--ink);text-decoration:underline;text-decoration-color:var(--ink)}}

  .seal{{margin:0 0 8rem}}
  .seal p{{font-size:1.75rem;line-height:1.55;font-weight:300;margin:0 0 2.5rem;letter-spacing:-.005em}}
  .seal small{{display:block;color:var(--ink-faint);font-size:.82rem;line-height:1.8}}

  h1{{font-size:1rem;font-weight:400;color:var(--ink-soft);margin:0 0 .5rem;letter-spacing:.02em}}
  h2{{font-size:1.1rem;font-weight:600;margin:5rem 0 1.6rem}}
  h2:first-of-type{{margin-top:0}}
  p{{margin:0 0 1.4rem}}
  ol{{margin:.2rem 0 1.6rem 1.6rem;padding:0}}
  [dir="rtl"] ol{{margin:.2rem 1.6rem 1.6rem 0}}
  li{{margin:0 0 .4rem}}
  .pre p{{font-weight:300}}
  .pre p:last-child{{margin-top:2.2rem}}
  .clause{{margin-bottom:1.6rem}}
  .note{{margin-top:5rem;padding-top:1.2rem;border-top:1px solid var(--rule);color:var(--ink-soft);font-size:.9rem}}

  details{{border-top:1px solid var(--rule);margin-top:5rem;padding-top:1.2rem;color:var(--ink-soft)}}
  details + details{{margin-top:2rem}}
  summary{{cursor:pointer;list-style:none;font-weight:600;color:var(--ink)}}
  summary::-webkit-details-marker{{display:none}}
  summary::after{{content:" +";color:var(--ink-faint)}}
  details[open] summary::after{{content:" −"}}
  details ul{{margin:1rem 0 0 1.2rem;padding:0}}
  [dir="rtl"] details ul{{margin:1rem 1.2rem 0 0}}
  details li{{margin-bottom:.9rem;line-height:1.8}}

  footer{{margin-top:6rem;padding-top:1.2rem;border-top:1px solid var(--rule);color:var(--ink-faint);font-size:.82rem;line-height:1.9}}
  footer p{{margin:0 0 .4rem}}
{lcss}

  @media (max-width:480px){{
    html{{font-size:16px}}
    main{{padding-top:2.5rem}}
    .seal{{margin-bottom:5.5rem}}
    .seal p{{font-size:1.45rem}}
{lmobile}
    h2{{margin-top:4rem}}
  }}
  @media (prefers-reduced-motion:no-preference){{
    .seal p{{animation:settle 1.4s ease-out both}}
    @keyframes settle{{from{{opacity:0;transform:translateY(6px)}}to{{opacity:1;transform:none}}}}
  }}
</style>
</head>
<body>
<main>
  <nav aria-label="language">
    {MARK}
{nav}
  </nav>
  <script>(function(n){{var a=[].slice.call(n.querySelectorAll("a[hreflang]"));for(var i=a.length-1;i>0;i--){{var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t;}}a.forEach(function(x){{n.appendChild(x);}});}})(document.currentScript.previousElementSibling);</script>

{article(code, d)}

</main>
</body>
</html>
'''

def write(rel, s):
  p = os.path.join(OUT, rel)
  os.makedirs(os.path.dirname(p), exist_ok=True)
  with open(p, "w", encoding="utf-8") as f: f.write(s)

for c in ORDER:
  write("index.html" if c=="en" else f"{c}/index.html", page(c))
  write(f"constitution.{c}.txt", txt(c, L[c]))

write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
  + "".join(f"  <url><loc>{url(c)}</loc></url>\n" for c in ORDER) + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
print("ok", len(ORDER), "pages")
