import _w
from _w import W

_w.FIELD = "practice"

NAT = "Nature (Futures)"

WORKS = [
 # ---- SF prototyping, ubicomp visions
 W("prototyping", "book", 2011, "Science Fiction Prototyping: Designing the Future with Science Fiction", "Brian David Johnson", "Morgan & Claypool (Synthesis Lectures on Computer Science)", "",
   "Intel's futurist sets out how to write short SF stories that prototype a technology and its consequences.", "英特尔的未来学家阐述如何写短篇科幻来为一项技术及其后果做原型。",
   doi="10.1007/978-3-031-01796-4", classic=True, start=True, concept=("science fiction prototyping", "科幻原型")),
 W("prototyping", "paper", 1991, "The Computer for the 21st Century", "Mark Weiser", "Scientific American 265(3)", "",
   "The Xerox PARC vision of ubiquitous computing: tabs, pads and boards that disappear into the world.", "施乐 PARC 的普适计算愿景：标签、平板与白板消融到世界之中。",
   doi="10.1038/scientificamerican0991-94", classic=True, start=True, also=["designfiction"], lenses=["hci"]),
 W("prototyping", "paper", 2007, "Yesterday's tomorrows: notes on ubiquitous computing's dominant vision", "Genevieve Bell, Paul Dourish", "Personal and Ubiquitous Computing 11(2)", "",
   "Ubicomp keeps placing its vision in a 'proximate future' that is always just out of reach.", "普适计算总把它的愿景放在一个永远差一点就够得着的“临近未来”。",
   doi="10.1007/s00779-006-0071-x", concept=("proximate future", "临近未来"), lenses=["hci"], classic=True),
 W("prototyping", "paper", 2008, "A Survey of Human-Computer Interaction Design in Science Fiction Movies", "Michael Schmitz, Christoph Endres, Andreas Butz", "INTETAIN 2008", "",
   "Catalogues the interfaces of SF films and asks which ones later became real.", "整理科幻电影中的界面，追问其中哪些后来成真。", doi="10.4108/icst.intetain2008.2476", lenses=["hci"]),
 W("prototyping", "paper", 2011, "Science fiction prototyping and security education: cultivating contextual and societal thinking in computer security education and beyond", "Tadayoshi Kohno, Brian David Johnson", "SIGCSE 2011", "",
   "Students write SF stories to think about the security and social context of future technologies.", "学生通过写科幻故事来思考未来技术的安全与社会情境。", doi="10.1145/1953163.1953173", lenses=["hci"]),
 W("prototyping", "paper", 2015, "Science Fiction and the Reality of HCI: Inspirations, Fictions and Futures", "Omar Mubin, Mohammad Obaid, Wolmet Barendregt, Simeon Simoff", "OzCHI 2015", "",
   "Maps how HCI research cites and is inspired by SF.", "梳理 HCI 研究如何引用科幻、受科幻启发。", doi="10.1145/2838739.2838835", lenses=["hci"]),
 W("prototyping", "paper", 2017, "The Fiction in Computer Science: A Qualitative Data Analysis of the ACM Digital Library for Traces of Star Trek", "Philipp Jordan, Brent Auernheimer", "AHFE 2017, Advances in Intelligent Systems and Computing 607", "",
   "Traces Star Trek in the ACM Digital Library: how one TV franchise seeded computing research.", "在 ACM 数字图书馆中追踪《星际迷航》：一部电视剧如何为计算研究播种。", doi="10.1007/978-3-319-60492-3_48", lenses=["hci"]),
 # ---- commissioned fiction & imagination programmes
 W("commissions", "essay", 2011, "Innovation Starvation", "Neal Stephenson", "World Policy Journal 28(3)", "",
   "SF writers should supply 'big ideas' again so engineers can 'get big stuff done'; this led to Project Hieroglyph.", "科幻作家应该重新提供“大想法”，让工程师“把大事做成”；这催生了 Hieroglyph 项目。",
   doi="10.1177/0740277511425349", classic=True, start=True),
 W("commissions", "book", 2014, "Hieroglyph: Stories and Visions for a Better Future", "Ed Finn, Kathryn Cramer (eds.)", "William Morrow", "https://hieroglyph.asu.edu/",
   "Stephenson, Sterling, Doctorow and others write optimistic, plausible futures with scientists at ASU.", "Stephenson、Sterling、Doctorow 等人与亚利桑那州立大学的科学家合作，写乐观而可信的未来。", wayback=True, also=["futurisms"]),
 W("commissions", "project", 2014, "Center for Science and the Imagination", "Ed Finn (director)", "Arizona State University", "https://csi.asu.edu/",
   "ASU centre that brings writers, artists and scientists together for collaborative futures, from Hieroglyph to Future Tense Fiction.", "亚利桑那州立大学的中心，把作家、艺术家与科学家聚在一起协作想象未来，从 Hieroglyph 到 Future Tense Fiction。", groups=["asu-csi"], year_ok=True),
 W("commissions", "project", 1999, "Futures (Nature's science fiction column)", "Nature; started by Henry Gee", NAT, "https://www.nature.com/nature/articles?type=futures",
   "A weekly page of short SF in the world's leading science journal since November 1999.", "自 1999 年 11 月以来，世界顶尖科学期刊上每周一页的短篇科幻。", classic=True, start=True, year_ok=True,
   note=("Links go to nature.com; this site holds no Futures text.", "链接指向 nature.com；本站不收录任何 Futures 原文。")),
 W("commissions", "fiction", 1999, "Improving the neighbourhood", "Arthur C. Clarke", "Nature 402, 19", "https://www.nature.com/articles/46906",
   "The first Nature Futures story: a farewell message to a civilisation that destroyed itself.", "Nature Futures 的第一篇小说：一条给自我毁灭的文明的告别讯息。", doi="10.1038/46906"),
 W("commissions", "fiction", 2005, "What's expected of us", "Ted Chiang", "Nature 436, 150", "https://www.nature.com/articles/436150a",
   "A one-page story about a device that proves free will does not exist.", "一页纸的小说：一个证明自由意志不存在的装置。", doi="10.1038/436150a", classic=True),
 W("commissions", "fiction", 2006, "Printcrime", "Cory Doctorow", "Nature 439, 242", "https://www.nature.com/articles/439242a",
   "A short story about outlawed 3D printers, later the opening of Doctorow's collection Overclocked.", "关于被取缔的 3D 打印机的短篇，后来成为 Doctorow 小说集 Overclocked 的开篇。", doi="10.1038/439242a"),
 W("commissions", "project", 2017, "Future Tense Fiction", "Slate, New America, ASU Center for Science and the Imagination", "Slate", "https://slate.com/technology/future-tense",
   "Monthly commissioned stories about how technology and science will change our lives, each with an expert response essay.", "每月委约的小说，讲述科技与科学将如何改变生活，每篇配一篇专家回应文章。", year_ok=True),
 W("commissions", "book", 2011, "TRSF / Twelve Tomorrows", "MIT Technology Review (eds.)", "MIT Technology Review / MIT Press", "",
   "A technology magazine's annual anthology of commissioned near-future fiction, first as TRSF (2011), later as Twelve Tomorrows.", "一本科技杂志每年出版的委约近未来小说选集，最初名为 TRSF（2011），后改名 Twelve Tomorrows。", ol_title="Twelve Tomorrows", year_ok=True),
 W("commissions", "project", 2019, "Red Team Defense", "French Defence Innovation Agency (AID), PSL University", "Agence de l'innovation de défense", "https://redteamdefense.org/",
   "The French armed forces hired SF writers to imagine threats of 2030–2060.", "法国军方聘请科幻作家想象 2030–2060 年的威胁。", lenses=["policy"], also=["foresight"]),
 W("commissions", "project", 2015, "Microsoft Future Visions", "Microsoft Research", "Microsoft", "https://news.microsoft.com/futurevisions/",
   "Original SF by Greg Bear, Nancy Kress, Elizabeth Bear and others, written after visits to Microsoft Research labs.", "Greg Bear、Nancy Kress、Elizabeth Bear 等人参观微软研究院实验室后写的原创科幻。", ol_title="Future Visions: Original Science Fiction Inspired by Microsoft", trusted=True),
 W("commissions", "project", 2017, "XPRIZE Science Fiction Advisory Council", "XPRIZE Foundation", "XPRIZE", "",
   "About 60 SF writers advise the prize foundation and wrote 'Seat 14C', a story collection about 2037.", "约 60 位科幻作家为奖金基金会提供咨询，并写了以 2037 年为背景的小说集 Seat 14C。", wiki="XPRIZE Foundation", year_ok=True),
 W("commissions", "exhibition", 2023, "81st World Science Fiction Convention (Chengdu Worldcon)", "Chengdu Science Fiction Society", "Chengdu, China", "",
   "The first Worldcon held in China, with a purpose-built science fiction museum.", "首次在中国举办的世界科幻大会，并为此新建了科幻馆。", wiki="81st World Science Fiction Convention", lenses=["chinese"]),
 # ---- SF as a research method
 W("sfscience", "paper", 2025, "Science fiction science method", "Iyad Rahwan, Azim Shariff, Jean-François Bonnefon", "Nature 644", "",
   "Running behavioural experiments on people placed in simulated futures to study technologies that do not yet exist.", "把人置于模拟的未来中做行为实验，以研究尚不存在的技术。",
   doi="10.1038/s41586-025-09194-6", arxiv="2508.03430", classic=True, start=True, also=["experiential"], modes=["enacting"], concept=("science fiction science", "科幻科学")),
 W("sfscience", "paper", 2016, "The social dilemma of autonomous vehicles", "Jean-François Bonnefon, Azim Shariff, Iyad Rahwan", "Science 352(6293)", "",
   "People want others' self-driving cars to sacrifice passengers, but not their own.", "人们希望别人的自动驾驶汽车牺牲乘客，自己的不要。", doi="10.1126/science.aaf2654"),
 W("sfscience", "paper", 2018, "The Moral Machine experiment", "Edmond Awad, Sohan Dsouza, Richard Kim, Jonathan Schulz, Joseph Henrich, Azim Shariff, Jean-François Bonnefon, Iyad Rahwan", "Nature 563", "",
   "Forty million decisions in trolley-style dilemmas from 233 countries and territories.", "来自 233 个国家与地区、四千万个电车难题式的决策。", doi="10.1038/s41586-018-0637-6", lenses=["ai"]),
 W("sfscience", "project", 2016, "Moral Machine", "Scalable Cooperation group, MIT Media Lab", "moralmachine.net", "https://www.moralmachine.net/",
   "The online game behind the Moral Machine experiment.", "Moral Machine 实验背后的在线游戏。", lenses=["play", "ai"], year_ok=True),
 W("sfscience", "paper", 2019, "Machine behaviour", "Iyad Rahwan et al.", "Nature 568", "",
   "Calls for studying intelligent machines as a new class of actors with their own behaviour.", "呼吁把智能机器作为一类拥有自身行为的新行动者来研究。", doi="10.1038/s41586-019-1138-y", lenses=["ai"]),
]
WORKS = [w for w in WORKS if w]
