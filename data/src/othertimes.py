"""Works for the "other times" lanes of the method tree (counterfactual, retro, archaeological, deep time).

Primary texts and key books that the nodes in data/src/methodtree_othertimes.py need and the site lacked. Written by the
method-tree worker for `othertimes`, 21 Dec 2026, from plan/reports/breadth-2026-12-21/3-counterfactual-archaeology.md.
Each record names its own field. Sources opened for each are listed in plan/reports/methodtree_othertimes.md."""
import _w
from _w import W

_w.FIELD = ""

WORKS = [
 # ───── counterfactual and alternate history
 W("proto", "fiction", 1836, "Napoléon et la conquête du monde, 1812–1832: histoire de la monarchie universelle", "Louis Geoffroy", "H.-L. Delloye, Paris", "https://fr.wikisource.org/wiki/Livre:Geoffroy_-_Napol%C3%A9on_et_la_conqu%C3%AAte_du_monde,_1836.djvu",
   "An early alternate-history novel: Napoleon wins in Russia in 1812, then conquers England and the world.",
   "早期的架空历史小说：拿破仑 1812 年在俄国获胜，随后征服英国乃至全世界。",
   field="sflit", id="geoffroy-1836-napoleon-conquete-du-monde", wiki="Louis Geoffroy", classic=True, year_ok=True),
 W("proto", "fiction", 1876, "Uchronie (l'utopie dans l'histoire)", "Charles Renouvier", "Bureau de la Critique philosophique, Paris", "",
   "A philosopher's history of Europe as it might have been; the title coins 'uchronia', a 'no-time' on the model of utopia's 'no-place'.",
   "一位哲学家写的“本可能如此”的欧洲史；书名造出“乌有时”（uchronie）一词，仿照乌托邦的“乌有之乡”。",
   field="sflit", id="renouvier-1876-uchronie", wiki="Uchronia", classic=True, year_ok=True),
 W("historiography", "book", 1931, "If It Had Happened Otherwise", "J. C. Squire (ed.)", "Longmans, Green & Co., London", "",
   "The first anthology of counterfactual essays: historians and writers, Churchill among them, each change one turning point.",
   "第一部反事实文集：历史学家与作家（包括丘吉尔）各自改动一个历史转折点。",
   field="history", id="squire-1931-if-it-had-happened-otherwise", wiki="If It Had Happened Otherwise", classic=True),
 W("historiography", "book", 1964, "Railroads and American Economic Growth: Essays in Econometric History", "Robert William Fogel", "Johns Hopkins Press", "",
   "Models the 1890 US economy without railroads and finds their 'social saving' small: a counterfactual put into numbers.",
   "为没有铁路的 1890 年美国经济建模，发现铁路的“社会节约”很小：把反事实算成数字。",
   field="history", id="fogel-1964-railroads-american-economic-growth", wiki="Robert Fogel"),
 W("historiography", "book", 1986, "Thinking in Time: The Uses of History for Decision Makers", "Richard E. Neustadt, Ernest R. May", "Free Press, New York", "",
   "Teaches officials to test the historical analogies they reach for and to see an issue as part of a stream of time before deciding.",
   "教官员检验自己随手搬来的历史类比，并在决策前把问题放进时间之流中看。",
   field="history", id="neustadt-1986-thinking-in-time", wiki="Richard Neustadt", lenses=["policy"]),
 W("historiography", "book", 1996, "Counterfactual Thought Experiments in World Politics: Logical, Methodological, and Psychological Perspectives", "Philip E. Tetlock, Aaron Belkin (eds.)", "Princeton University Press",
   "https://press.princeton.edu/books/paperback/9780691027913/counterfactual-thought-experiments-in-world-politics",
   "Argues that causal claims about history rest on counterfactuals and proposes criteria for telling plausible from implausible ones.",
   "指出关于历史的因果论断都依赖反事实，并提出区分可信与不可信反事实的标准。",
   field="history", id="tetlock-1996-counterfactual-thought-experiments-world", isbn="9780691027913", lenses=["policy"]),
 W("historiography", "book", 1997, "Virtual History: Alternatives and Counterfactuals", "Niall Ferguson (ed.)", "Picador, London", "",
   "Historians write chapter-length counterfactuals (no English Civil War, a German victory in 1940) to argue for contingency against determinism.",
   "历史学家各写一章反事实（没有英国内战、德国 1940 年获胜等），以偶然性反驳决定论。",
   field="history", id="ferguson-1997-virtual-history", wiki="Counterfactual history"),

 # ───── counterfactual thinking and hindsight
 W("anticipation", "paper", 1982, "The simulation heuristic", "Daniel Kahneman, Amos Tversky", "Judgment under Uncertainty: Heuristics and Biases (Cambridge University Press)", "",
   "People judge how likely or how upsetting an outcome is by how easily they can mentally run a scenario that leads to it, including 'if only' undoings of the past.",
   "人们以能否轻易在脑中推演出通往某结果的情景，来判断它有多可能、多令人懊恼，包括对过去的“要是当初”。",
   field="theory", id="kahneman-1982-simulation-heuristic", doi="10.1017/CBO9780511809477.015"),
 W("anticipation", "paper", 1997, "Counterfactual thinking", "Neal J. Roese", "Psychological Bulletin", "",
   "Reviews research on imagined alternatives to the past: upward counterfactuals ('it could have been better') feed plans for next time.",
   "综述对过去的想象性替代的研究：上行反事实（“本可以更好”）会转化为下一次的计划。",
   field="theory", id="roese-1997-counterfactual-thinking", doi="10.1037/0033-2909.121.1.133"),
 W("frameworks", "essay", 2007, "Performing a Project Premortem", "Gary Klein", "Harvard Business Review", "https://hbr.org/2007/09/performing-a-project-premortem",
   "Before a project starts, the team imagines it has failed and each member writes down why.",
   "项目开始前，团队设想它已经失败，每人写下失败的原因。",
   field="methods", id="klein-2007-performing-project-premortem", lenses=["business"], expect="Premortem"),

 # ───── forecasting with the past
 W("forecasting", "paper", 2008, "Nowcasting: The real-time informational content of macroeconomic data", "Domenico Giannone, Lucrezia Reichlin, David Small", "Journal of Monetary Economics", "",
   "A model that reads many monthly releases as they arrive to estimate current-quarter GDP before official figures exist.",
   "一个模型随各类月度数据陆续发布而读入，在官方数字出来之前估计本季度 GDP。",
   field="methods", id="giannone-2008-nowcasting-real-time-informational", doi="10.1016/j.jmoneco.2008.05.010", lenses=["policy"]),

 # ───── design and HCI
 W("critical", "paper", 2014, "Counterfunctional things: exploring possibilities in designing digital limitations", "James Pierce, Eric Paulos", "DIS 2014 (ACM)", "",
   "Design studies of digital cameras and displays that deliberately work against some of their own functions, offered as an approach to designing technology.",
   "一组设计研究：故意与自身部分功能作对的数码相机与显示器，作为设计技术的一种取径。",
   field="speculative", id="pierce-2014-counterfunctional-things", doi="10.1145/2598510.2598522", lenses=["hci"]),
 W("theory", "paper", 2019, "A 'speculative pasts' pedagogy: where speculative design meets historical thinking", "Laine Nooney, Tega Brain", "Digital Creativity", "",
   "Students research a moment in the history of technology and design an artefact from a past that could have happened.",
   "学生研究技术史上的一个时刻，为一段本可能发生的过去设计一件物品。",
   field="speculative", id="nooney-2019-speculative-pasts-pedagogy", doi="10.1080/14626268.2019.1683042"),
 W("hci", "paper", 2010, "Multi-lifespan information system design: a research initiative for the HCI community", "Batya Friedman, Lisa P. Nathan", "CHI 2010 (ACM)", "",
   "Proposes designing information systems for problems that outlast a human lifespan, such as justice after genocide, with ways to hand work across generations.",
   "主张为超出一代人寿命的问题（如种族灭绝之后的正义）设计信息系统，并设法把工作交接给后来者。",
   field="designfiction", id="friedman-2010-multi-lifespan-information-system", doi="10.1145/1753326.1753665", lenses=["hci"]),

 # ───── archaeology, ruins, heritage
 W("precursors", "artefact", 1796, "Imaginary View of the Grand Gallery of the Louvre in Ruins", "Hubert Robert", "Musée du Louvre, Paris", "",
   "The new public museum painted as a future ruin, with people sketching among broken vaults and statues.",
   "把新开放的公共博物馆画成未来的废墟：人们在坍塌的拱顶与雕像间写生。",
   field="speculative", id="robert-1796-grand-gallery-louvre-ruins", wiki="Hubert Robert"),
 W("precursors", "book", 1979, "Motel of the Mysteries", "David Macaulay", "Houghton Mifflin, Boston", "",
   "An illustrated satire in which archaeologists of the far future excavate a buried American motel and misread everything in it.",
   "一本图文讽刺书：遥远未来的考古学家发掘一座被掩埋的美国汽车旅馆，把里面的一切都读错了。",
   field="speculative", id="macaulay-1979-motel-mysteries", wiki="David Macaulay"),
 W("historiography", "book", 1992, "Rubbish! The Archaeology of Garbage", "William Rathje, Cullen Murphy", "HarperCollins, New York", "",
   "Twenty years of the Garbage Project: digging landfills shows what a society actually discards, against what its people say they consume.",
   "垃圾计划二十年：挖掘填埋场，看一个社会实际扔掉了什么，对照人们自称消费了什么。",
   field="history", id="rathje-1992-rubbish-archaeology-garbage", wiki="William Rathje", lenses=["ecology"]),
 W("deeptime", "book", 2020, "Heritage Futures: Comparative Approaches to Natural and Cultural Heritage Practices", "Rodney Harrison, Caitlin DeSilvey, Cornelius Holtorf, Sharon Macdonald et al.", "UCL Press", "",
   "Compares how museums, seed banks, nuclear-waste agencies and others decide what to carry into the future, and so which futures they make.",
   "比较博物馆、种子库、核废料机构等如何决定把什么带进未来，也就是它们在造哪些未来。",
   field="planetary", id="harrison-2020-heritage-futures-comparative-approaches", doi="10.14324/111.9781787356009", lenses=["ecology"]),
 W("deeptime", "book", 2020, "Cultural Heritage and the Future", "Cornelius Holtorf, Anders Högberg (eds.)", "Routledge", "",
   "Essays arguing that heritage work should be judged by what it does for future people, and asking how heritage experts can think about the future.",
   "文集主张以遗产工作对未来之人的作用来衡量它，并追问遗产专家应如何思考未来。",
   field="planetary", id="holtorf-2020-cultural-heritage-future", doi="10.4324/9781315644615"),
 W("deeptime", "artefact", 2019, "A Letter to the Future (Okjökull memorial plaque)", "Andri Snær Magnason; Cymene Howe, Dominic Boyer", "Okjökull, Iceland", "",
   "A plaque for the first Icelandic glacier to lose glacier status, addressed to readers two hundred years on: 'Only you know if we did it.'",
   "为冰岛第一座失去冰川地位的冰川立的纪念牌，写给两百年后的读者：“只有你们知道我们是否做到了。”",
   field="planetary", id="magnason-2019-letter-to-the-future-okjokull", wiki="Okjökull", lenses=["ecology"]),
]
