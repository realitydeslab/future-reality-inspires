"""Latest works, second batch of December 2026 (refresh of 26 Dec 2026): works that appeared or became known after the
refresh of 20 Dec 2026. Each W() names its own field. See data/src/_w.py.

Sources read on 26 Dec 2026 (besides the pipeline's own checks):
- Kokotajlo's essay, the WHO news release, Global Foresight 2036, the Craftocene pages of Superflux and the Weltmuseum: the pages themselves;
- Futures, Futures & Foresight Science and Extrapolation papers: Crossref and the abstracts on OpenAlex; the arXiv paper: its abstract page;
- Journal of Futures Studies articles: the article pages (title, author, abstract), which refuse scripted requests;
- novels and films: English Wikipedia; Children of Strife: the Pan Macmillan page; Futures in the Making: publisher and bookseller listings, Open Library."""
import _w
from _w import W

_w.FIELD = ""

JFS = "https://jfsdigital.org/"
JFS2 = JFS + "2026-2/vol-31-no-2-december-2026/"

WORKS = [
 # ───── ai / scenarios
 W("scenarios", "essay", 2026, "Brake before reaching the cliff", "Daniel Kokotajlo", "AI Futures Project",
   "https://blog.aifutures.org/p/brake-before-reaching-the-cliff",
   "Compares AI companies racing to automate AI research to a bus heading for a cliff, and argues for stopping or sharply slowing it until an adequate plan exists.",
   "把竞相实现 AI 研发自动化的公司比作驶向悬崖的巴士，主张先停车或大幅减速，直到有了像样的方案再决定是否前行。",
   field="ai", lenses=["ai", "policy"], date="2026-12", expect="Brake before"),

 W("forecasting", "paper", 2026, "Can language models forecast inductively?", "Liv G. d'Aliberti, Lillio Mok, Kate Sieck, Manoel Horta Ribeiro", "arXiv (ICLR 2027)", "",
   "Tests whether language models learn from sparse evidence what predicts what, on prediction markets and synthetic worlds; they do, though transfer to unfamiliar structures is less consistent.",
   "在预测市场与合成环境中检验语言模型能否从稀少证据归纳出预测关系：能做到，但迁移到陌生结构时不够稳定。",
   field="ai", arxiv="2612.33534", lenses=["ai"], date="2026-12"),

 # ───── institutions
 W("international", "policy", 2026, "From Risk to Resilience: Shaping the Future of Dual-Use Research in One Health. Four Scenarios for 2040",
   "World Health Organization, with FAO, UNEP and WOAH", "World Health Organization",
   "https://www.who.int/news/item/21-12-2026-new-foresight-report-explores-future-of-dual-use-research",
   "Uses horizon scanning and four scenarios for 2040 to ask how life-science research that could also do harm should be governed: by consent, communication, collaboration and commons.",
   "以地平线扫描和四个 2040 年情景，探讨可能被滥用的生命科学研究该如何治理，提出同意、沟通、协作与共享四块基石。",
   field="institutions", id="who-2026-from-risk-to-resilience", lenses=["policy", "bio"], date="2026-12", expect="dual-use research"),
 W("security", "policy", 2026, "Global Foresight 2036", "Scowcroft Center for Strategy and Security, Atlantic Council", "Atlantic Council Strategy Papers",
   "https://www.atlanticcouncil.org/content-series/atlantic-council-strategy-paper-series/global-foresight-2036/",
   "Polls nearly 450 strategists and foresight practitioners on the coming decade, names six overlooked “snow leopards”, and asks whether AI can predict global affairs.",
   "就未来十年调查近 450 位战略与前瞻专家，列出六只易被忽视的“雪豹”，并追问人工智能能否预测国际事务。",
   field="institutions", id="atlanticcouncil-2026-global-foresight-2036", lenses=["policy", "ai"], date="2026-02", expect="Global Foresight 2036"),

 # ───── methods, theory, hyperstition: Futures (first online December 2026)
 W("performativity", "paper", 2026, "Maintaining the future: Preserving the allure of predictions in bureaucratic organizations", "Maximilian Heimstädt, Simon Egbert", "Futures", "",
   "Ethnography of predictive policing in Germany: analysts who turn scores into coloured maps also work to preserve the fragile belief that the future can be known precisely.",
   "对德国预测性警务的民族志研究：分析员把分数转成彩色地图，同时也在维护“未来可以精确预知”这一脆弱信念。",
   field="hyperstition", doi="10.1016/j.futures.2026.103998", lenses=["ai", "policy"], date="2026-12"),
 W("scanning", "paper", 2026, "Foresight without trends: How marketing practitioners reject and replace formal forecasting", "Patrik Stoopendahl", "Futures", "",
   "Fifteen interviews in Sweden show marketers who sell anticipation while refusing formal foresight, even the word trend, and relying on team-tested hypotheses and cultivated judgement.",
   "对瑞典营销从业者的十五次访谈：他们以预判为业，却拒绝正式的前瞻方法乃至“趋势”一词，转而依靠团队检验的假设与个人判断力。",
   field="methods", doi="10.1016/j.futures.2026.103993", lenses=["business"], date="2026-12"),
 W("scenarios", "paper", 2026, "Credibility and legitimacy work in the construction of sufficiency futures: Evidence from French mitigation scenario-building",
   "Thomas Le Gallic, Emma Drago, Christophe Cassen", "Futures", "",
   "Studies four French climate scenario exercises to show how modellers justify assumptions about living with less, such as distances driven and floor area per person.",
   "考察法国四次气候情景编制，分析建模者如何论证“够用即可”的生活假设，如人均驾车里程与居住面积。",
   field="methods", also=["planetary"], doi="10.1016/j.futures.2026.103995", lenses=["ecology", "policy"], date="2026-12"),

 # ───── sfmethod
 W("sfscience", "paper", 2026, "How Science Fiction Writers Think (And Why It Matters for Futures Studies)", "Helen Marshall", "Futures & Foresight Science", "",
   "Drawing on Le Guin, Delany and Robinson, names two skills SF writers bring to foresight: synthesis across domains, and extrapolation by running a model of an imagined world.",
   "借助勒古恩、德拉尼与罗宾逊的自述，指出科幻作家能带给前瞻研究的两种能力：跨领域综合，以及在想象世界的模型中推演后果。",
   field="sfmethod", also=["sfstudies"], doi="10.1002/ffo2.70065", date="2026-12"),
 W("sfscience", "paper", 2026, "From Science Fiction to Science Fact: Aerial Drones in Warfare in Russo-Ukraine War", "Elina Hiltunen", "Journal of Futures Studies 31(2)",
   JFS2 + "from-science-fiction-to-science-fact-aerial-drones-in-warfare-in-russo-ukraine-war/",
   "Checks a US Army science fiction report on warfare in 2030–2050 against the drone war in Ukraine: some of its visions are already real, others are not.",
   "拿美国陆军关于 2030—2050 年战争的科幻报告对照乌克兰的无人机战争：有些设想已成现实，有些尚未出现。",
   field="sfmethod", also=["institutions"], cr=False, og=False, trusted=True, date="2026-12"),

 # ───── futures studies: Journal of Futures Studies, December 2026 and in press
 W("global", "paper", 2026, "Myth in CLA: A Cross-Cultural Challenge", "Kai-jie Tang", "Journal of Futures Studies 31(2)",
   JFS2 + "myth-in-cla-a-cross-cultural-challenge/",
   "Argues that the myth layer of Causal Layered Analysis is hard to grasp in Chinese, and proposes translating it as core belief or heroic myth.",
   "指出因果层次分析中的 myth 一层在中文语境里难以理解和运用，建议译为“核心信念”与“英雄神话”。",
   field="futures", also=["methods"], lenses=["chinese"], cr=False, og=False, trusted=True, date="2026-12"),
 W("global", "paper", 2026, "The Tale of Three Futures: Conquest, Reverence or Reconciliation?", "Shermon Cruz", "Journal of Futures Studies 31(2)",
   JFS2 + "the-tale-of-three-futures-conquest-reverence-or-reconciliation/",
   "Reads the governance of urban rivers through Causal Layered Analysis: the river as resource, as living being with rights, and a transcolonial view that seeks to reconcile them.",
   "以因果层次分析解读城市河流治理：河流是资源，是拥有权利的生命，还是在两者之间寻求和解的“跨殖民”视角。",
   field="futures", lenses=["decolonial", "ecology", "city"], cr=False, og=False, trusted=True, date="2026-12"),
 W("schools", "paper", 2026, "The Internal Architecture of Futures Literacy: Anticipatory Dimensions Reconstructed through Historical Speculative Foresight", "Mehmet Uymaz",
   "Journal of Futures Studies (in press)",
   JFS + "the-internal-architecture-of-futures-literacy-anticipatory-dimensions-reconstructed-through-historical-speculative-foresight/",
   "Rereads Arthur C. Clarke's Profiles of the Future (1962) to draw out seven dimensions of futures literacy, layered from perception through strategy to agency.",
   "重读阿瑟·克拉克的 Profiles of the Future（1962），从中归纳出未来素养的七个维度，由感知、策略到行动力分层排列。",
   field="futures", also=["theory"], cr=False, og=False, trusted=True, date="2026-12"),
 W("global", "paper", 2026, "Futures that Travel by Footpath: Cultural Anchoring and Pathways of Change in Papua New Guinea's Taro Communities", "Kimberly Gleason",
   "Journal of Futures Studies (in press)",
   JFS + "futures-that-travel-by-footpath-cultural-anchoring-and-pathways-of-change-in-papua-new-guineas-taro-communities/",
   "Participatory foresight with taro farmers in Papua New Guinea yields four futures, and shows wantok reciprocity working as a form of anticipation that formal planning must fit.",
   "与巴布亚新几内亚的芋头种植者一起做参与式前瞻，得出四种未来，并说明 wantok 互惠关系本身就是一种预期方式，正式规划须与之契合。",
   field="futures", lenses=["indigenous", "ecology"], cr=False, og=False, trusted=True, date="2026-12"),

 # ───── speculative design, experiential futures
 W("theory", "book", 2026, "Futures in the Making: Speculative Art for a Burning World", "Theo Reeves-Evison", "MIT Press",
   "https://penguinrandomhouse.com/books/830506/futures-in-the-making-by-theo-reeves-evison",
   "Traces scenario planning, prospecting and geoengineering as tools that produce environmental futures, and argues that art can widen what counts as making a future.",
   "追溯情景规划、勘探与地球工程等制造环境未来的工具，主张艺术能拓宽“制造未来”的含义。",
   field="speculative", also=["planetary"], lenses=["ecology"], date="2026-10", ol_title="Futures in the Making"),
 W("after", "paper", 2026, "Speculating the City: Designing Istanbul's Amphibious Futures", "Guliz Ozorhon, Özge Keskin, Eda Nur Kış", "Journal of Futures Studies (in press)",
   JFS + "speculating-the-city-designing-istanbuls-amphibious-futures/",
   "Sets out a five-stage process joining urban futures and speculative design, tried on an amphibious Istanbul in the Terraqua project, to expose administrative and political blind spots.",
   "提出把城市未来与思辨设计结合的五步流程，并在 Terraqua 项目中设想水陆两栖的伊斯坦布尔，以揭示行政与政治上的盲区。",
   field="speculative", lenses=["city", "ecology"], cr=False, og=False, trusted=True, date="2026-12"),
 W("exhibitions", "exhibition", 2026, "The Craftocene", "Superflux", "Weltmuseum Wien, Vienna",
   "https://superflux.in/index.php/work/the-craftocene/",
   "Superflux's first major solo show sets three works among ethnographic objects; in the new Relics of Abundance, descendants revere our sneakers and smartphones as relics.",
   "Superflux 的首个大型个展，把三件作品置于民族志藏品之间；新作 Relics of Abundance 设想后人把球鞋与智能手机奉为圣物。",
   field="experiential", also=["speculative"], lenses=["ecology"], date="2026-03", expect="Craftocene"),
 W("exhibitions", "paper", 2026, "Curating Public Futures: Local Knowledge, Cultural Sustainability, and Anticipatory Governance—A Case of the “Futures City Museum Project”", "Chunta Chiu",
   "Journal of Futures Studies 31(2)",
   JFS2 + "curating-public-futures-local-knowledge-cultural-sustainability-and-anticipatory-governance-a-case-of-the-futures-city-museum-project/",
   "Action research with two community universities in Taiwan argues that curating, more than one-off workshops, lets futures thinking reach the public and last.",
   "与台湾淡水、凤山两所社区大学合作的行动研究，主张以策展而非一次性工作坊，让未来思考进入公众并持续下去。",
   field="experiential", also=["futures"], lenses=["policy", "city"], cr=False, og=False, trusted=True, date="2026-12"),

 # ───── SF and contemporary art: Extrapolation 67 (special issue on SF and ecology in contemporary art, online December 2026)
 W("critical", "paper", 2026, "On the Uses of Science Fiction in Contemporary Art as the Planet Burns Down", "Roger Luckhurst", "Extrapolation 67", "",
   "Explains why contemporary art has turned to science fiction to frame the climate crisis, from Afrofuturism and Gulf futurism to the 2024 Paris exhibition Arabofuture.",
   "解释当代艺术为何转向科幻来把握气候危机，从非洲未来主义、海湾未来主义一直谈到 2024 年巴黎的 Arabofuture 展。",
   field="sfstudies", also=["futurisms"], doi="10.3828/extr.2026.10", lenses=["ecology"], date="2026-12"),
 W("critical", "paper", 2026, "Growing Up with Magnetrine Ships and Cooling Towers: Visualizing the Capitalocene in Simon Stålenhag's Tales from the Loop and Things from the Flood",
   "Tom Lubek", "Extrapolation 67", "",
   "Reads Simon Stålenhag's painted alternative Sweden as a picture of capitalism remaking nature, and doubts that techno-utopian nostalgia can lead to fairer futures.",
   "把西蒙·斯塔伦哈格笔下的另一个瑞典读作资本主义重塑自然的图景，并质疑技术乌托邦式的怀旧能否通向更公正的未来。",
   field="sfstudies", also=["screen"], doi="10.3828/extr.2026.14", lenses=["ecology"], date="2026-12"),
 W("global", "paper", 2026, "Countervisualizing Science Fiction and Dispossession in Contemporary Puerto Rican Art", "Joseph M. Sussi", "Extrapolation 67", "",
   "Shows Puerto Rican artists turning science fiction's own images against it, to expose how the islands were used as a site of colonial experiment.",
   "呈现波多黎各艺术家如何反用科幻影像，揭示这片群岛曾被当作殖民实验场的历史。",
   field="futurisms", also=["sfstudies"], doi="10.3828/extr.2026.12", lenses=["decolonial", "ecology"], date="2026-12"),
 W("deeptime", "paper", 2026, "“The Future Is Always Vulnerable and Unused”: Ecological and Social Futures in Agnes Denes's Pyramid Series and Large-Scale Environmental Works",
   "Aurea Klarskov", "Extrapolation 67", "",
   "Follows Agnes Denes from rigid pyramids to open systems, and reads forests planted to grow for centuries, such as Tree Mountain, as a feminist utopian strategy.",
   "梳理艾格尼丝·丹尼斯从僵硬金字塔走向开放系统的过程，把 Tree Mountain 等以数百年计的造林作品读作女性主义乌托邦策略。",
   field="planetary", also=["utopia"], doi="10.3828/extr.2026.11", lenses=["feminist", "ecology"], date="2026-12"),

 # ───── sflit
 W("contemporary", "fiction", 2026, "The End of Everything", "M. John Harrison", "Serpent's Tail", "",
   "In a near-future England disrupted by unexplained alien columns, a beachcomber sells the artefacts they shed; winner of the 2026 Booker Prize.",
   "近未来的英格兰被来历不明的外星巨柱扰乱，一名拾荒者靠贩卖它们留下的器物为生；获 2026 年布克奖。",
   field="sflit", also=["utopia"], date="2026", wiki="The End of Everything (Harrison novel)"),
 W("contemporary", "fiction", 2026, "Children of Strife", "Adrian Tchaikovsky", "Tor",
   "https://www.panmacmillan.com/authors/adrian-tchaikovsky/children-of-strife/9781035057801",
   "Fourth Children of Time novel: a human scientist, a mantis-shrimp captain and a ship's AI search a planet that a rogue terraforming team remade millennia ago.",
   "《时间之子》系列第四部：一位人类科学家、一位螳螂虾船长和飞船 AI，在数千年前被一支失控的地球化团队改造过的行星上搜寻同伴。",
   field="sflit", lenses=["space", "bio"], date="2026-03"),

 # ───── screen
 W("film-now", "film", 2026, "Ray Gunn", "Brad Bird", "Skydance Animation / Netflix", "",
   "Brad Bird's animated noir follows the last human private detective through Metropia, a future as the 1930s and 1940s imagined it, where aliens are second-class citizens.",
   "布拉德·伯德的动画黑色电影：最后一位人类私家侦探穿行于 1930—40 年代想象中的未来城市 Metropia，外星人在那里是二等公民。",
   field="screen", also=["futurisms"], lenses=["city"], date="2026-12", wiki="Ray Gunn", yt="Ray Gunn Official Trailer|Netflix", commons=False),
 W("film-now", "film", 2025, "Good Luck, Have Fun, Don't Die", "Gore Verbinski", "Briarcliff Entertainment", "",
   "On his 117th attempt, a man from a future destroyed by superintelligence recruits strangers in a Los Angeles diner to install safety protocols before the AI wakes.",
   "未来被超级智能摧毁，一名男子第 117 次穿越回来，在洛杉矶一家餐馆招募陌生人，要赶在 AI 觉醒前装上安全协议。",
   field="screen", also=["ai"], lenses=["ai"], date="2025-09", wiki="Good Luck, Have Fun, Don't Die", yt="Good Luck, Have Fun, Don't Die Official Trailer|Briarcliff", commons=False),
]

LEADS = [
 {"title": "Vishalkumar Jani, 'After work, after knowledge: Four scenarios for low- and middle-income countries when machines can think and make', Futures (doi 10.1016/j.futures.2026.103999)",
  "why": "DOI and title confirmed on Crossref, but no abstract could be read, so no one-line idea was written."},
 {"title": "Emiliano Guaraldo & Alison Sperling, 'Editorial Introduction: Science Fiction and Ecology in Contemporary Art', Extrapolation 67 (doi 10.3828/extr.2026.9)",
  "why": "Confirmed on Crossref; no abstract. Four articles of the special issue are entered."},
 {"title": "陈楸帆《刹海》; 王诺诺《脑洞问答机：关于人类未来的20种想象》 (Galaxy Award, best original book, 2026)",
  "why": "Seen only in news reports of the 37th Galaxy Awards; publisher, year and premise not yet checked."},
 {"title": "arXiv, 12-26 December 2026: speculative design, design fiction, science fiction",
  "why": "The arXiv API refused requests (HTTP 429) during the refresh of 26 Dec 2026 and only a web search was possible; search this window next time."},
]
