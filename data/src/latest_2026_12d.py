"""Latest works, fourth batch of December 2026 (refresh of 30 Dec 2026): works that appeared or became known after the
refresh of 27 Dec 2026, and 2025-26 works the gallery had missed. Each W() names its own field. See data/src/_w.py.

Sources read on 30 Dec 2026 (besides the pipeline's own checks):
- papers: Crossref records and the abstracts on Crossref or OpenAlex;
- Suleyman's essay on his own site; Piper's article on The Argument (the part before the paywall: the graded 2026 predictions);
- Fabrications: the Grove Atlantic book page and a bookseller's copy of the publisher's synopsis;
- 脑洞问答机: the Douban book page (publisher, date, ISBN, synopsis);
- Gliff, A Guardian and a Thief and the films: English Wikipedia; Dublin Literary Award also on Literary Hub, 18 Dec 2026;
- arXiv: the API refused every query (429); only the titles in the past-week listings of cs.CY and cs.HC were read, nothing qualified."""
import _w
from _w import W

_w.FIELD = ""

WORKS = [
 # ───── theory / hyperstition / methods
 W("sfreal", "paper", 2026, "The Fiction is the Infrastructure: Towards a Sociology of Materialized Science Fiction", "Ali Rıza Taşkale", "The British Journal of Sociology", "",
   "Traces how money, companies and state power turn selected science fiction stories into lasting infrastructure, from AI data centres to SpaceX, and asks who can make an imagined future binding.",
   "追踪资本、公司与国家权力如何把选中的科幻故事变成持久的基础设施，从 AI 数据中心到 SpaceX，并追问谁有能力让想象的未来具有约束力。",
   field="hyperstition", also=["theory"], doi="10.1111/1468-4446.70207", lenses=["business", "ai"], date="2026-12"),
 W("imaginaries", "paper", 2026, "Just or Fast Energy Transition: The Public–Private Shift in Nuclear Fusion Research as a Clash of Sociotechnical Imaginaries", "Alessio Giacometti",
   "Science, Technology, & Human Values", "",
   "Expert discourse on nuclear fusion splits into two imaginaries: ITER's “just fusion” as a common good, and the start-ups' “fast fusion”, which puts market efficiency before energy justice.",
   "关于核聚变的专家话语分成两种想象：ITER 把聚变视为公共品的“公正聚变”，与初创公司把市场效率置于能源正义之上的“快速聚变”。",
   field="theory", also=["planetary"], doi="10.1177/01622439261519036", lenses=["policy", "business"], date="2026-12"),
 W("imaginaries", "paper", 2026, "The shifting socio-technical imaginaries of personal protective equipment (PPE) in China’s pandemic responses (2020–2022)", "Xuanxuan Tan, Andy Ke Zhu",
   "Science as Culture", "",
   "Follows the white protective suit, nicknamed Da Bai, through Chinese social media: from heroic promise of a competent state, to bureaucratic control, to a normalised emergency order.",
   "在中国社交媒体中追踪被称作“大白”的防护服：从彰显国家能力的英雄想象，到官僚化的管控，再到常态化的紧急秩序。",
   field="theory", doi="10.1080/09505431.2026.2777502", lenses=["chinese", "policy"], date="2026-12"),
 W("expectations", "paper", 2026, "Humanistic AI and quantum sovereignty: national imaginaries and future visions in Italian technology narratives", "Suania Acampa", "Society Register 10", "",
   "Compares Italy's strategies with expert interviews: AI is told as humanistic renewal, quantum as sovereignty and security, and experts doubt the conditions for delivering either vision.",
   "对照意大利国家战略与专家访谈：AI 被讲成人文复兴，量子技术被讲成主权与安全，而专家怀疑实现这些愿景的条件是否具备。",
   field="theory", also=["ai"], doi="10.14746/sr.55451", lenses=["ai", "policy"], date="2026-11"),
 W("time", "paper", 2026, "Chronoschisms: how imagined futures reorganize memorable pasts", "Victoria Fareld", "Rethinking History", "",
   "Reads monument conflicts, from Rhodes Must Fall to Mexico City's feminist antimonument, as moments when an imagined future unsettles what is worth remembering about the past.",
   "从 Rhodes Must Fall 到墨西哥城的女性主义“反纪念碑”，把纪念碑之争解读为想象的未来动摇了过去何者值得记住。",
   field="theory", doi="10.1080/13642529.2026.2780846", lenses=["decolonial", "feminist"], date="2026-12"),
 W("visioning", "paper", 2026, "Producing comfort futures", "Martin Berg, Maria Engberg, Katarzyna Gruszka", "Journal of Digital Social Research 8", "",
   "Four months inside a participatory foresight project on digital work show how feeling at home in a method yields “comfort futures” that leave contested claims unsettled.",
   "在一个关于数字工作的参与式前瞻项目中观察四个月：参与者对方法越自在，越容易产出回避争议的“舒适未来”。",
   field="methods", doi="10.33621/jdsr.v8i364951", lenses=["ai", "business"], date="2026-12"),
 W("visioning", "paper", 2026, "Beyond Conservation: Strategic Foresight as New Methodology for Heritage Participatory Conservation", "Alessia Strozzi, Chiara Mariotti", "Restauro Archeologico 34", "",
   "Brings foresight into the care of contested built heritage: with a facilitator, a community works through possible scenarios and shares the decision on what becomes of the place.",
   "把前瞻方法引入有争议的建筑遗产保护：在引导者协助下，社区探索多种可能情景，并共同决定遗产的去向。",
   field="methods", doi="10.36253/rar-22008", lenses=["city"], date="2026-12"),

 # ───── design
 W("exhibitions", "paper", 2026, "Memento Eligere: Design Fiction as Method for Longevity Equity Research", "Nicola Palmarini, Beatrice Ferrarini, Aylin Tschoepe, Camilla Borghi", "Innovation in Aging 10", "",
   "At the Triennale Milano, over 7,000 visitors to a fictional Republic of Longevity chose recipes for a long life from its ministries, and preferred joy and company to self-optimisation.",
   "在米兰三年展虚构的“长寿共和国”里，七千多名观众从各“部委”挑选长寿配方，结果更偏爱快乐与相伴，而非自我优化。",
   field="experiential", also=["designfiction"], doi="10.1093/geroni/igag127.2212", lenses=["policy"], date="2026-12"),

 # ───── futurisms
 W("global", "paper", 2026, "Sinofuturism Reconsidered", "Guangyi Li (李广益)", "Oxford Research Encyclopedia of Literature", "",
   "Criticises Sinofuturism as an Orientalist picture of China as inhuman future Other, and sets against it Fan Wennan's China 2098, Ken Liu's silkpunk and The Wandering Earth.",
   "批评“中华未来主义”把中国塑造成非人的未来他者，延续东方主义；并以范文南的《中国2098》、刘宇昆的丝绸朋克与《流浪地球》提出另一种想象。",
   field="futurisms", also=["sfstudies"], id="li-2026-sinofuturism-reconsidered", doi="10.1093/9780197851470.003.1550", lenses=["chinese", "decolonial"], date="2026-12"),
 W("afro", "paper", 2026, "Load-Bearing Imagination: Afrofuturism as Institutional Infrastructure in Black Opera", "Tifara Brown", "Journal of Black Opera and Music Theatre 2", "",
   "Argues that Afrofuturism builds lasting institutions as well as images, through the making of the opera LALOVAVI with Cincinnati Opera and The Black Opera Project.",
   "以与辛辛那提歌剧院等合作的歌剧 LALOVAVI 为例，主张非洲未来主义不仅生产图像，也能建立持久的制度。",
   field="futurisms", doi="10.36950/j-bom.2813-7906.2026.1.1", lenses=["black"], date="2026-12"),
 W("hopeful", "paper", 2026, "Sustainable lifestyles in contemporary solarpunk", "Gregers Andersen, Karl Emil Rosenbæk Reetz", "Handbook of Research on Sustainable Lifestyles (Edward Elgar)", "",
   "Reads solarpunk stories as a speculative design apparatus for ways of living, built on three things: self-sufficiency, collaboration and ecological sensibility.",
   "把太阳朋克故事读作一种关于生活方式的思辨设计装置，其核心有三：自给自足、协作与生态感受力。",
   field="futurisms", also=["speculative"], doi="10.4337/9781035324040.00035", lenses=["ecology"], date="2026-12"),

 # ───── SF studies and SF as method
 W("critical", "paper", 2026, "Art History and/as Speculative Fiction", "Amy Hamlin", "Art History Pedagogy & Practice 9(2)", "",
   "Uses Octavia E. Butler's fiction to teach art history: ask “what if?” before “what is known?”, and imagine what survives once the institutions of the Western canon have collapsed.",
   "用奥克塔维娅·巴特勒的小说来教艺术史：先问“假如”，再问“已知什么”，并想象西方正典的机构崩塌之后还有什么留存。",
   field="sfstudies", also=["sfmethod"], doi="10.14713/ahpp.v9i2.2231", lenses=["black", "feminist"], date="2026-12"),
 W("critical", "paper", 2026, "Loneliness as governance: isolation, insecurity, and control in Margaret Atwood’s speculative fiction", "Cha Li, Xia Yuan", "Humanities and Social Sciences Communications", "",
   "Reads The Handmaid's Tale, MaddAddam and The Heart Goes Last with Arendt and Bauman: loneliness is produced by power, and keeps people manageable by dissolving the bonds of resistance.",
   "借阿伦特与鲍曼重读《使女的故事》、《疯癫亚当》三部曲与《最后死亡的是心脏》：孤独由权力制造，它瓦解反抗所需的纽带，使人易于管控。",
   field="sfstudies", also=["utopia"], doi="10.1057/s41599-026-09762-9", lenses=["feminist"], date="2026-12"),
 W("critical", "paper", 2026, "Kosmiczne kajdany. Kwestia robotnicza w niskobudżetowych filmach science fiction schyłku wieku", "Wojciech Sitek", "Przestrzenie Teorii 46", "",
   "“Cosmic shackles”: in low-budget SF films of the 1980s and 1990s, space workers appear as nameless labourers, slaves or threats, and capitalism as a horizon no one can leave.",
   "《宇宙镣铐》：在 1980—90 年代的低成本科幻片里，太空工人多是无名劳力、奴隶或威胁，资本主义则是无法逾越的地平线。",
   field="sfstudies", also=["screen"], doi="10.14746/pt.2026.46.11", date="2026-12"),
 W("sfscience", "paper", 2026, "Learning Through Future Worlds: Exploring Pedagogical Value of Science Fiction for Education for Sustainable Development", "Mehmet Galip Zorba, Arda Arıkan", "Sustainable Development", "",
   "Over ten weeks, 88 literature students in Türkiye read and discussed science fiction as sustainability education; systems thinking was the competence it exercised most.",
   "土耳其 88 名文学专业学生用十周阅读并讨论科幻，作为可持续发展教育；其中锻炼最多的是系统思维。",
   field="sfmethod", also=["planetary"], doi="10.1002/sd.72044", lenses=["ecology"], date="2026-12"),

 # ───── AI futures
 W("forecasting", "essay", 2026, "15 Predictions for AI in 2027", "Mustafa Suleyman", "mustafa-suleyman.ai", "https://mustafa-suleyman.ai/15-predictions-for-ai-in-2027",
   "The head of Microsoft AI, “deeply shaken”, forecasts vastly larger training runs, self-improving AI and a major cyber attack, and asks labs and states to cooperate.",
   "微软 AI 负责人自称“深感震动”，预测 2027 年训练算力暴增、AI 自我改进、关键设施遭大规模网络攻击，并呼吁实验室与各国合作。",
   field="ai", also=["futures"], lenses=["ai", "policy"], date="2026-12"),
 W("forecasting", "essay", 2026, "3 things I think will happen with AI in 2027", "Kelsey Piper", "The Argument", "https://www.theargumentmag.com/p/3-things-i-think-will-happen-with",
   "A journalist grades her own AI forecasts for 2026 in public, from A to C-minus, before making new ones: progress was faster than she expected, the flood of AI text slower.",
   "一位记者先公开为自己对 2026 年的 AI 预测打分（从 A 到 C-），再作新的预测：技术进步比预想更快，AI 文字的泛滥则比预想更慢。",
   field="ai", also=["methods"], lenses=["ai"], date="2026-12"),

 # ───── fiction
 W("contemporary", "fiction", 2026, "Fabrications", "Zachary Mason", "Grove Press", "https://groveatlantic.com/book/fabrications/",
   "Stories of a near future told by its artificial intelligences: some speak for nature in law, one clones its dead owner over centuries, one steadies a woman with dementia.",
   "由人工智能讲述的近未来故事集：有的代表自然成为法律主体，有的在数百年间一再克隆已故的主人，有的陪护失智的女子。",
   field="sflit", also=["ai"], isbn="9780802168665", lenses=["ai"], date="2026-12", ol=False, og=False,
   img=[{"url": "https://groveatlantic.com/core/wp-content/uploads/2026/03/9780802168665_FC.jpg", "kind": "cover", "credit": "© Grove Atlantic",
         "licence": "© Grove Atlantic, from the publisher page", "source": "https://groveatlantic.com/book/fabrications/"}]),
 W("chinese", "fiction", 2025, "脑洞问答机：关于人类未来的20种想象", "王诺诺 (Wang Nuonuo)", "四川大学出版社", "https://book.douban.com/subject/37558716/",
   "Twenty short stories from a column in Science Fiction World, each answering one “what if” question, on starflight, mind uploading, AI and remade environments; Galaxy Award, 2026.",
   "选自《科幻世界》同名专栏的二十个短篇，每篇回答一个“脑洞问题”，涉及星际探索、意识上传、人工智能与环境改造；2026 年获银河奖。",
   field="sflit", id="wang-2025-naodong-wendaji", isbn="9787569080117", lenses=["chinese", "ai"], date="2025-09", expect="脑洞问答机", ol=False, og=False),
 W("dystopias", "fiction", 2024, "Gliff", "Ali Smith", "Hamish Hamilton", "",
   "Two young siblings try to stay free in a near-future authoritarian state; full of wordplay, the novel won the 2026 Dublin Literary Award.",
   "在不远未来的威权国家里，一对年幼的手足设法保持自由；这部充满文字游戏的小说获 2026 年都柏林文学奖。",
   field="utopia", also=["sflit"], date="2024-10", wiki="Gliff"),
 W("climate", "fiction", 2025, "A Guardian and a Thief", "Megha Majumdar", "Alfred A. Knopf", "",
   "One week in a climate-stricken near-future Kolkata: a family about to leave for America loses its climate visas to a young thief looking for food.",
   "气候灾变后不远未来的加尔各答，一周之内：即将赴美的一家人，被一个找食物的年轻小偷偷走了气候签证。",
   field="sflit", also=["planetary"], lenses=["ecology"], date="2025", wiki="A Guardian and a Thief"),

 # ───── screen
 W("film-now", "film", 2026, "DreamQuil", "Alex Prager", "", "",
   "In a polluted city where friends meet in virtual reality, a woman goes away for a mind-resetting therapy and returns to find an android double doing her life better than she does.",
   "在污染严重、朋友只在虚拟现实中相见的城市里，一名女子离家接受“重置心智”疗法，回来却发现替身机器人把她的生活过得更好。",
   field="screen", also=["ai"], lenses=["ai", "feminist"], date="2026-10", wiki="DreamQuil", yt="Dreamquil 2026 Official Trailer Watch At Home|Paramount Movies", commons=False),
 W("film-now", "film", 2026, "星河入梦 (Per Aspera Ad Astra)", "韩延 (Han Yan)", "", "",
   "On decades-long star voyages, sleepers live in dreams they design themselves; when the dream system fails, an administrator and the captain must wake the crew from inside.",
   "在长达数十年的星际航行中，休眠者活在自己设计的梦里；梦境系统失灵后，管理员与舰长必须从梦中唤醒船员。",
   field="screen", id="han-2026-per-aspera-ad-astra", lenses=["chinese"], date="2026-02", wiki="Per Aspera Ad Astra (2026 film)", yt="Per Aspera Ad Astra International Trailer 星河入梦 国际预告|CMC Pictures", commons=False),
]

LEADS = [
 {"title": "Futures, December 2026: Tabouret, 'Reservoirs as environing infrastructures' (doi 10.1016/j.futures.2026.103997)",
  "why": "Confirmed on Crossref, but no abstract could be read, so no one-line idea was written."},
 {"title": "Soto-Ferrari & Dobrian, 'Four futures of medical education', Technological Forecasting and Social Change 236 (doi 10.1016/j.techfore.2026.125010)",
  "why": "Confirmed on Crossref; no abstract could be read."},
 {"title": "Designing Otherwise: Speculative Futures (TMU, DesignTO, Toronto, 22-31 Jan 2027); Occupy Time (FUTURES, Riga, from 22 Jan 2027)",
  "why": "Announced exhibitions seen only in search results; add after they open, from the organisers' pages."},
]
