"""Latest works, third batch of December 2026 (refresh of 27 Dec 2026): works that appeared or became known after the
refresh of 26 Dec 2026, and 2025-26 works the gallery had missed. Each W() names its own field. See data/src/_w.py.

Sources read on 27 Dec 2026 (besides the pipeline's own checks):
- papers: Crossref records and the abstracts on Crossref or OpenAlex; IxD&A: the article page;
- 刹海: the book page of 中国作家网 (publisher, date, ISBN, synopsis) and 中国青年报 (Nebula award, 18 Nov 2026);
- Introduction to Islamic Futures: the book review in Context (Crossref) and search listings of the author's and CPPFS pages, which refuse scripted requests;
- novels and films: English Wikipedia;
- arXiv, 12-26 December 2026 (speculative design, design fiction, science fiction, superforecasters): searched, nothing qualified."""
import _w
from _w import W

_w.FIELD = ""

WORKS = [
 # ───── theory / methods / speculative
 W("expectations", "paper", 2026, "Using the future in the present. Green hydrogen, promise and territorial acceptability in Magallanes, Chile", "Arturo Vallejos-Romero", "Futures", "",
   "Interviews in southern Chile show green hydrogen at work before it is built: promoters use its future to justify action now, while memories of extraction narrow that future.",
   "智利南部的访谈显示，绿氢尚未建成就已起作用：推动者借它的未来为当下行动辩护，而当地对资源开采的记忆又收窄了这一未来。",
   field="theory", also=["planetary"], doi="10.1016/j.futures.2026.103992", lenses=["ecology", "policy"], date="2026-12"),
 W("climate", "paper", 2026, "Counterintuitive climate futures: a participatory method for exploring societal responses when mitigation and climate impacts diverge",
   "Patrick W. Keys, Manjana Milkoreit, Michele-Lee Moore, et al.", "Environmental Research: Climate", "",
   "Workshops write eleven scenarios for futures that break the usual logic: little mitigation with mild impacts, or strong mitigation with severe ones, and ask how societies respond.",
   "工作坊写出十一个打破常规逻辑的情景：减排很少而影响轻微，或大力减排却影响严重，并追问社会将如何应对。",
   field="planetary", also=["methods"], doi="10.1088/2752-5295/aed246", lenses=["ecology"], date="2026-12"),
 W("after", "paper", 2026, "Participatory Speculative Design to Enter Unfamiliar Worlds of Policymaking and Possible Futures of Work in Manufacturing",
   "Ana Correia de Barros, Inês Silva, Mariana Pereira, et al.", "Interaction Design & Architecture(s) Journal 70", "",
   "A long-term study with factory workers in Portugal uses speculative design workshops to bring them into debates on policy and on the technologies that may change their work.",
   "在葡萄牙与制造业工人开展的长期研究：以思辨设计工作坊，让工人参与政策以及将改变其工作的技术的讨论。",
   field="speculative", also=["methods"], id="correiadebarros-2026-participatory-speculative-design", doi="10.55612/s-5002-070-005", lenses=["policy", "hci"], date="2026-12"),
 W("global", "book", 2026, "Introduction to Islamic Futures", "Ziauddin Sardar, Mirza Sarajkić", "International Institute of Islamic Thought / Centre for Postnormal Policy and Futures Studies",
   "https://ziauddinsardar.com/books/introduction-islamic-futures",
   "Defines Islamic futures as a field, sets its conceptual boundaries, and argues for its importance in navigating uncertain times.",
   "把“伊斯兰未来研究”界定为一个领域，划定其概念边界，并论证它对应对不确定时代的重要性。",
   field="futures", isbn="9798891934160", lenses=["decolonial"], date="2026", ol=False, og=False, trusted=True),

 # ───── AI narratives
 W("narratives", "paper", 2026, "AI characters and collective imaginaries", "Jan-Noël Thon, Lukas Roland Wilde", "MediArXiv", "",
   "Argues that film, television, comics and games almost always turn artificial intelligences into characters, and that these characters shape what people think generative AI is and should be.",
   "指出影视、漫画与游戏几乎总把人工智能写成角色，而这些角色又影响人们如何理解生成式 AI 是什么、应当是什么。",
   field="ai", also=["screen"], doi="10.33767/osf.io/nk4uy", lenses=["ai"], date="2026-12"),

 # ───── SF studies and art
 W("critical", "paper", 2026, "Speculative Petroleum Ecologies", "Carina Brand", "Extrapolation 67", "",
   "Reads the art of Tala Madani and Jala Wahid through Reza Negarestani's Cyclonopedia, and answers its masculine view of oil by linking petroleum to the reproductive body.",
   "借 Cyclonopedia 解读 Tala Madani 与 Jala Wahid 的艺术，并把石油与生育的身体相连，批评其男性化视角。",
   field="sfstudies", also=["hyperstition"], doi="10.3828/extr.2026.15", lenses=["feminist", "ecology"], date="2026-12"),
 W("critical", "paper", 2026, "“Theirstory” in Virtual Reality", "Margherita Fontana", "Extrapolation 67", "",
   "Studies Corinne Mazzoli's The Gossips' Chronicles (2024), live performance joined with VR, as feminist and transfeminist science fiction that retells history through queer paths.",
   "把 Corinne Mazzoli 融合现场表演与 VR 的作品（2024）读作女性主义科幻：以酷儿路径重述历史。",
   field="sfstudies", also=["experiential"], doi="10.3828/extr.2026.13", lenses=["feminist"], date="2026-12"),
 W("global", "paper", 2026, "Monuments for the Future", "Nat Muller", "Extrapolation 67", "",
   "Interview with artist Monira Al Qadiri on oil as cursed and magical substance and as research method, from Kuwait's pearl-diving past to environmental collapse.",
   "与艺术家 Monira Al Qadiri 的访谈：石油既是被诅咒的魔力之物，也是一种研究方法，从科威特的采珠往昔谈到环境崩溃。",
   field="futurisms", also=["sfstudies"], doi="10.3828/extr.2026.16", lenses=["decolonial", "ecology"], date="2026-12"),
 W("studies", "paper", 2026, "Pluribus as Realized Utopia", "Bülent Diken, Gülçin Çaktuğ Kurt", "Sociology Lens", "",
   "Reads Vince Gilligan's series as a utopia already achieved, happy, peaceful and united, where ethics and politics become redundant and flattery and flattened values take over.",
   "把文斯·吉利根的剧集读作已经实现的乌托邦：幸福、和平、统一，伦理与政治因此多余，剩下的是奉承与价值的扁平化。",
   field="utopia", also=["screen"], doi="10.1111/johs.70107", date="2026-12"),
 W("critical", "paper", 2026, "The Origin and Future of Climate Fiction: From Narratives of Inevitability to Modes of Engagement", "Ammar Aqeeli", "Ars Aeterna 18(2)", "",
   "Argues that climate fiction works best when the warnings of extrapolative realism, which can leave readers passive, are joined to the open visions of critical utopia.",
   "主张气候小说应把推演式现实主义的警告（容易令读者消极）与批判性乌托邦的开放愿景结合起来，才最有力量。",
   field="sfstudies", also=["utopia"], doi="10.17846/aa-2026-18-2-57-77", lenses=["ecology"], date="2026-12"),
 W("global", "paper", 2026, "Geographical images of Antarctica in Soviet science fiction", "Ilya Isaev", "InterCarto. InterGIS 32", "",
   "Finds some three dozen Soviet SF works set in or mentioning Antarctica, most from 1957 to 1965, and maps the places where they put mines, settlements and alien encounters.",
   "找出约三十余部以南极为背景或提及南极的苏联科幻，多写于 1957—1965 年，并把其中的资源、定居点与外星相遇之地绘成地图。",
   field="sfstudies", doi="10.35595/2414-9179-2026-4-32-92-102", date="2026-12"),

 # ───── novels
 W("chinese", "fiction", 2025, "刹海", "陈楸帆 (Chen Qiufan)", "花城出版社",
   "https://www.chinawriter.com.cn/n1/2025/1127/c405064-40612886.html",
   "On a zero-emission artificial island hosting a decisive climate summit, tycoons, activists, displaced islanders and a girl from coastal China collide; Galaxy and Chinese Nebula awards, 2026.",
   "一座零排放人工岛上将召开决定人类命运的环境大会，资本巨头、环保者、流离的原住民与来自南方沿海的少女在此交汇；2026 年获银河奖与华语科幻星云奖。",
   field="sflit", lenses=["chinese", "ecology", "ai"], date="2025-09", id="chen-2025-chahai", expect="刹海", isbn="9787574906112", ol=False, og=False),
 W("contemporary", "fiction", 2026, "Exit Party", "Emily St. John Mandel", "Alfred A. Knopf", "",
   "In 2031 a coup and civil war have broken the United States into republics and militia lands; in an alternate reality the country survives as an oppressive one-party state.",
   "2031 年，政变与内战使美国分裂为多个共和国和民兵割据地；而在另一重现实里，它仍是一个压迫性的一党制国家。",
   field="sflit", also=["utopia"], date="2026-09", wiki="Exit Party"),

 # ───── screen
 W("film-now", "film", 2026, "Klara and the Sun", "Taika Waititi", "Columbia Pictures", "",
   "Film of Kazuo Ishiguro's novel: in a world where children's intelligence is enhanced by gene therapy, an android companion believes the Sun can heal the sick girl she was bought for.",
   "改编自石黑一雄的小说：在以基因疗法增强儿童智力的世界里，陪伴机器人克拉拉相信太阳能治好她所陪伴的患病女孩。",
   field="screen", also=["ai"], lenses=["ai", "bio"], date="2026-10", wiki="Klara and the Sun (film)", yt="Klara and the Sun Official Trailer|Sony", commons=False),
 W("film-now", "film", 2026, "Mercy", "Timur Bekmambetov", "Amazon MGM Studios", "",
   "A detective accused of killing his wife has 90 minutes to prove his innocence to an artificial intelligence that acts as judge, or be executed.",
   "一名警探被控杀妻，必须在 90 分钟内向担任法官的人工智能证明自己清白，否则将被处决。",
   field="screen", also=["ai"], lenses=["ai", "policy"], date="2026-01", wiki="Mercy (2026 film)", yt="Mercy Official Trailer|Amazon MGM", commons=False),
]

LEADS = [
 {"title": "王诺诺《脑洞问答机：关于人类未来的20种想象》 (四川大学出版社; Galaxy Award, best original book, 2026)",
  "why": "Publisher and premise confirmed on 中国作家网 (from her 2021 column in 科幻世界); publication year not yet found."},
 {"title": "Futures, December 2026: Hirvilammi et al. (doi 10.1016/j.futures.2026.103996), Kristiansen & Karsten (10.1016/j.futures.2026.103994), Kyere (10.1016/j.futures.2026.103991), Akbar (10.1016/j.futures.2026.104000)",
  "why": "Confirmed on Crossref, but no abstract could be read, so no one-line idea was written."},
 {"title": "European Parliament Policy Foresight Unit, four scenarios for the EU in 2040 (Reacting, Sharing, Juggling, Balancing)",
  "why": "Seen only in press reports of a leaked paper; add when the Parliament publishes it."},
 {"title": "Song Mingwei, 'Exploring Future Possibilities of Science Fiction in the Age of AI', Journal of Digital Humanities and Science Fiction Studies (doi 10.64058/dhsfs260202efpsf)",
  "why": "Confirmed on Crossref; abstract not read."},
]
