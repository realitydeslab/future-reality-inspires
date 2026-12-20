"""Latest works, batch of December 2026 (refresh of 20 Dec 2026). Works that appeared or became known since the
rebuild lists were written; each W() names its own field. See plan/worker-spec-2026-12-18.md and data/src/_w.py.

Sources checked by hand on 20 Dec 2026 (besides the pipeline's own checks):
- the four pacing essays: each author's own page, read in full or in the passages that state the proposal;
- films and series: the English Wikipedia article (release dates, premise);
- When There Are Wolves Again: clarkeaward.com (2026 winner), Open Library (2025), Five Books interview with the chair of judges (premise);
- Global Tipping Points Report 2025: global-tipping-points.org (authors, host institute, coral-reef finding);
- the three Futures papers: Crossref (title, authors, volume 185) and OpenAlex (first online in Oct-Nov 2026; abstracts of two);
- New Humans: the New Museum's exhibition page (dates 21 Mar - 30 Aug 2026, description)."""
import _w
from _w import W

_w.FIELD = ""

WORKS = [
 # ───── ai / scenarios: the "pace the frontier" debate, November–December 2026
 W("scenarios", "essay", 2026, "We Must Pace the Frontier, Part 2", "Dario Amodei", "darioamodei.com",
   "https://darioamodei.com/post/we-must-pace-the-frontier-part-2",
   "Turns the call to pace frontier AI into principles for law: risk assessments, audits, embedded evaluators, and a waiting period before a model may help build its successor.",
   "把“为前沿 AI 定步调”写成立法原则：风险评估、测试与审计、嵌入式评估员，以及新模型参与研发下一代之前的等待期。",
   field="ai", id="amodei-2026-we-must-pace-frontier-part-2", lenses=["ai", "policy"], date="2026-11", expect="Pace the Frontier"),
 W("scenarios", "essay", 2026, "Pacing AI via Compute Reallocation", "Thomas Larsen, Romeo Dean", "AI Futures Project",
   "https://pacing-ai.com/",
   "Proposes audited disclosure of how AI companies use compute and a cap on the share spent on capabilities research, estimated to delay the intelligence explosion a year.",
   "提议 AI 公司披露算力用途并接受审计，同时限制用于能力研发的份额；作者估计这能把智能爆炸推迟一年。",
   field="ai", lenses=["ai", "policy"], date="2026-11", expect="Pacing AI"),
 W("scenarios", "essay", 2026, "Perplexity and Intelligence", "Jakub Pachocki", "OpenAI",
   "https://openai.com/index/perplexity-and-intelligence/",
   "OpenAI's chief scientist proposes pretraining perplexity as a metric labs could share, and common limits on it that developers would not cross until monitoring of AI behaviour improves.",
   "OpenAI 首席科学家提议以预训练困惑度作为各实验室共用的指标，并设共同上限：监测 AI 行为的能力达标之前不得越过。",
   field="ai", lenses=["ai", "policy"], date="2026-11", expect="Perplexity and Intelligence"),
 W("scenarios", "essay", 2026, "Anthropic & OpenAI should release their secret internal models", "Dwarkesh Patel", "dwarkesh.com",
   "https://www.dwarkesh.com/p/no-internal-external-gap",
   "Amends Amodei's waiting period: no model may help build its successor until it has been publicly deployed for ninety days, closing the gap between internal and released AI.",
   "给 Amodei 的等待期加一条修正：模型须先向公众开放至少九十天，才可用于研发下一代，以消除内部与公开模型的差距。",
   field="ai", lenses=["ai", "policy"], date="2026-12", expect="secret internal models",
   og=False),  # the post's lead image is a historical press photograph, not the author's own: typographic card instead

 # ───── ai / forecasting
 W("forecasting", "paper", 2026, "Diversity is the Strength of the AI Crowd", "Matthew Aitchison, Scott Jeen, Toby Shevlane, Ben Day",
   "arXiv (ICML 2026 Workshop on Forecasting as a New Frontier of Intelligence)", "",
   "With AI forecasters nearing superforecaster accuracy, shows that ensembles improve most by combining accurate models that err differently, since frontier models' forecasts are highly correlated.",
   "AI 预测系统已接近超级预测者水平；研究表明，集成的收益主要来自组合准确而彼此不同的模型，因为前沿模型的预测高度相关。",
   field="ai", arxiv="2606.29661", lenses=["ai"], date="2026-06"),

 # ───── screen
 W("film-now", "film", 2026, "Dune: Part Three", "Denis Villeneuve", "Warner Bros. / Legendary", "",
   "The trilogy's last film: nineteen years on, Emperor Paul Atreides has conquered the known universe and is haunted by the sixty-one billion lives it cost.",
   "三部曲终章：十九年后，皇帝保罗·厄崔迪已征服已知宇宙，却被这场征服夺去的六百一十亿条生命所困扰。",
   field="screen", lenses=["space"], date="2026-12", wiki="Dune: Part Three", yt="Dune Part Three Official Trailer|Warner Bros", commons=False),
 W("film-now", "film", 2026, "Project Hail Mary", "Phil Lord, Christopher Miller (from Andy Weir)", "Amazon MGM Studios", "",
   "A schoolteacher wakes alone on a starship with no memory of his mission; Andy Weir's novel of science as problem-solving, filmed largely on practical sets.",
   "一位中学教师在星际飞船上独自醒来，不记得自己的任务；改编自 Andy Weir 以科学解题推进的小说，飞船场景以实景搭建拍摄。",
   field="screen", lenses=["space"], date="2026-03", wiki="Project Hail Mary (film)", yt="Project Hail Mary Official Trailer|Amazon MGM Studios"),
 W("tv", "film", 2026, "Blade Runner 2099", "Silka Luisa (creator)", "Amazon Prime Video", "",
   "An eight-part sequel set in the Los Angeles of 2099, where replicants, once exploited, have become the ruling class of Earth and the off-world colonies.",
   "八集续作，设定在 2099 年的洛杉矶：曾受人类奴役的复制人已成为地球与外星殖民地的统治阶层。",
   field="screen", lenses=["ai", "city"], date="2026-11", wiki="Blade Runner 2099", yt="Blade Runner 2099 Official Trailer|Prime Video", commons=False),
 W("tv", "film", 2025, "Pluribus", "Vince Gilligan (creator)", "Apple TV", "",
   "An alien virus joins nearly all of humanity into one peaceful, contented hive mind; a novelist who is immune resists being absorbed.",
   "一种外星病毒把几乎全人类连成一个平和而满足的集体心智；一位免疫的小说家拒绝被同化。",
   field="screen", date="2025-11", wiki="Pluribus (TV series)", yt="Pluribus Official Trailer|Apple TV"),

 # ───── sflit
 W("climate", "fiction", 2025, "When There Are Wolves Again", "E. J. Swift", "Arcadia", "",
   "Two women's lives across fifty years of a warming Britain in which the royal estates are handed over for rewilding; winner of the 2026 Arthur C. Clarke Award.",
   "两位女性在气候恶化的英国度过五十年，王室地产被交给国家用于再野化；获 2026 年阿瑟·克拉克奖。",
   field="sflit", lenses=["ecology"], also=["planetary"]),
 W("contemporary", "fiction", 2025, "The Dream Hotel", "Laila Lalami", "Pantheon", "",
   "A woman returning home is detained by an agency that scores citizens' likelihood of committing crimes, drawing on data from their dreams.",
   "一名女子回国入境时被拘留：一个政府机构依据包括梦境在内的数据，给公民的犯罪倾向打分。",
   field="sflit", also=["theory"], wiki="The Dream Hotel"),
 W("contemporary", "fiction", 2025, "Luminous", "Silvia Park", "Simon & Schuster", "",
   "Three siblings, two human and one robotic, in a near-future reunified Korea where robots are common and legally property, yet treated by some as family.",
   "近未来统一后的朝鲜半岛，机器人随处可见，法律上是财产，却被一些人当作家人；故事围绕两人一机三位手足展开。",
   field="sflit", lenses=["ai"], wiki="Luminous (novel)"),

 # ───── planetary
 W("climate", "essay", 2025, "Global Tipping Points Report 2025", "Global Systems Institute, University of Exeter, with 160 authors", "University of Exeter",
   "https://global-tipping-points.org/",
   "160 authors assess Earth-system tipping points and how to govern them; finds warm-water coral reefs already crossing theirs at 1.4 °C, and maps positive tipping points.",
   "160 位作者评估地球系统的临界点及其治理；指出升温 1.4 °C 时暖水珊瑚礁已在越过临界点，并梳理了正向临界点。",
   field="planetary", id="gsi-2025-global-tipping-points-report", lenses=["ecology", "policy"], date="2025-10", expect="Global Tipping Points"),

 # ───── futures studies and theory: Futures vol. 185 (first online October–November 2026)
 W("schools", "paper", 2026, "On the intellectual unity of futures studies", "Veli Virmajoki", "Futures 185", "",
   "Asks what unifies futures studies: its plural methods are a rational response to its subject, held together by shared commitments such as the reality of future possibilities.",
   "追问未来研究凭什么成为一个整体：方法的多元是对研究对象的合理回应，而统一来自几项共同承诺，如未来可能性的真实性。",
   field="futures", doi="10.1016/j.futures.2026.103971", date="2026-11"),
 W("global", "paper", 2026, "Plural futures, binary sex system: Gender assumptions in core futures studies monographs", "Vangelis Liotzis", "Futures 185", "",
   "Examines the gender assumptions written into the core monographs of futures studies: futures in the plural, resting on a binary sex system.",
   "检视未来研究核心专著中的性别预设：未来是复数的，性别却仍是二元的。",
   field="futures", doi="10.1016/j.futures.2026.103949", lenses=["feminist"], date="2026-10"),
 W("imaginaries", "paper", 2026, "Socio-techno-ecological imaginaries: A framework for understanding future-making for and with ecology",
   "Lenn Gorissen, Kornelia Konrad, Esther Turnhout", "Futures 185", "",
   "Extends sociotechnical imaginaries to socio-techno-ecological ones, making explicit the visions of nature, its value and our relation to it that futures carry.",
   "把“社会技术想象”扩展为“社会—技术—生态想象”，让未来愿景中关于自然是什么、价值何在、人应如何相处的设定显现出来。",
   field="theory", doi="10.1016/j.futures.2026.103966", lenses=["ecology"], date="2026-10",
   concept=("socio-techno-ecological imaginaries", "社会—技术—生态想象")),

 # ───── experiential / exhibitions
 W("exhibitions", "exhibition", 2026, "New Humans: Memories of the Future", "New Museum", "New Museum, New York",
   "https://www.newmuseum.org/exhibition/new-humans-memories-of-the-future/",
   "The first exhibition to fill the New Museum's expanded building: how technological developments have kept changing definitions of the human.",
   "新美术馆扩建后首个贯通全馆的展览：技术的发展如何不断改写“人”的定义。",
   field="experiential", id="newmuseum-2026-new-humans-memories-future", date="2026-03", trusted=True,
   # the page is rendered by JavaScript (opened and read by hand, 20 Dec 2026); the image is the page's own primary image, an installation view
   img=[{"url": "https://admin.newmuseum.org/wp-content/uploads/2025/02/RESIZED-BFA_53717_7801545.jpg", "kind": "photo", "credit": "© New Museum",
         "licence": "© New Museum, from the exhibition page", "source": "https://www.newmuseum.org/exhibition/new-humans-memories-of-the-future/"}]),
]

LEADS = [
 {"title": "Taejun (David) Lee, 'Rethinking anticipation in the age of generative AI: Toward a theory of hybrid anticipation', Futures 185 (doi 10.1016/j.futures.2026.103958)",
  "why": "DOI and title confirmed on Crossref, but no abstract could be read (publisher page refuses automated requests), so no one-line idea was written."},
 {"title": "Atlantic Council, Global Foresight 2036 (April 2026)",
  "why": "The report page did not load for an automated request; add to institutions/security once the page is checked by hand."},
 {"title": "Disclosure Day (Steven Spielberg, 2026) and Good Luck, Have Fun, Don't Die (Gore Verbinski, 2025)",
  "why": "Both confirmed on Wikipedia; left out of this batch as less central to futures than the four screen works entered."},
 {"title": "UNEP, Emissions Gap Report 2026: The Point of Return (21 Oct 2026); EU Strategic Foresight Report 2026; International AI Safety Report 2026",
  "why": "Yearly editions of series that already have one entry each (planetary/climate, institutions/international, ai/singularity); not entered again."},
 {"title": "Neuromancer (Apple TV series)",
  "why": "Wikipedia gives the premiere as 22 January 2027; add after release."},
]
