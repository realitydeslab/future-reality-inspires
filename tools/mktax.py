#!/usr/bin/env python3
"""Writes data/taxonomy.json: parts, fields, sub-fields, eras, concept families and facet vocabularies. Edit here, run, commit both.

Version 2 (2026-12-18). One rule per level:
- a PART is a way of relating to the future (thinking it, studying it, designing it, narrating it, claiming it);
- a FIELD is a community with its own canon, venues and people;
- a SUB-FIELD is cut along one axis per field (period, or school, or medium), named in the field's `axis`.
What a record IS (work, person, group, concept, model, method, milestone) is kept apart from where it belongs.
Field histories are written in data/meta/<field>.json ({"history_en", "history_zh"}) and merged in here.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def S(i, en, zh, de, dz):
    return {"id": i, "en": en, "zh": zh, "desc_en": de, "desc_zh": dz}


def F(i, en, zh, axis, de, dz, subs):
    return {"id": i, "en": en, "zh": zh, "axis": axis, "desc_en": de, "desc_zh": dz, "subs": subs}


FIELDS = [
 # ───────────── Part 1 · Ideas of the future ─────────────
 F("history", "History of the Future", "未来的历史", "period",
   "How the future became something people study and design: from prophecy and divination, through the idea of progress, to the first futurologists, and the historians who have told this story.",
   "未来如何变成可以研究、可以设计的对象：从预言与占卜，经由“进步”的观念，到最早的未来学者，以及讲述这段历史的史学家。", [
   S("premodern", "Prophecy, divination & eschatology (before 1750)", "预言、占卜与末世论（1750 年以前）",
     "Oracles, almanacs, apocalypses and cyclical histories: futures that were fated, revealed or repeated.", "神谕、历书、启示录与循环史观：被注定、被启示或周而复始的未来。"),
   S("progress", "Progress & the open future (1750–1900)", "进步与开放的未来（1750–1900）",
     "The Enlightenment turns the future into open time: progress, the first novels set in the future, statistics, Malthus, Marx and the scientific romance.", "启蒙运动把未来变成开放的时间：进步观、最早以未来为背景的小说、统计学、马尔萨斯、马克思与科学传奇。"),
   S("early", "Early futurology & planning (1900–1945)", "早期未来学与规划（1900–1945）",
     "Wells calls for a science of the future; five-year plans, technocracy, the To-day and To-morrow books, social trend reports and the word 'futurology'.", "Wells 呼吁建立关于未来的科学；五年计划、技术统治论、“今日与明日”丛书、社会趋势报告，以及 futurology 一词的诞生。"),
   S("historiography", "Histories of the future", "关于未来的历史研究",
     "Scholarship on how past societies imagined, predicted and governed the future, and histories of futures studies itself.", "研究过去的社会如何想象、预测与治理未来的学术著作，以及未来学自身的历史。"),
 ]),
 F("theory", "Theory of the Future", "未来的理论", "concept",
   "How philosophy and the social sciences think about the future: time and modernity, anticipation, expectations and imaginaries, risk and pre-emption, and the sense that the future has been lost.",
   "哲学与社会科学如何思考未来：时间与现代性、预期、期望与想象、风险与先发制人，以及“未来已经失落”的感受。", [
   S("time", "Time, history & modernity", "时间、历史与现代性",
     "Koselleck's horizon of expectation, Bloch's not-yet, present futures and future presents, regimes of historicity and social acceleration.", "Koselleck 的期待视域、Bloch 的“尚未”、当下的未来与未来的当下、历史性的体制与社会加速。"),
   S("anticipation", "Anticipation & prospection", "预期与前瞻心理",
     "Anticipatory systems, anticipation studies and futures literacy, and the psychology of how minds simulate the future.", "预期系统、预期研究与未来素养，以及心智如何模拟未来的心理学。"),
   S("expectations", "Expectations, promises & hype", "期望、承诺与炒作",
     "The sociology of expectations, fictional expectations in the economy, promissory science and the hype cycle.", "期望社会学、经济中的虚构预期、承诺式科学与炒作周期。"),
   S("imaginaries", "Social & sociotechnical imaginaries", "社会想象与社会技术想象",
     "Collectively held visions of desirable futures, from Castoriadis and Taylor to Jasanoff and Kim, and the imaginaries of Silicon Valley.", "集体持有的可欲未来图景：从 Castoriadis、Taylor 到 Jasanoff 与 Kim，以及硅谷的想象。"),
   S("risk", "Risk, precaution & pre-emption", "风险、预防与先发制人",
     "Acting on futures before they arrive: risk society, the precautionary principle, preparedness, pre-emption, premediation and predictive governance.", "在未来到来之前对它采取行动：风险社会、预防原则、应急准备、先发制人、预媒介化与预测式治理。"),
   S("lost", "Lost futures & the end of the future", "失落的未来与未来的终结",
     "The end of history, the slow cancellation of the future, hauntology, presentism, apocalypse and 'no future'.", "历史的终结、未来的缓慢取消、幽灵学、当下主义、末日与“没有未来”。"),
 ]),
 F("hyperstition", "Self-fulfilling Futures & Hyperstition", "自我实现的未来与超信", "mechanism",
   "Futures that help bring themselves about: self-fulfilling prophecies, performative models, hyperstition and accelerationism, fictions that became products, and stories about AI that end up inside AI.",
   "促成自身实现的未来：自我实现的预言、述行的模型、超信（hyperstition）与加速主义、变成产品的虚构，以及最终进入 AI 内部的关于 AI 的故事。", [
   S("prophecy", "Self-fulfilling & self-defeating prophecy", "自我实现与自我否定的预言",
     "The Thomas theorem, Merton, Popper's Oedipus effect, Pygmalion, bank runs and reflexivity: predictions that change what they predict.", "托马斯定理、Merton、Popper 的俄狄浦斯效应、皮格马利翁效应、挤兑与反身性：会改变预测对象的预测。"),
   S("performativity", "Performativity & techniques of futuring", "述行性与造未来的技术",
     "Models, roadmaps and expectations as engines rather than cameras: Austin, Callon, MacKenzie, Moore's law and the practices that make a future authoritative.", "模型、路线图与预期是引擎而非照相机：Austin、Callon、MacKenzie、摩尔定律，以及让某个未来变得权威的实践。"),
   S("ccru", "Hyperstition, accelerationism & theory-fiction", "超信、加速主义与理论虚构",
     "The CCRU's word for fictions that make themselves real, its sources and afterlives, and the accelerationisms. Described, not endorsed.", "CCRU 用来指“使自身成真的虚构”的词，它的来源与余波，以及各种加速主义。本站只作描述，不表认同。"),
   S("sfreal", "Fictions that became real", "成真的虚构",
     "Cyberspace, the metaverse, the communicator and the Torment Nexus: stories and films that became product roadmaps, policies or warnings ignored.", "赛博空间、元宇宙、通讯器与“折磨枢纽”：变成产品路线图、政策或被无视的警告的小说与电影。"),
   S("loop", "Hyperstition in the AI training loop", "AI 训练回路中的超信",
     "What is written about AI becomes training data for AI: simulators and personas, self-fulfilling misalignment, alignment pretraining and model collapse.", "关于 AI 的书写会成为 AI 的训练数据：模拟器与人格、自我实现的失准、对齐预训练与模型崩溃。"),
 ]),
 # ───────────── Part 2 · Futures studies & foresight ─────────────
 F("futures", "Futures Studies", "未来学", "school",
   "The discipline itself: the founding books of 1945–1980, the schools and theories that followed, its decolonial and feminist critics, its handbooks and journals, and the best-selling futurists.",
   "学科本身：1945–1980 年的奠基著作、其后的学派与理论、去殖民与女性主义的批评者、手册与期刊，以及畅销的未来学家。", [
   S("founders", "The founding canon (1945–1980)", "奠基经典（1945–1980）",
     "Polak, de Jouvenel, Berger, Jungk, Kahn, Bell, Gabor, McHale, Toffler, Masini, Galtung and the first futures institutions.", "Polak、de Jouvenel、Berger、Jungk、Kahn、Bell、Gabor、McHale、Toffler、Masini、Galtung 与最早的未来研究机构。"),
   S("schools", "Schools & theories", "学派与理论",
     "Alternative futures and the Manoa school, critical and integral futures, causal layered analysis, la prospective, the Finnish school and postnormal times.", "替代未来与 Manoa 学派、批判与整合未来学、因果层次分析、法国 la prospective、芬兰学派与后常态时代。"),
   S("global", "Decolonial, feminist & non-Western futures studies", "去殖民、女性主义与非西方的未来学",
     "Who gets to define the future: Sardar, Nandy, Inayatullah, Masini, Boulding, Milojević, the Bariloche model, and futures work in Asia, Africa, Latin America and the Islamic world.", "谁有权定义未来：Sardar、Nandy、Inayatullah、Masini、Boulding、Milojević、巴里洛切模型，以及亚洲、非洲、拉丁美洲与伊斯兰世界的未来研究。"),
   S("handbooks", "Handbooks, journals & the knowledge base", "手册、期刊与知识库",
     "Where the field is collected and taught: the knowledge base, method handbooks, textbooks, journals and reviews of the field.", "这个领域被汇编与讲授的地方：知识库、方法手册、教科书、期刊与学科综述。"),
   S("popular", "Popular futurism", "大众未来学",
     "The books that told the public what was coming, from Future Shock and Megatrends to The Singularity Is Near and Homo Deus.", "告诉公众“将要发生什么”的书：从《未来的冲击》《大趋势》到《奇点临近》《未来简史》。"),
 ]),
 F("methods", "Foresight Methods", "前瞻方法", "method family",
   "The working tools: scenarios, forecasting and Delphi, scanning for signals, the cones, horizons and layers used to map futures, and ways of envisioning futures together.",
   "工具箱：情景、预测与德尔菲、信号扫描、用来绘制未来的锥、地平线与层次，以及一起构想未来的方法。", [
   S("scenarios", "Scenarios", "情景",
     "From Kahn's scenarios and Shell's intuitive logics to la prospective, transformative scenario planning and scenario typologies.", "从 Kahn 的情景与壳牌的直觉逻辑法，到法国 la prospective、变革性情景规划与情景类型学。"),
   S("forecasting", "Forecasting, Delphi & prediction markets", "预测、德尔菲与预测市场",
     "Delphi and cross-impact, technology forecasting, the psychology of prediction, forecasting tournaments and prediction markets.", "德尔菲与交叉影响分析、技术预测、预测的心理学、预测锦标赛与预测市场。"),
   S("scanning", "Scanning, trends & weak signals", "扫描、趋势与弱信号",
     "Environmental and horizon scanning, weak signals, emerging issues, megatrends, wild cards and trend forecasting.", "环境扫描与地平线扫描、弱信号、新兴议题、大趋势、黑天鹅式的意外与趋势预测。"),
   S("frameworks", "Cones, horizons, layers & backcasting", "未来锥、地平线、层次与回溯",
     "The source texts of the best-known frameworks: the futures cone, Three Horizons, causal layered analysis, the futures triangle, the futures wheel and backcasting.", "最著名框架的原始文献：未来锥、三地平线、因果层次分析、未来三角、未来轮与回溯法。"),
   S("visioning", "Visioning & participatory foresight", "愿景与参与式前瞻",
     "Future workshops, future search, imaging workshops, anticipatory democracy, Futures Literacy Labs and Future Design.", "未来工作坊、未来探索会议、意象工作坊、预期民主、未来素养实验室与“未来设计”。"),
 ]),
 F("institutions", "Foresight in Institutions", "机构中的前瞻", "kind of institution",
   "Where foresight is done for a living: governments and parliaments, international organisations, companies and consultancies, the military and intelligence services, and the long-range visions of states.",
   "以前瞻为职业的地方：政府与议会、国际组织、企业与咨询公司、军队与情报机构，以及国家的长期愿景。", [
   S("government", "Governments & parliaments", "政府与议会",
     "Foresight units, technology assessment offices, parliamentary committees for the future and anticipatory governance.", "前瞻机构、技术评估办公室、议会的未来委员会与预期治理。"),
   S("international", "International organisations", "国际组织",
     "The UN, UNESCO, the OECD and the EU: futures literacy, strategic foresight reports and the Summit of the Future.", "联合国、联合国教科文组织、经合组织与欧盟：未来素养、战略前瞻报告与未来峰会。"),
   S("corporate", "Corporate & consulting foresight", "企业与咨询业的前瞻",
     "Shell, the Global Business Network, the Institute for the Future, trend agencies and the research on corporate foresight.", "壳牌、Global Business Network、未来研究所（IFTF）、趋势机构，以及关于企业前瞻的研究。"),
   S("security", "Security, military & intelligence foresight", "安全、军事与情报前瞻",
     "RAND and nuclear strategy, wargames, Global Trends, NATO and defence futures: the oldest client of the scenario.", "RAND 与核战略、兵棋推演、《全球趋势》、北约与国防未来：情景方法最老的客户。"),
   S("national", "National visions & long-range plans", "国家愿景与长期规划",
     "Five-year plans, Vision 2030s, Society 5.0, Agenda 2063 and new cities announced as futures.", "五年计划、各种“2030 愿景”、Society 5.0、《2063 年议程》，以及被当作未来来宣布的新城。"),
 ]),
 F("planetary", "Planetary & Long-term Futures", "行星与长期未来", "scale",
   "Futures at the scale of the planet and of centuries: world models and limits, climate scenarios, sustainability transitions, collapse and existential risk, obligations to future generations, and objects built for deep time.",
   "行星尺度与世纪尺度的未来：世界模型与增长的极限、气候情景、可持续转型、崩溃与生存风险、对子孙后代的义务，以及为深时而造的物件。", [
   S("worldmodels", "World models & limits", "世界模型与极限",
     "World Dynamics, The Limits to Growth and their rivals and critics: the first computer models of the whole world's future.", "《世界动力学》《增长的极限》及其对手与批评者：最早为整个世界的未来建立的计算机模型。"),
   S("climate", "Climate & Earth-system scenarios", "气候与地球系统情景",
     "IPCC emissions scenarios, shared socioeconomic pathways, planetary boundaries and tipping points.", "IPCC 排放情景、共享社会经济路径、行星边界与临界点。"),
   S("transitions", "Sustainability transitions & good Anthropocenes", "可持续转型与“好的人类世”",
     "Our Common Future, doughnut economics, transition movements, degrowth and efforts to imagine futures worth wanting on a hot planet.", "《我们共同的未来》、甜甜圈经济学、转型运动、去增长，以及在变热的星球上想象值得向往的未来的努力。"),
   S("xrisk", "Collapse & existential risk", "崩溃与生存风险",
     "Nuclear winter and the Doomsday Clock, the collapse of complex societies, global catastrophic risk and existential risk studies.", "核冬天与末日时钟、复杂社会的崩溃、全球灾难性风险与生存风险研究。"),
   S("ethics", "Long-termism & future generations", "长期主义与子孙后代",
     "What the present owes the future: Jonas, Parfit, discounting, longtermism and its critics, and laws and commissioners for future generations.", "当下对未来负有什么义务：Jonas、Parfit、贴现、长期主义及其批评者，以及为子孙后代设立的法律与专员。"),
   S("deeptime", "Deep-time artefacts & messages", "深时物件与讯息",
     "Clocks, libraries, records, seed vaults and warning markers designed to last thousands of years.", "为延续数千年而设计的时钟、图书馆、唱片、种子库与警示标记。"),
 ]),
 # ───────────── Part 3 · Designing futures ─────────────
 F("speculative", "Speculative & Critical Design", "思辨与批判设计", "period",
   "Design that asks questions instead of solving problems: its precursors in visionary architecture and radical design, critical design at the Royal College of Art, the Design Interactions generation, practice since 2015, and the theory and critique around it.",
   "提出问题而非解决问题的设计：愿景建筑与激进设计中的先声、皇家艺术学院的批判设计、Design Interactions 一代、2015 年以来的实践，以及围绕它的理论与批评。", [
   S("precursors", "Visionary & radical design (before 1990)", "愿景建筑与激进设计（1990 年以前）",
     "Paper architecture, megastructures, Italian radical design and anti-design: Archigram, Superstudio, the Metabolists, Fuller, Constant and Papanek.", "纸上建筑、巨构、意大利激进设计与反设计：Archigram、Superstudio、新陈代谢派、Fuller、Constant 与 Papanek。"),
   S("critical", "Critical design (1990–2004)", "批判设计（1990–2004）",
     "Dunne and Raby name critical design at the RCA; ludic, reflective and interrogative design; early critical objects about electronic life.", "Dunne 与 Raby 在皇家艺术学院提出批判设计；游戏性、反思性与诘问式设计；最早关于电子生活的批判物件。"),
   S("rca", "The Design Interactions generation (2005–2015)", "Design Interactions 一代（2005–2015）",
     "The RCA programme and its graduates turn to biotechnology, bodies, robots and policy: the projects most people mean by 'speculative design'.", "皇家艺术学院的这个项目及其毕业生转向生物技术、身体、机器人与政策：人们说“思辨设计”时最常指的那批作品。"),
   S("after", "Speculative design since 2015", "2015 年以来的思辨设计",
     "Immersive installations, speculative architecture and film, climate futures, speculative design in government and industry, and practice beyond Europe.", "沉浸式装置、思辨建筑与影像、气候未来、政府与产业中的思辨设计，以及欧洲之外的实践。"),
   S("theory", "Theory & methods", "理论与方法",
     "The books and papers that define the practice: Hertzian Tales, Speculative Everything, Auger, Malpass, DiSalvo, discursive design and critical design in HCI.", "界定这一实践的著作与论文：Hertzian Tales、Speculative Everything、Auger、Malpass、DiSalvo、话语设计，以及人机交互中的批判设计。"),
   S("critique", "Critiques & decolonising design", "批评与去殖民设计",
     "Whose futures are being speculated: the 2014 critiques of privilege, defuturing, decolonising design, design justice and designs for the pluriverse.", "被思辨的是谁的未来：2014 年对特权的批评、去未来化、去殖民设计、设计正义与多元世界的设计。"),
 ]),
 F("designfiction", "Design Fiction", "设计虚构", "form",
   "Objects and films that suspend disbelief about change: the definitions, the made-up catalogues and devices, corporate vision videos and concept products, and design fiction as a research method in HCI.",
   "让人暂时搁置对变化的怀疑的物件与影片：定义、虚构的目录与设备、企业愿景视频与概念产品，以及作为人机交互研究方法的设计虚构。", [
   S("origins", "Origins & definitions", "起源与定义",
     "Sterling, Bleecker, Kirby's diegetic prototypes, the future mundane and the first typologies of design fiction.", "Sterling、Bleecker、Kirby 的叙事原型、“未来的日常”与最早的设计虚构类型学。"),
   S("artefacts", "Design-fiction artefacts & films", "设计虚构的物件与影片",
     "Catalogues, newspapers, packaging and short films from futures that do not exist: TBD Catalog, HYPER-REALITY, Slaughterbots, EPIC 2014.", "来自并不存在的未来的目录、报纸、包装与短片：TBD Catalog、HYPER-REALITY、Slaughterbots、EPIC 2014。"),
   S("vision", "Vision videos & concept products", "愿景视频与概念产品",
     "How industry rehearses its futures in public: the Memex and Dynabook, Knowledge Navigator, concept cars and the corporate vision video.", "产业如何公开预演自己的未来：Memex 与 Dynabook、Knowledge Navigator、概念车与企业愿景视频。"),
   S("hci", "Design fiction & futuring in HCI", "人机交互中的设计虚构与未来化",
     "Fictional abstracts, design-fiction probes, participatory design fiction and the debate on who gets to future in computing research.", "虚构摘要、设计虚构探针、参与式设计虚构，以及计算研究中“谁有权未来化”的争论。"),
 ]),
 F("experiential", "Experiential & Immersive Futures", "体验式与沉浸式未来", "form",
   "Futures you can walk into: experiential futures, speculative enactments and embodied methods, futures games and simulations, worldbuilding, and the world's fairs and museums that stage tomorrow.",
   "可以走进去的未来：体验式未来、思辨演绎与具身方法、未来游戏与模拟、世界构建，以及上演明天的世博会与博物馆。", [
   S("xf", "Experiential futures", "体验式未来",
     "Candy and Dunagan's practice of making futures tangible in the street, the gallery and the boardroom, and its relatives in guerrilla and immersive scenario work.", "Candy 与 Dunagan 把未来做成街头、展厅与会议室里可触之物的实践，以及游击式与沉浸式情景工作中的同类。"),
   S("enactment", "Speculative enactments & embodied futures", "思辨演绎与具身未来",
     "People act inside a speculation: informance, experience prototyping, user enactments, speculative enactments, immersive design fiction and larp.", "人在思辨之中行动：表演式设计、体验原型、用户演绎、思辨演绎、沉浸式设计虚构与实况角色扮演。"),
   S("games", "Futures games & simulations", "未来游戏与模拟",
     "Games made for thinking about futures: the World Game, foresight card decks, alternate-reality games, policy simulations and tabletop exercises.", "为思考未来而做的游戏：World Game、前瞻卡牌、侵入式现实游戏、政策模拟与桌面推演。"),
   S("worldbuilding", "Worldbuilding", "世界构建",
     "Building a coherent world first and the stories second: from Tolkien's sub-creation to McDowell's world building, live simulations and collaborative worlds.", "先造一个自洽的世界，再讲故事：从 Tolkien 的“次创造”到 McDowell 的世界构建、实时模拟与协作世界。"),
   S("exhibitions", "World's fairs, museums & exhibitions", "世博会、博物馆与展览",
     "Futurama and the world's fairs, museums of the future, and the design and art exhibitions that put futures on show.", "Futurama 与历届世博会、各地的未来博物馆，以及展示未来的设计与艺术展览。"),
 ]),
 # ───────────── Part 4 · Fictions of the future ─────────────
 F("utopia", "Utopia & Dystopia", "乌托邦与反乌托邦", "type",
   "The oldest way of designing another world: utopian texts, dystopias, the critical utopias written since 1945, utopias that were actually built, and utopian studies.",
   "设计另一个世界的最古老方式：乌托邦文本、反乌托邦、1945 年以来的批判乌托邦、真的建成的乌托邦，以及乌托邦研究。", [
   S("utopias", "Utopian texts (to 1945)", "乌托邦文本（至 1945）",
     "From the Peach Blossom Spring and More's Utopia to Bellamy, Morris, Kang Youwei and Wells.", "从《桃花源记》与 More 的《乌托邦》到 Bellamy、Morris、康有为与 Wells。"),
   S("dystopias", "Dystopias", "反乌托邦",
     "We, Brave New World, Nineteen Eighty-Four and their heirs across languages.", "《我们》《美丽新世界》《一九八四》及其在各种语言中的后继者。"),
   S("critical", "Critical utopias (since 1945)", "批判乌托邦（1945 年以来）",
     "Utopias that know their own flaws: feminist, ecological, anarchist and post-scarcity worlds from Le Guin and Russ to Banks and Robinson.", "知道自身缺陷的乌托邦：从 Le Guin、Russ 到 Banks、Robinson 的女性主义、生态、无政府与后稀缺世界。"),
   S("built", "Built utopias & intentional communities", "建成的乌托邦与意向社区",
     "Phalansteries, garden cities, planned capitals, communes and closed ecologies: attempts to live in the future now.", "法伦斯泰尔、田园城市、规划出来的首都、公社与封闭生态：现在就住进未来的尝试。"),
   S("studies", "Utopian studies", "乌托邦研究",
     "Mannheim, Bloch, Sargent, Levitas, Moylan, Jameson and Wright: what utopia is, what it does and how to use it.", "Mannheim、Bloch、Sargent、Levitas、Moylan、Jameson 与 Wright：乌托邦是什么、做什么、怎么用。"),
 ]),
 F("sfstudies", "Science Fiction Studies", "科幻研究", "approach",
   "How science fiction has been theorised: its poetics and definitions, histories and reference works, critical approaches, the study of Chinese and world SF, writers' own manifestos, and SF's relation to futures studies.",
   "科幻如何被理论化：诗学与定义、历史与工具书、批判路径、中国与世界科幻研究、作家自己的宣言，以及科幻与未来学的关系。", [
   S("poetics", "Poetics & definitions", "诗学与定义",
     "Cognitive estrangement and the novum, subjunctivity, the megatext and the long argument over what science fiction is.", "认知陌生化与新奇（novum）、虚拟语气性、巨文本，以及关于“什么是科幻”的漫长争论。"),
   S("histories", "Histories & reference works", "历史与工具书",
     "Histories of the genre, encyclopedias, companions and the journals of SF scholarship.", "类型史、百科全书、研究指南与科幻学术期刊。"),
   S("critical", "Critical approaches: gender, race, empire, ecology", "批判路径：性别、种族、帝国、生态",
     "Feminist, queer, postcolonial, critical-race and ecological readings of SF, from the cyborg manifesto to climate-fiction criticism.", "对科幻的女性主义、酷儿、后殖民、种族批判与生态解读：从赛博格宣言到气候小说批评。"),
   S("global", "Chinese & world SF studies", "中国与世界科幻研究",
     "Scholarship on science fiction in Chinese, Japanese, Russian and other traditions outside the Anglo-American centre.", "关于中文、日文、俄文等英美中心之外的科幻传统的研究。"),
   S("manifestos", "Manifestos & writers on SF", "宣言与作家论科幻",
     "Gernsback's editorials, Heinlein, Ballard's inner space, Le Guin's carrier bag, the cyberpunk preface and the mundane manifesto.", "Gernsback 的发刊词、Heinlein、Ballard 的“内太空”、Le Guin 的“背袋”、赛博朋克序言与 Mundane 宣言。"),
   S("futurology", "SF & futures studies", "科幻与未来学",
     "Writers as futurists, and research on how science fiction is used as foresight.", "作为未来学家的作家，以及关于科幻如何被用作前瞻的研究。"),
 ]),
 F("sflit", "Science Fiction Literature", "科幻文学", "tradition, then period",
   "The fiction itself. Works in Chinese and works from outside the Anglo-American tradition have their own shelves; climate fiction has one too; everything else is shelved by period.",
   "小说本身。中文作品与英美传统之外的作品各有书架，气候小说另有一架，其余按时期排列。", [
   S("proto", "Proto-SF & scientific romance (to 1925)", "原型科幻与科学传奇（至 1925）",
     "From Lucian and Kepler to Shelley, Verne and Wells: journeys, inventions and the first futures.", "从 Lucian、Kepler 到 Shelley、Verne 与 Wells：旅行、发明与最早的未来。"),
   S("golden", "Pulp & Golden Age (1926–1959)", "纸浆杂志与黄金时代（1926–1959）",
     "Amazing Stories, Astounding and the post-war paperbacks: Asimov, Heinlein, Clarke, Bradbury, Stapledon.", "Amazing Stories、Astounding 与战后平装书：Asimov、Heinlein、Clarke、Bradbury、Stapledon。"),
   S("newwave", "New Wave & the 1970s (1960–1983)", "新浪潮与 1970 年代（1960–1983）",
     "Inner space, the soft sciences and the feminist seventies: Ballard, Dick, Le Guin, Delany, Russ, Butler, Brunner.", "内太空、软科学与女性主义的七十年代：Ballard、Dick、Le Guin、Delany、Russ、Butler、Brunner。"),
   S("cyberpunk", "Cyberpunk & posthuman SF (1984–2005)", "赛博朋克与后人类科幻（1984–2005）",
     "Networks, bodies, minds and the singularity: Gibson, Sterling, Stephenson, Vinge, Egan, Banks, Chiang.", "网络、身体、心智与奇点：Gibson、Sterling、Stephenson、Vinge、Egan、Banks、Chiang。"),
   S("contemporary", "Contemporary SF (since 2006)", "当代科幻（2006 年以来）",
     "Near futures, platform life, artificial minds and wider casts of authors.", "近未来、平台生活、人工心智，以及更广的作者群。"),
   S("climate", "Climate fiction", "气候小说",
     "Novels of ecological crisis and repair, from The Drowned World to The Ministry for the Future and solarpunk.", "关于生态危机与修复的小说：从《淹没的世界》到《未来部》与太阳朋克。"),
   S("chinese", "Chinese-language SF", "中文科幻",
     "From late-Qing futures to Liu Cixin, Han Song, Hao Jingfang, Chen Qiufan and writers in Taiwan and Hong Kong.", "从晚清的未来想象到刘慈欣、韩松、郝景芳、陈楸帆，以及台湾与香港的作家。"),
   S("world", "World SF", "世界科幻",
     "Science fiction from Russia and Eastern Europe, Japan and Korea, South Asia, the Arab world, Africa and Latin America.", "来自俄罗斯与东欧、日本与韩国、南亚、阿拉伯世界、非洲与拉丁美洲的科幻。"),
 ]),
 F("screen", "Screen, Games & Sound", "影像、游戏与声音", "medium, then period",
   "Futures seen, played and heard: cinema in three periods, television, anime and comics, video and tabletop games, music, and the craft of designing futures for the screen.",
   "被看见、被玩、被听见的未来：三个时期的电影、电视、动画与漫画、电子与桌面游戏、音乐，以及为银幕设计未来的手艺。", [
   S("film-early", "Cinema to 1976", "电影（至 1976）",
     "From A Trip to the Moon and Metropolis to 2001 and Solaris.", "从《月球旅行记》《大都会》到《2001 太空漫游》与《索拉里斯》。"),
   S("film-late", "Cinema 1977–1999", "电影（1977–1999）",
     "Used futures, cyberpunk and simulation: Alien, Blade Runner, Brazil, Gattaca, The Matrix.", "用旧了的未来、赛博朋克与仿真：《异形》《银翼杀手》《妙想天开》《千钧一发》《黑客帝国》。"),
   S("film-now", "Cinema since 2000", "电影（2000 年以来）",
     "Near futures, AI and world cinema: Minority Report, Children of Men, Her, Arrival, The Wandering Earth.", "近未来、AI 与世界电影：《少数派报告》《人类之子》《她》《降临》《流浪地球》。"),
   S("tv", "Television & series", "电视与剧集",
     "Star Trek, The Jetsons, Tomorrow's World, Black Mirror, Severance and the long-form future.", "《星际迷航》《杰森一家》、Tomorrow's World、《黑镜》《人生切割术》与长篇连续的未来。"),
   S("anime", "Anime, animation & comics", "动画与漫画",
     "Astro Boy, Akira, Ghost in the Shell, Dennō Coil, Métal Hurlant, The Eternaut.", "《铁臂阿童木》《阿基拉》《攻壳机动队》《电脑线圈》、Métal Hurlant、《永恒者》。"),
   S("games", "Video & tabletop games", "电子与桌面游戏",
     "Commercial games that build futures to play in, from Cyberpunk 2020 and Alpha Centauri to Disco Elysium and Citizen Sleeper.", "建造未来供人游玩的商业游戏：从 Cyberpunk 2020、Alpha Centauri 到 Disco Elysium 与 Citizen Sleeper。"),
   S("music", "Music & sonic futures", "音乐与声音的未来",
     "Sun Ra, Kraftwerk, Detroit techno, Drexciya, Björk, Janelle Monáe, Hatsune Miku and the theory of sonic fiction.", "Sun Ra、Kraftwerk、底特律 techno、Drexciya、Björk、Janelle Monáe、初音未来与“声音虚构”理论。"),
   S("design", "Designing screen futures", "设计银幕上的未来",
     "Concept artists, production designers, science advisers and the study of fictional interfaces.", "概念美术师、美术指导、科学顾问，以及对虚构界面的研究。"),
 ]),
 F("sfmethod", "Science Fiction as Method", "作为方法的科幻", "use",
   "Science fiction put to work: prototyping and 'useful fiction', stories commissioned by journals, labs, companies and armies, and science fiction science, which runs experiments on futures that do not exist yet.",
   "被拿来用的科幻：原型与“有用的虚构”，期刊、实验室、企业与军队委托的小说，以及对尚不存在的未来做实验的“科幻科学”。", [
   S("prototyping", "SF prototyping, useful fiction & teaching", "科幻原型、“有用的虚构”与教学",
     "Science fiction prototyping, threatcasting, fictional intelligence, and science fiction in ethics and engineering teaching.", "科幻原型、威胁推演、虚构情报（FICINT），以及伦理与工程教学中的科幻。"),
   S("commissions", "Commissioned & institutional SF", "委托与机构科幻",
     "Nature Futures, Hieroglyph, Twelve Tomorrows, Future Tense, and fiction commissioned by companies, governments and prizes.", "Nature Futures、Hieroglyph、Twelve Tomorrows、Future Tense，以及企业、政府与奖项委托的小说。"),
   S("sfscience", "Science fiction science & experimental futures", "科幻科学与实验性未来",
     "Controlled experiments on the behavioural effects of future technologies: the Moral Machine, machine behaviour, future-self studies and simulated societies.", "对未来技术的行为效应做受控实验：Moral Machine、机器行为、未来自我研究与模拟社会。"),
 ]),
 # ───────────── Part 5 · Movements & frontiers ─────────────
 F("futurisms", "Futurisms", "诸未来主义", "movement",
   "Movements that claim the future for someone: the avant-gardes of 1909–1939, the Space Age and its retro afterlives, Afrofuturism, Indigenous futurisms, Sino-, Gulf and other futurisms, solarpunk and protopia, transhumanism and space.",
   "为某些人争夺未来的运动：1909–1939 年的先锋派、太空时代及其复古余生、非洲未来主义、原住民未来主义、中华未来主义与海湾未来主义等、太阳朋克与渐进乌托邦、超人类主义与太空。", [
   S("avant", "Avant-garde futurisms & cosmism (1909–1939)", "先锋派未来主义与宇宙主义（1909–1939）",
     "Italian and Russian Futurism, Constructivism, Russian cosmism and the modern movement's faith in the new.", "意大利与俄国未来主义、构成主义、俄国宇宙主义，以及现代运动对“新”的信仰。"),
   S("retro", "Space Age, retrofuturism & the -punks", "太空时代、复古未来主义与各种“朋克”",
     "Yesterday's tomorrows: Space Age design, paleofutures, steampunk and the aesthetics of futures that did not happen.", "昨天的明天：太空时代设计、古未来、蒸汽朋克，以及没有发生的未来的美学。"),
   S("afro", "Afrofuturism & Africanfuturism", "非洲未来主义",
     "From Sun Ra, Octavia Butler and the 1990s theorists to Black Quantum Futurism, Africanfuturism and Afrofuturist design.", "从 Sun Ra、Octavia Butler 与 1990 年代的理论家，到黑人量子未来主义、Africanfuturism 与非洲未来主义设计。"),
   S("indigenous", "Indigenous futurisms", "原住民未来主义",
     "Indigenous peoples as the authors of futures: fiction, art, games, protocols for AI and theories of futurity.", "原住民作为未来的作者：小说、艺术、游戏、AI 协议与关于“未来性”的理论。"),
   S("global", "Sino-, Gulf, Latinx & other futurisms", "中华、海湾、拉美裔与其他未来主义",
     "Sinofuturism and techno-orientalism, Gulf Futurism and Arabfuturism, Chicanafuturism, ethnofuturism and the pluriverse.", "中华未来主义与技术东方主义、海湾未来主义与阿拉伯未来主义、奇卡纳未来主义、民族未来主义与多元世界。"),
   S("hopeful", "Solarpunk, protopia & hopeful futures", "太阳朋克、渐进乌托邦与希望的未来",
     "Movements that set out to make desirable futures imaginable again: solarpunk, hopepunk, protopia and existential hope.", "要让可欲的未来重新变得可以想象的运动：太阳朋克、希望朋克、渐进乌托邦与“存在的希望”。"),
   S("transhuman", "Transhumanism & space futures", "超人类主义与太空未来",
     "Remaking the human and leaving the planet: transhumanism and extropy, space colonies, and their critics.", "改造人类与离开地球：超人类主义与 extropy、太空殖民地，以及它们的批评者。"),
 ]),
 F("ai", "AI Futures", "人工智能的未来", "genre of claim",
   "The future as told about, forecast for and now generated by artificial intelligence: narratives and imaginaries, the singularity and superintelligence, forecasting, scenarios and manifestos, and futuring with generative AI.",
   "关于人工智能被讲述、被预测、如今又由它生成的未来：叙事与想象、奇点与超级智能、预测、情景与宣言，以及用生成式 AI 做未来。", [
   S("narratives", "AI narratives & imaginaries", "AI 叙事与想象",
     "How intelligent machines have been imagined, promised and feared, and research on why those stories matter.", "智能机器如何被想象、被许诺、被恐惧，以及为何这些故事重要的研究。"),
   S("singularity", "Singularity & superintelligence", "奇点与超级智能",
     "The intelligence explosion from Good and Vinge to Bostrom, and the arguments about risk that follow from it.", "从 Good、Vinge 到 Bostrom 的智能爆炸，以及由此而来的风险论证。"),
   S("forecasting", "Forecasting AI & AI forecasters", "预测 AI 与 AI 预测者",
     "Expert surveys, timeline models and trend lines for AI, and language models that forecast.", "关于 AI 的专家调查、时间线模型与趋势线，以及会做预测的语言模型。"),
   S("scenarios", "AI scenarios & manifestos", "AI 情景与宣言",
     "Scenario forecasts, essays and declarations that try to steer what AI becomes, and the fiction written inside the AI-safety community.", "试图引导 AI 走向的情景预测、文章与宣言，以及 AI 安全社群内部写的小说。"),
   S("generative", "Generative futures: futuring with AI", "生成式未来：用 AI 做未来",
     "Language models, generative agents and world models used to write scenarios, simulate societies and prototype futures at scale.", "用语言模型、生成式智能体与世界模型来写情景、模拟社会、成规模地制作未来原型。"),
 ]),
]

GROUPS = [
 {"id": "ideas", "en": "Ideas of the future", "zh": "未来的观念", "desc_en": "What the future is, where the idea came from, and how futures act on the present.", "desc_zh": "未来是什么、这个观念从哪里来、未来如何作用于当下。", "fields": ["history", "theory", "hyperstition"]},
 {"id": "discipline", "en": "Futures studies & foresight", "zh": "未来学与前瞻", "desc_en": "The discipline, its methods and the institutions that use them.", "desc_zh": "这门学科、它的方法，以及使用这些方法的机构。", "fields": ["futures", "methods", "institutions", "planetary"]},
 {"id": "design", "en": "Designing futures", "zh": "设计未来", "desc_en": "Futures made as objects, films and experiences.", "desc_zh": "做成物件、影片与体验的未来。", "fields": ["speculative", "designfiction", "experiential"]},
 {"id": "fiction", "en": "Fictions of the future", "zh": "虚构未来", "desc_en": "Utopia, science fiction and its theory, on the page, on screen and at work.", "desc_zh": "乌托邦、科幻及其理论：纸上的、银幕上的、被拿来用的。", "fields": ["utopia", "sfstudies", "sflit", "screen", "sfmethod"]},
 {"id": "frontier", "en": "Movements & frontiers", "zh": "运动与前沿", "desc_en": "Who claims the future, and the futures now told about and by machines.", "desc_zh": "谁在争夺未来，以及如今关于机器、由机器讲述的未来。", "fields": ["futurisms", "ai"]},
]

ERAS = [
 {"id": "prophecy", "from": -3000, "to": 1749, "en": "Prophecy & providence", "zh": "预言与天命", "label": "before 1750"},
 {"id": "progress", "from": 1750, "to": 1899, "en": "The discovery of the future", "zh": "发现未来", "label": "1750–1899"},
 {"id": "anticipations", "from": 1900, "to": 1944, "en": "Prophets, planners & avant-gardes", "zh": "先知、规划者与先锋派", "label": "1900–1944"},
 {"id": "coldwar", "from": 1945, "to": 1964, "en": "Cold-War futurology", "zh": "冷战未来学", "label": "1945–1964"},
 {"id": "movement", "from": 1965, "to": 1979, "en": "The futures movement", "zh": "未来运动", "label": "1965–1979"},
 {"id": "professional", "from": 1980, "to": 1999, "en": "Professional foresight & cancelled futures", "zh": "职业化的前瞻与被取消的未来", "label": "1980–1999"},
 {"id": "designturn", "from": 2000, "to": 2015, "en": "The design turn", "zh": "设计转向", "label": "2000–2015"},
 {"id": "generative", "from": 2016, "to": 2100, "en": "Plural, planetary & generated futures", "zh": "多元、行星与生成的未来", "label": "2016–now"},
]

FAMILIES = [
 ["words", "Names for the field", "学科的名字", "Futurology, futures studies, foresight, la prospective, anticipation, futurism: the same thing, or not?", "未来学、未来研究、前瞻、la prospective、预期、未来主义：是不是一回事？"],
 ["statements", "Statements about the future", "关于未来的陈述", "Prediction, forecast, projection, scenario, vision, prophecy: what each claims and how each can be wrong.", "预言、预测、推演、情景、愿景、先知之言：各自主张什么，又各自怎样出错。"],
 ["spaces", "The space of futures", "未来的空间", "Possible, plausible, probable, preferable; official, default, used and disowned futures.", "可能的、可信的、很可能的、可欲的；官方的、默认的、用旧的与被弃的未来。"],
 ["signals", "Signals & surprises", "信号与意外", "Trends, drivers, weak signals, wild cards, black swans and the other animals.", "趋势、驱动力、弱信号、意外牌、黑天鹅与其他动物。"],
 ["time", "Time & the future", "时间与未来", "Horizons of expectation, present futures, the long now, deep time and futurity.", "期待视域、当下的未来、长远的现在、深时与未来性。"],
 ["anticipation", "Anticipating", "预期", "Anticipation, expectation, prospection, imaginaries, hype and hope.", "预期、期望、前瞻心理、想象、炒作与希望。"],
 ["acting", "Acting on the future in advance", "提前对未来行动", "Risk and uncertainty, precaution, pre-emption, preparedness, premediation.", "风险与不确定性、预防、先发制人、应急准备、预媒介化。"],
 ["selffulfilling", "Futures that make themselves", "使自身成真的未来", "Self-fulfilling prophecy, performativity, hyperstition, accelerationism, diegetic prototypes.", "自我实现的预言、述行性、超信、加速主义、叙事原型。"],
 ["utopia", "Utopia words", "乌托邦的词汇", "Utopia, dystopia, heterotopia, protopia and their relatives.", "乌托邦、反乌托邦、异托邦、渐进乌托邦及其亲属。"],
 ["lost", "Lost futures", "失落的未来", "Hauntology, retrofuturism, capitalist realism, no future.", "幽灵学、复古未来主义、资本主义现实主义、没有未来。"],
 ["design", "Designing futures", "设计未来的词汇", "Critical design, speculative design, design fiction, experiential futures, speculative enactment and the qualities they trade in.", "批判设计、思辨设计、设计虚构、体验式未来、思辨演绎，以及它们所讲究的品质。"],
 ["sf", "Science fiction words", "科幻的词汇", "Estrangement, the novum, speculative fiction and fabulation, and the genre's many labels.", "陌生化、新奇、思辨小说与思辨虚构，以及这个类型的众多标签。"],
 ["futurisms", "Futurisms", "诸未来主义", "Futurism, Afrofuturism, Africanfuturism, Sinofuturism, transhumanism and the rest.", "未来主义、非洲未来主义、Africanfuturism、中华未来主义、超人类主义等等。"],
 ["longterm", "Long-term & planetary", "长期与行星", "Longtermism, existential risk, the Anthropocene, limits and future generations.", "长期主义、生存风险、人类世、极限与子孙后代。"],
 ["ai", "AI futures words", "AI 未来的词汇", "Singularity, superintelligence, AGI, timelines, takeoff, alignment and generated futures.", "奇点、超级智能、AGI、时间线、起飞、对齐与生成的未来。"],
 ["divination", "Divination & traditional futures", "占卜与传统的未来", "Oracle bones, the Yijing, omens, astrology, oracles, calendars and the other old ways of asking what will come.", "甲骨、易经、征兆、星占、神谕、历法，以及其他古老的问未来的方式。"],
 ["cycles", "Cycles & macrohistory", "循环与宏观历史", "Dynastic cycles, the five phases, ages of the world, long waves and generations: the shapes history is said to repeat.", "王朝循环、五德终始、世界诸纪元、长波与世代：人们认为历史会重复的形状。"],
 ["othertimes", "Counterfactual & other times", "反事实与别的时间", "Alternate history, alternative presents, branching time, futures archaeology, deep time and messages to the far future.", "架空历史、另类当下、分叉的时间、未来考古、深时与写给遥远未来的讯息。"],
 ["transitions", "Transitions & change curves", "转型与变化曲线", "Laws of technical change, S-curves, disruption, socio-technical transitions and resilience cycles.", "技术变化的定律、S 曲线、颠覆、社会技术转型与韧性循环。"],
 ["uncertainty", "Uncertainty & complexity", "不确定性与复杂性", "Levels of uncertainty, complexity frameworks, adaptive pathways and decisions that hold up across many futures.", "不确定性的层级、复杂性框架、适应性路径，以及在许多未来里都站得住的决策。"],
 ["rtd", "Research through design", "通过设计做研究", "Research into, through and for design; lab, field and showroom; annotated portfolios and strong concepts.", "关于设计、通过设计、为了设计的研究；实验室、田野与展厅；注释作品集与强概念。"],
 ["meta", "Meta future", "元未来", "Anticipating anticipation: expectations of expectations, forecasts of forecasts, reflexive and second-order futures, and the futures of the future.", "对预期的预期：对期望的期望、对预测的预测、反身的与二阶的未来，以及未来的未来。"],
 ["capacity", "Anticipation as a capacity", "作为能力的预期", "How cells, brains, animals, people, institutions and machines run ahead of the present: anticipatory systems, predictive processing, mental time travel, prospection.", "细胞、大脑、动物、人、制度与机器怎样跑在当下前面：预期系统、预测加工、心理时间旅行、前瞻。"],
 ["quality", "Quality of speculation", "思辨的品质", "What a future is judged by: plausibility, probability, preferability, coherence, provocation, ambiguity, legitimacy and the other qualities, the criteria each tradition uses, and the tensions between them.", "一个未来以什么来评判：可信度、概率、可取性、连贯性、激发性、含混性、正当性等品质，各传统使用的标准，以及它们之间的张力。"],
]

MODES = [
 ["imagining", "Imagining", "想象", "Futures written or drawn by an author for readers: fiction, design fiction, essays, images.", "作者为读者写下或画出的未来：小说、设计虚构、文章、图像。"],
 ["sharing", "Sharing", "分享", "Futures made together with participants: workshops, participatory foresight, games and surveys.", "与参与者一起造出的未来：工作坊、参与式前瞻、游戏与调查。"],
 ["enacting", "Enacting", "演绎", "Futures lived through in an experience: experiential futures, speculative enactments, immersive and VR futures.", "在体验中亲历的未来：体验式未来、思辨演绎、沉浸式与 VR 未来。"],
 ["generating", "Generating", "生成", "Futures generated with AI, at a scale no one reads in full, and read back by machines.", "用 AI 生成的未来：量大到没有人能读完，又被机器读回。"],
]
LENSES = [
 ["decolonial", "Decolonial & non-Western", "去殖民与非西方"], ["black", "Black futures", "黑人未来"], ["indigenous", "Indigenous", "原住民"],
 ["feminist", "Feminist & queer", "女性主义与酷儿"], ["ecology", "Climate & ecology", "气候与生态"], ["ai", "AI", "人工智能"],
 ["bio", "Bodies & biotech", "身体与生物技术"], ["space", "Space", "太空"],
 ["policy", "Policy & government", "政策与政府"], ["business", "Business & corporate", "商业与企业"], ["play", "Games & play", "游戏与玩"],
 ["city", "Cities & architecture", "城市与建筑"], ["chinese", "Chinese futures", "中文世界的未来"], ["hci", "HCI research", "人机交互研究"],
]
KINDS = [
 ["book", "Book", "书"], ["fiction", "Novel / story", "小说"], ["paper", "Paper", "论文"], ["essay", "Essay / report", "文章与报告"],
 ["project", "Project", "项目"], ["artefact", "Artefact / installation", "物件与装置"], ["exhibition", "Exhibition / museum / expo", "展览、博物馆与博览会"],
 ["film", "Film / TV", "电影与剧集"], ["video", "Video", "视频"], ["game", "Game", "游戏"], ["method", "Method / toolkit", "方法与工具"],
 ["journal", "Journal / series", "期刊与系列"], ["policy", "Law / policy", "法律与政策"], ["music", "Music", "音乐"],
]
STATUS = [["peer-reviewed", "Peer-reviewed", "同行评审"], ["preprint", "Preprint", "预印本"], ["other", "Not a paper", "非论文"]]
ORG_TYPES = [
 ["studio", "Studios & practices", "工作室与实践", "Design studios and practices that make futures.", "制造未来的设计工作室与实践。"],
 ["lab", "Labs, centres & programmes", "实验室、中心与项目", "University labs, research centres and degree programmes.", "大学实验室、研究中心与学位项目。"],
 ["institute", "Institutes & think tanks", "研究所与智库", "Futures institutes, foundations and think tanks.", "未来研究所、基金会与智库。"],
 ["government", "Government & international foresight", "政府与国际前瞻", "Foresight units in governments and international organisations.", "政府与国际组织中的前瞻机构。"],
 ["company", "Companies & consultancies", "企业与咨询公司", "Companies, consultancies and corporate foresight teams.", "企业、咨询公司与企业内部的前瞻团队。"],
 ["museum", "Museums, festivals & venues", "博物馆、节展与场馆", "Museums, festivals and places that exhibit futures.", "展示未来的博物馆、节展与场所。"],
 ["journal", "Journals & publishers", "期刊与出版", "Journals, magazines, book series and presses.", "期刊、杂志、丛书与出版社。"],
 ["community", "Societies & communities", "学会与社群", "Professional societies, networks, prizes and communities of practice.", "专业学会、网络、奖项与实践社群。"],
]
ROLES = [
 ["futurist", "Futurists", "未来学家"], ["theorist", "Theorists & scholars", "理论家与学者"], ["designer", "Designers", "设计师"], ["artist", "Artists", "艺术家"],
 ["architect", "Architects", "建筑师"], ["writer", "Writers", "作家"], ["filmmaker", "Film-makers", "电影人"], ["musician", "Musicians", "音乐人"],
 ["scientist", "Scientists", "科学家"], ["technologist", "Technologists", "技术人"], ["forecaster", "Forecasters", "预测者"], ["organiser", "Organisers & officials", "组织者与官员"],
 ["critic", "Critics", "批评家"], ["curator", "Curators", "策展人"],
]
COLLECTIONS = [
 {"id": "start", "type": "path", "en": "Start here", "zh": "从这里开始",
  "desc_en": "A short reading path: one or two essential works per field.", "desc_zh": "一条短阅读路径：每个领域一两项必读。"},
 {"id": "classic", "type": "canon", "en": "Classics", "zh": "经典",
  "desc_en": "The canonical works that every field cites: the books, projects and films people mean when they name the field.", "desc_zh": "每个领域都会引用的经典：人们提到这个领域时所指的那些书、项目与电影。"},
 {"id": "amber", "type": "survey", "en": "Amber's research line", "zh": "Amber 的研究线",
  "desc_en": "Works by Botao Amber Hu and Reality Design Lab on speculative design, enactment and generative futures.", "desc_zh": "Botao Amber Hu 与 Reality Design Lab 关于思辨设计、演绎与生成式未来的作品。"},
]

META = ROOT / "data" / "meta"
for f in FIELDS:
    m = META / f"{f['id']}.json"
    if m.exists():
        d = json.loads(m.read_text())
        for k in ("history_en", "history_zh"):
            if d.get(k):
                f[k] = d[k]
eras_meta = META / "_eras.json"
if eras_meta.exists():
    em = json.loads(eras_meta.read_text())
    for e in ERAS:
        e.update({k: v for k, v in em.get(e["id"], {}).items() if k in ("text_en", "text_zh")})

tax = {"version": 2, "fields": FIELDS, "field_groups": GROUPS, "eras": ERAS, "families": FAMILIES, "modes": MODES, "lenses": LENSES, "kinds": KINDS,
       "status": STATUS, "org_types": ORG_TYPES, "roles": ROLES, "collections": COLLECTIONS}
p = ROOT / "data" / "taxonomy.json"
p.write_text(json.dumps(tax, ensure_ascii=False, indent=1))
ids = [s["id"] for f in FIELDS for s in f["subs"]]
print(p, len(ids), "subfields in", len(FIELDS), "fields,", len(GROUPS), "parts")
