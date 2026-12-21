"""Works needed by the 'practice' nodes of the method tree (data/src/methodtree_practice.py): HCI, participatory and
critical-design methods whose founding papers the site lacked. Written by the method-tree worker for topic 'practice',
21 Dec 2026. Each W() names its own field.

Named practice2.py, not practice.py: data/raw/practice.json is an older committed batch ("practice", 25 works) with no
source file, and running tools/enrich.py on a new practice.py would overwrite it.

Sources checked by hand on 21 Dec 2026: every DOI below resolved on Crossref (title, authors, venue, year);
Mogensen (1992) on the AIS eLibrary page of the Scandinavian Journal of Information Systems."""
import _w
from _w import W

_w.FIELD = ""

WORKS = [
 # ───── HCI ways of envisioning use
 W("hci", "paper", 2000, "Five reasons for scenario-based design", "John M. Carroll", "Interacting with Computers 13(1)", "",
   "Carroll's case for writing concrete stories of future use as the working material of system design: they make goals concrete, stay open to revision and can be shared by everyone involved.",
   "Carroll 主张把关于未来使用的具体故事当作系统设计的工作材料：它们让目标变得具体、便于修改、能被所有参与者共享。",
   field="designfiction", doi="10.1016/S0953-5438(00)00023-0", lenses=["hci"], concept=("scenario-based design", "基于场景的设计")),
 W("hci", "paper", 1992, "Towards a Provotyping Approach in Systems Development", "Preben Mogensen", "Scandinavian Journal of Information Systems 4(1)",
   "https://aisel.aisnet.org/sjis/vol4/iss1/5/",
   "Proposes 'provotypes': prototypes that provoke everyday work practice, exposing its problems and hidden assumptions so that users and developers can discuss what should change.",
   "提出“挑衅原型”：用原型去挑动日常工作实践，暴露其中的问题与未经审视的假设，让用户和开发者讨论应当改变什么。",
   field="designfiction", lenses=["hci"], concept=("provotype", "挑衅原型")),
 W("hci", "paper", 1996, "Value-sensitive design", "Batya Friedman", "interactions 3(6)", "",
   "Friedman's short statement of value sensitive design: human values such as privacy, autonomy and fairness should be designed for from the start, not added later.",
   "Friedman 对价值敏感设计的简短阐述：隐私、自主、公平等人类价值应从一开始就被设计进去，而不是事后补上。",
   field="designfiction", doi="10.1145/242485.242493", lenses=["hci"], concept=("value sensitive design", "价值敏感设计")),
 W("vision", "paper", 2010, "Contravision: exploring users' reactions to futuristic technology", "Clara Mancini, Yvonne Rogers, Arosha K. Bandara, Tony Coe et al.", "CHI 2010", "",
   "Shows people two matched films of the same future technology, one utopian and one dystopian, and finds that the pair draws out a wider range of reactions than one vision would.",
   "给人们看同一项未来技术的两部配对短片，一部乌托邦、一部恶托邦，发现成对呈现比单一愿景引出更广的反应。",
   field="designfiction", doi="10.1145/1753326.1753350", lenses=["hci"], concept=("ContraVision", "对立愿景")),
 W("hci", "paper", 2011, "Making spaces: how design workbooks work", "William Gaver", "CHI 2011", "",
   "Gaver describes design workbooks: collections of sketches, fictional proposals and found images with which a studio opens up a design space and looks around it before choosing what to build.",
   "Gaver 介绍设计工作簿：草图、虚构提案与拾得图像的合集，设计工作室借此在决定做什么之前打开并探索设计空间。",
   field="designfiction", doi="10.1145/1978942.1979169", lenses=["hci"], concept=("design workbook", "设计工作簿")),
 W("hci", "paper", 2021, "Using Design Fiction Memos to Analyze UX Professionals' Values Work Practices: A Case Study Bridging Ethnographic and Design Futuring Methods", "Richmond Y. Wong", "CHI 2021", "",
   "Wong writes short design fictions as analytic memos while analysing interview data, so that ethnographic analysis and speculation about the future feed each other.",
   "Wong 在分析访谈资料时把简短的设计虚构当作分析备忘录来写，让民族志分析与对未来的思辨相互促进。",
   field="designfiction", doi="10.1145/3411764.3445709", lenses=["hci"]),
 W("hci", "paper", 2016, "Thing Ethnography: Doing Design Research with Non-Humans", "Elisa Giaccardi, Nazli Cila, Chris Speed, Melissa Caldwell", "DIS 2016", "",
   "Fits everyday objects with cameras and sensors so that they act as co-ethnographers, showing patterns of use that human informants do not report.",
   "给日常物件装上相机与传感器，让它们充当“共同民族志者”，呈现人类受访者不会说出的使用模式。",
   field="designfiction", doi="10.1145/2901790.2901905", lenses=["hci"]),
 # ───── research through design and its genres
 W("theory", "paper", 2007, "Research through design as a method for interaction design research in HCI", "John Zimmerman, Jodi Forlizzi, Shelley Evenson", "CHI 2007", "",
   "Brings Frayling's 'research through design' into HCI: designers make artefacts that propose a preferred state, and the artefacts and their making are a form of knowledge, judged by four criteria.",
   "把 Frayling 的“通过设计做研究”引入人机交互：设计者制作提出理想状态的物件，物件及其制作本身就是知识，并以四条标准评判。",
   field="speculative", doi="10.1145/1240624.1240704", lenses=["hci"], concept=("research through design", "通过设计做研究")),
 W("theory", "paper", 2012, "Annotated portfolios", "Bill Gaver, John Bowers", "interactions 19(4)", "",
   "Proposes that research through design report its knowledge as a portfolio of designed artefacts with short annotations that say what they have in common and how they differ.",
   "主张通过设计做研究以“注释作品集”来报告知识：一组设计物件，配上简短注释，说明它们的共同点与差异。",
   field="speculative", doi="10.1145/2212877.2212889", lenses=["hci"], concept=("annotated portfolio", "注释作品集")),
 W("theory", "paper", 2016, "From Research Prototype to Research Product", "William Odom, Ron Wakkary, Youn-kyung Lim, Audrey Desjardins, Bart Hengeveld, Richard Banks", "CHI 2016", "",
   "Defines 'research products': finished, robust artefacts that people live with for months, so that research can study a possible future technology in everyday life rather than in a short trial.",
   "定义“研究产品”：完成度高、足够耐用、能让人们共同生活数月的物件，从而在日常生活中而非短期试用中研究一种可能的未来技术。",
   field="speculative", doi="10.1145/2858036.2858447", lenses=["hci"], concept=("research product", "研究产品")),
 W("critical", "paper", 2011, "Critical Making: Conceptual and Material Studies in Technology and Social Life", "Matt Ratto", "The Information Society 27(4)", "",
   "Ratto names 'critical making': building things together, often with electronics, as a way of reflecting on technology and society, where the shared making is the inquiry.",
   "Ratto 提出“批判性制作”：一起动手做东西（常用电子元件），借此反思技术与社会，共同制作的过程本身就是探究。",
   field="speculative", doi="10.1080/01972243.2011.583819", concept=("critical making", "批判性制作")),
 W("after", "paper", 2019, "More-Than Human Centred Design: Considering Other Things", "Paul Coulton, Joseph Galen Lindley", "The Design Journal 22(4)", "",
   "Argues that design should account for non-human stakeholders, animals, ecosystems and machines, and offers speculative design as a way to do so.",
   "主张设计应顾及非人类的利益相关者：动物、生态系统与机器，并把思辨设计作为做到这一点的途径。",
   field="speculative", doi="10.1080/14606925.2019.1614320", lenses=["ecology"], concept=("more-than-human design", "超越人类的设计")),
 # ───── politics and participation
 W("critical", "paper", 2012, "Agonistic participatory design: working with marginalised social movements", "Erling Björgvinsson, Pelle Ehn, Per-Anders Hillgren", "CoDesign 8(2-3)", "",
   "From Malmö's living labs: participatory design that stages lasting disagreement among groups, instead of seeking consensus, so that marginalised movements can prototype their own futures.",
   "来自马尔默的生活实验室：参与式设计不求共识，而是让群体之间持续的分歧得以展开，使边缘化的社会运动能为自己的未来做原型。",
   field="speculative", doi="10.1080/15710882.2012.672577", concept=("agonistic participatory design", "对抗式参与设计")),
 W("critical", "paper", 2016, "Designing Speculative Civics", "Carl DiSalvo, Tom Jenkins, Thomas Lodato", "CHI 2016", "",
   "A series of research-through-design projects on possible future forms of civic life, which the authors sort into mediated, computed and proxied civics.",
   "一组关于未来公民生活可能形态的通过设计做研究项目，作者把它们归为中介的、计算的与代理的三种公民性。",
   field="speculative", doi="10.1145/2858036.2858505", lenses=["policy", "hci"], concept=("speculative civics", "思辨公民学")),
 W("theory", "book", 2016, "Design Anthropological Futures", "Rachel Charlotte Smith, Kasper Tang Vangkilde, Mette Gislev Kjærsgaard, Ton Otto, Joachim Halse, Thomas Binder (eds.)", "Bloomsbury (Routledge reissue 2020)", "",
   "Anthropologists and designers on making futures with communities: interventions and rehearsals in present practice, not predictions.",
   "人类学家与设计师谈如何与社群一起造未来：在当下实践中介入与预演，而不是预测。",
   field="speculative", doi="10.4324/9781003085188", year_ok=True),
 W("anticipation", "paper", 2012, "Anticipatory Ethics for Emerging Technologies", "Philip A. E. Brey", "NanoEthics 6(1)", "",
   "Brey proposes anticipatory technology ethics: ethical analysis of a technology while it is still emerging, at the levels of the technology, its artefacts and its applications, informed by foresight.",
   "Brey 提出预期性技术伦理：在技术仍在形成时，结合前瞻，从技术、器物与应用三个层面做伦理分析。",
   field="theory", doi="10.1007/s11569-012-0141-7", concept=("anticipatory technology ethics", "预期性技术伦理")),
 W("frameworks", "paper", 2015, "Living labs: concepts, tools and cases", "Pieter Ballon, Dimitri Schuurman", "info 17(4)", "",
   "Introduces a special issue on living labs: real-life settings where users, firms, researchers and public bodies co-create and test innovations.",
   "一期生活实验室专刊的导言：用户、企业、研究者与公共机构在真实生活场景中共同创造并测试创新。",
   field="methods", doi="10.1108/info-04-2015-0024", concept=("living lab", "生活实验室")),
 # ───── play
 W("games", "paper", 2016, "Games as Speculative Design: Allowing Players to Consider Alternate Presents and Plausible Futures", "Paul Coulton, Dan Burnett, Adrian Gradinar", "DRS 2016", "",
   "Argues that games can be speculative design: players act inside an alternate present or a plausible future and meet its consequences through play.",
   "主张游戏可以是思辨设计：玩家在另类当下或可信的未来中行动，通过游玩遭遇它的后果。",
   field="experiential", doi="10.21606/drs.2016.15", lenses=["play"], ptitle="Games as Speculative Design: Allowing Players to Consider Alternate Presents and Plausible Features"),
]
