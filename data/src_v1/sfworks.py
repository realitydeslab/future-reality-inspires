import _w
from _w import W

_w.FIELD = "sfworks"


def F(sub, year, title, author, en, zh, wiki=None, **kw):
    return W(sub, "fiction", year, title, author, kw.pop("venue", ""), kw.pop("url", ""), en, zh, wiki=wiki or title, **kw)


WORKS = [
 # ---- foundations
 F("foundations", 1818, "Frankenstein; or, The Modern Prometheus", "Mary Shelley", "A made creature and its abandoned maker: the founding myth of technology's responsibility.", "一个被造出的生命和抛弃它的造物主：关于技术责任的奠基神话。", wiki="Frankenstein", classic=True, start=True, lenses=["feminist"], year_ok=True),
 F("foundations", 1826, "The Last Man", "Mary Shelley", "A plague ends humanity in the late twenty-first century: the first modern apocalypse novel.", "一场瘟疫在二十一世纪末终结人类：第一部现代末日小说。", wiki="The Last Man"),
 F("foundations", 1870, "Twenty Thousand Leagues Under the Seas", "Jules Verne", "Captain Nemo's Nautilus: the extraordinary voyage as a showcase of engineering futures.", "尼摩船长的“鹦鹉螺号”：奇异旅程作为工程未来的展台。", wiki="Twenty Thousand Leagues Under the Seas", classic=True, year_ok=True),
 F("foundations", 1865, "From the Earth to the Moon", "Jules Verne", "A gun club fires a crewed projectile at the Moon, with calculations that impressed later rocket pioneers.", "一个大炮俱乐部向月球发射载人炮弹，其计算令后来的火箭先驱印象深刻。", wiki="From the Earth to the Moon", year_ok=True),
 F("foundations", 1895, "The Time Machine", "H. G. Wells", "A traveller to the year 802,701 finds class society evolved into two species.", "一位旅行者来到公元 802701 年，发现阶级社会已演化为两个物种。", classic=True, start=True),
 F("foundations", 1898, "The War of the Worlds", "H. G. Wells", "Martians invade England: colonial violence turned back on the colonisers.", "火星人入侵英格兰：殖民暴力反噬殖民者。", lenses=["decolonial"]),
 F("foundations", 1909, "The Machine Stops", "E. M. Forster", "Humans live alone in cells, connected by a global Machine they worship: an uncanny forecast of networked life.", "人类独居在小隔间里，由他们崇拜的全球“机器”相连：对网络生活惊人的预见。", classic=True),
 F("foundations", 1920, "R.U.R. (Rossum's Universal Robots)", "Karel Čapek", "The play that introduced the word 'robot', about manufactured workers who revolt.", "引入“机器人”一词的剧作：被制造出来的工人起来造反。", wiki="R.U.R.", classic=True, lenses=["ai"], also=["ai"]),
 F("foundations", 1930, "Last and First Men", "Olaf Stapledon", "A future history of eighteen human species over two billion years.", "一部跨越二十亿年、十八个人类物种的未来史。", also=["futures"]),
 F("foundations", 1902, "新中国未来记 (The Future of New China)", "梁启超 (Liang Qichao)", "A political novel looking back from 1962 at China's reform: an early Chinese image of the future.", "一部从 1962 年回望中国改革的政治小说：中国早期的未来图像。", wiki="The Future of New China", lenses=["chinese"], ol=False),
 F("foundations", 1932, "猫城记 (Cat Country)", "老舍 (Lao She)", "A satirical dystopia of a Martian cat civilisation, read as an allegory of 1930s China.", "一部讽刺性的反乌托邦：火星上的猫人文明，被读作对 1930 年代中国的寓言。", wiki="Cat Country", lenses=["chinese"]),
 F("foundations", 1908, "Red Star", "Alexander Bogdanov", "A Bolshevik travels to a communist Mars: the first Russian socialist utopia in SF.", "一位布尔什维克前往共产主义火星：俄国第一部科幻社会主义乌托邦。", wiki="Red Star (novel)", year_ok=True),
 # ---- golden age & New Wave
 F("golden", 1950, "I, Robot", "Isaac Asimov", "Stories built on the Three Laws of Robotics, the first ethics written for machines.", "建立在“机器人三定律”之上的故事：最早为机器写下的伦理。", wiki="I, Robot", classic=True, lenses=["ai"], also=["ai"]),
 F("golden", 1951, "Foundation", "Isaac Asimov", "Psychohistory predicts the fall of a galactic empire; a plan shortens the dark age.", "心理史学预言银河帝国的衰亡；一个计划缩短了黑暗时代。", wiki="Foundation (Asimov novel)", classic=True, concept=("psychohistory", "心理史学"), year_ok=True),
 F("golden", 1953, "Fahrenheit 451", "Ray Bradbury", "A fireman burns books in a society of wall-sized screens and earbuds.", "在墙幕电视与耳塞的社会里，一个消防员负责焚书。", classic=True, year_ok=True),
 F("golden", 1953, "Childhood's End", "Arthur C. Clarke", "Benevolent alien Overlords end war and usher humanity towards transcendence.", "仁慈的外星“霸主”终结战争，引领人类走向超越。"),
 F("golden", 1952, "The Space Merchants", "Frederik Pohl, C. M. Kornbluth", "A world run by advertising agencies: satire of consumer capitalism.", "一个由广告公司统治的世界：对消费资本主义的讽刺。", lenses=["business"]),
 F("golden", 1952, "Player Piano", "Kurt Vonnegut", "Automation makes most people useless in a managed America.", "在被管理的美国，自动化让大多数人变得无用。", wiki="Player Piano (novel)", lenses=["ai"]),
 F("golden", 1959, "Inter Ice Age 4", "Kōbō Abe", "A Japanese prediction machine forecasts a flooded future and humans engineered to live underwater.", "一台日本预言机预测到被淹没的未来，以及被改造成能在水下生活的人类。", lenses=["ecology"], also=["anticipation"]),
 F("golden", 1961, "Solaris", "Stanisław Lem", "A living ocean that cannot be understood: the limits of human cognition before the truly alien.", "一片无法被理解的活海洋：面对真正的异类，人类认知的极限。", wiki="Solaris (novel)", classic=True),
 F("golden", 1972, "Roadside Picnic", "Arkady Strugatsky, Boris Strugatsky", "Stalkers scavenge alien debris left in the Zone after a visitation.", "“潜行者”在“禁区”里搜寻外星来访后留下的物件。", classic=True, year_ok=True),
 F("golden", 1965, "Dune", "Frank Herbert", "Ecology, religion and empire on a desert planet: SF's great ecological epic.", "沙漠星球上的生态、宗教与帝国：科幻中伟大的生态史诗。", wiki="Dune (novel)", lenses=["ecology"]),
 F("golden", 1968, "Do Androids Dream of Electric Sheep?", "Philip K. Dick", "A bounty hunter retires androids in a dying, empathy-testing world.", "在一个垂死、以“共情测试”区分人与仿生人的世界里，赏金猎人追捕仿生人。", classic=True, lenses=["ai"]),
 F("golden", 1962, "The Man in the High Castle", "Philip K. Dick", "An alternate history in which the Axis won, containing a novel in which it lost.", "一部轴心国获胜的另类历史，书中又有一本轴心国战败的小说。"),
 F("golden", 1969, "The Left Hand of Darkness", "Ursula K. Le Guin", "An envoy on a planet of ambisexual people: a thought experiment about gender.", "一位使节来到居民雌雄同体的星球：关于性别的思想实验。", classic=True, lenses=["feminist"]),
 F("golden", 1974, "The Dispossessed", "Ursula K. Le Guin", "'An ambiguous utopia': an anarchist moon and a capitalist planet, seen by a physicist of time.", "“一个模棱两可的乌托邦”：无政府主义的卫星与资本主义的行星，由一位时间物理学家来看。", classic=True, also=["sftheory"]),
 F("golden", 1962, "The Drowned World", "J. G. Ballard", "Rising heat and water drown London, and its people regress into a dreaming, Triassic mind.", "升温与洪水淹没伦敦，人们退化进一种梦一般的三叠纪心灵。", lenses=["ecology"]),
 F("golden", 1968, "Stand on Zanzibar", "John Brunner", "An overpopulated 2010 told through ads, news and fragments, with remarkable accuracy.", "通过广告、新闻与碎片讲述一个人口过剩的 2010 年，准确得惊人。", classic=True),
 F("golden", 1975, "The Shockwave Rider", "John Brunner", "Inspired by Future Shock; imagined computer 'worms' and a networked society.", "受《未来的冲击》启发，想象了计算机“蠕虫”与网络社会。", also=["theory"]),
 F("golden", 1975, "Dhalgren", "Samuel R. Delany", "An unmoored city where time and identity come apart: SF as experimental literature.", "一座时间与身份都已松脱的城市：作为实验文学的科幻。"),
 F("golden", 1975, "The Female Man", "Joanna Russ", "Four women from parallel worlds, including the all-female Whileaway.", "来自平行世界的四个女人，其中包括全女性的 Whileaway。", lenses=["feminist"]),
 F("golden", 1976, "Woman on the Edge of Time", "Marge Piercy", "A woman in a psychiatric ward contacts an egalitarian, ecological 2137.", "一个被关在精神病院的女人，与平等、生态的 2137 年取得了联系。", lenses=["feminist", "ecology"]),
 F("golden", 1979, "Kindred", "Octavia E. Butler", "A Black woman is pulled back in time to a Maryland plantation.", "一位黑人女性被拉回过去，来到马里兰的种植园。", lenses=["black"]),
 F("golden", 1973, "日本沈没 (Japan Sinks)", "小松左京 (Sakyo Komatsu)", "Geological catastrophe sinks Japan: a disaster novel as national thought experiment.", "地质灾难使日本沉没：作为国家思想实验的灾难小说。", wiki="Japan Sinks", ol_title="Japan Sinks", id="komatsu-1973-japan-sinks"),
 # ---- cyberpunk & after
 F("cyberpunk", 1984, "Neuromancer", "William Gibson", "The novel that made 'cyberspace' and the console cowboy the image of the networked future.", "让“赛博空间”与控制台牛仔成为网络未来图像的小说。", classic=True, start=True, concept=("cyberspace", "赛博空间")),
 W("cyberpunk", "book", 1986, "Mirrorshades: The Cyberpunk Anthology", "Bruce Sterling (ed.)", "Arbor House", "", "The anthology and preface that defined cyberpunk as a movement.", "定义赛博朋克运动的选集与序言。", wiki="Mirrorshades"),
 F("cyberpunk", 1992, "Snow Crash", "Neal Stephenson", "A pizza-delivering hacker in the Metaverse, the word this novel coined.", "一个送披萨的黑客在“元宇宙”中穿行，这个词正是由本书创造。", classic=True, concept=("the Metaverse", "元宇宙")),
 F("cyberpunk", 1995, "The Diamond Age", "Neal Stephenson", "A nanotech world and an interactive primer that raises a girl.", "一个纳米技术世界，以及一本把女孩抚养长大的互动“启蒙读本”。", wiki="The Diamond Age", lenses=["ai"]),
 F("cyberpunk", 1987, "Consider Phlebas", "Iain M. Banks", "The first Culture novel: a post-scarcity civilisation run by benevolent AI Minds.", "第一部“文明”系列小说：由仁慈的 AI“心智”运行的后稀缺文明。", lenses=["ai"]),
 F("cyberpunk", 1994, "Permutation City", "Greg Egan", "Uploaded minds run as simulations and build a universe of their own.", "被上传的心智作为模拟运行，并建造了属于自己的宇宙。"),
 F("cyberpunk", 1992, "A Fire Upon the Deep", "Vernor Vinge", "Zones of thought and a superintelligent 'Blight' across the galaxy.", "银河中的“思维区域”与超级智能“枯萎”。", lenses=["ai"]),
 F("cyberpunk", 2002, "Stories of Your Life and Others", "Ted Chiang", "Chiang's first collection, including the story behind Arrival.", "Ted Chiang 的第一部小说集，包括电影《降临》的原著。", classic=True),
 F("cyberpunk", 2019, "Exhalation: Stories", "Ted Chiang", "Stories on free will, AI companions and memory, including 'The Lifecycle of Software Objects'.", "关于自由意志、AI 伴侣与记忆的故事集，收录《软件物体的生命周期》。", wiki="Exhalation: Stories", lenses=["ai"], year_ok=True),
 F("cyberpunk", 2005, "Accelerando", "Charles Stross", "Three generations through the technological singularity.", "三代人穿越技术奇点。", lenses=["ai"], year_ok=True),
 F("cyberpunk", 2006, "Blindsight", "Peter Watts", "First contact with intelligence that is not conscious.", "与“没有意识的智能”的第一次接触。", wiki="Blindsight (Watts novel)", lenses=["ai"]),
 F("cyberpunk", 2013, "Ancillary Justice", "Ann Leckie", "A starship AI reduced to a single human body seeks revenge.", "被缩减到单个人类身体中的星舰 AI 寻求复仇。", lenses=["ai", "feminist"]),
 F("cyberpunk", 2021, "Klara and the Sun", "Kazuo Ishiguro", "An 'Artificial Friend' observes the family she is bought to serve.", "一个“人工朋友”观察她被买来服务的那个家庭。", lenses=["ai"], year_ok=True),
 F("cyberpunk", 2008, "Little Brother", "Cory Doctorow", "Teenagers resist a surveillance state after a terrorist attack on San Francisco.", "旧金山遭恐袭后，青少年对抗监控国家。", wiki="Little Brother (Doctorow novel)"),
 # ---- climate & solarpunk
 F("climate", 2020, "The Ministry for the Future", "Kim Stanley Robinson", "A UN agency for future generations, a deadly heatwave and the policies of the following decades.", "一个代表子孙后代的联合国机构、一场致命热浪，以及此后几十年的政策。", classic=True, start=True, lenses=["ecology", "policy"]),
 F("climate", 1992, "Red Mars", "Kim Stanley Robinson", "The first book of the Mars trilogy: terraforming as politics.", "火星三部曲第一部：作为政治的地球化改造。", wiki="Mars trilogy", lenses=["ecology"]),
 F("climate", 2017, "New York 2140", "Kim Stanley Robinson", "A half-drowned Manhattan where finance and flooding meet.", "半淹没的曼哈顿，金融与洪水在此相遇。", lenses=["ecology", "city"]),
 F("climate", 1993, "Parable of the Sower", "Octavia E. Butler", "A young woman founds a new faith, Earthseed, amid climate and social collapse in the 2020s.", "在 2020 年代的气候与社会崩溃中，一位年轻女性创立了新的信仰“地之种”。", classic=True, lenses=["black", "ecology"], wiki="Parable of the Sower (novel)"),
 F("climate", 2009, "The Windup Girl", "Paolo Bacigalupi", "A post-oil Bangkok of calorie companies and gene-hacked crops.", "后石油时代的曼谷：卡路里公司与基因改造作物。", lenses=["ecology"]),
 F("climate", 2003, "Oryx and Crake", "Margaret Atwood", "Corporate biotech ends humanity and leaves engineered 'Crakers'.", "企业生物技术终结人类，留下被设计出来的“秧鸡人”。", lenses=["ecology"]),
 F("climate", 2014, "Annihilation", "Jeff VanderMeer", "Area X, a zone where nature rewrites everything that enters.", "X 区域：一片会改写一切进入者的自然。", wiki="Annihilation (VanderMeer novel)", lenses=["ecology"]),
 F("climate", 2021, "A Psalm for the Wild-Built", "Becky Chambers", "A tea monk and a robot in a world where robots walked away to live in the wild.", "一位茶僧与一个机器人，在机器人离开人类、去野外生活的世界里相遇。", lenses=["ecology", "ai"], also=["futurisms"]),
 F("climate", 1985, "Always Coming Home", "Ursula K. Le Guin", "An ethnography of the Kesh, a people who 'might be going to have lived' in a future California.", "对克什人的民族志：一个“可能将会曾经生活在”未来加州的民族。", lenses=["ecology", "indigenous"]),
 F("climate", 1972, "The Sheep Look Up", "John Brunner", "An America poisoned by pollution, a pioneering ecological dystopia.", "被污染毒害的美国：一部开创性的生态反乌托邦。", lenses=["ecology"]),
 # ---- Chinese & global
 F("global", 2008, "三体 (The Three-Body Problem)", "刘慈欣 (Liu Cixin)", "Contact with the Trisolarans begins during the Cultural Revolution; the first Asian novel to win the Hugo (2015).", "与三体文明的接触始于文化大革命；首部获得雨果奖（2015）的亚洲长篇小说。",
   wiki="The Three-Body Problem (novel)", ol_title="The Three-Body Problem", classic=True, start=True, lenses=["chinese"], concept=("dark forest", "黑暗森林"), year_ok=True),
 F("global", 2000, "流浪地球 (The Wandering Earth)", "刘慈欣 (Liu Cixin)", "Humanity moves the whole Earth out of the solar system with giant engines.", "人类用巨大的发动机推动整个地球离开太阳系。", wiki="The Wandering Earth (novella)", lenses=["chinese"], ol=False),
 F("global", 2014, "北京折叠 (Folding Beijing)", "郝景芳 (Hao Jingfang)", "A city that folds into three spaces for three classes on a 48-hour cycle; Hugo Award 2016.", "一座城市按 48 小时周期折叠成三个空间，分给三个阶层；2016 年雨果奖。", wiki="Folding Beijing", lenses=["chinese", "city"], ol=False),
 F("global", 2013, "荒潮 (Waste Tide)", "陈楸帆 (Chen Qiufan)", "E-waste workers on Silicon Isle and a 'waste girl' turned cyborg.", "硅屿上的电子垃圾工人，以及一个变成赛博格的“垃圾女孩”。", wiki="Waste Tide", ol_title="Waste Tide", lenses=["chinese", "ecology"], year_ok=True),
 W("global", "book", 2021, "AI 2041: Ten Visions for Our Future", "Kai-Fu Lee, Chen Qiufan", "Currency", "", "Ten stories by Chen Qiufan paired with Kai-Fu Lee's analyses of AI technologies twenty years out.", "陈楸帆的十个故事，配以李开复对二十年后 AI 技术的分析。", also=["ai", "practice"], lenses=["ai", "chinese"]),
 F("global", 2011, "The Paper Menagerie", "Ken Liu", "Origami animals folded by a Chinese mother come alive; the first work to win the Hugo, Nebula and World Fantasy awards.", "一位中国母亲折的纸动物活了起来；第一部同时获得雨果、星云与世界奇幻奖的作品。", wiki="The Paper Menagerie", lenses=["chinese"], ol=False),
 W("global", "book", 2016, "Invisible Planets: Contemporary Chinese Science Fiction in Translation", "Ken Liu (ed. and tr.)", "Tor Books", "", "The anthology that introduced contemporary Chinese SF to English readers.", "向英语读者介绍中国当代科幻的选集。", lenses=["chinese"], id="liu-2016-invisible-planets"),
 F("global", 2015, "Binti", "Nnedi Okorafor", "A Himba girl leaves Earth for a galactic university.", "一位辛巴族女孩离开地球，前往银河大学。", wiki="Binti (novella)", year_ok=True, lenses=["black"], also=["futurisms"]),
 F("global", 2016, "Rosewater", "Tade Thompson", "An alien biodome in Nigeria and the 'sensitives' who can read minds.", "尼日利亚的一座外星生物穹顶，以及能读心的“感知者”。", wiki="Rosewater (novel)", lenses=["black"]),
 F("global", 2010, "Zoo City", "Lauren Beukes", "In Johannesburg, criminals are bonded to animal familiars.", "在约翰内斯堡，罪犯与动物“魔宠”绑定在一起。", wiki="Zoo City", lenses=["black", "city"]),
 F("global", 2008, "ハーモニー (Harmony)", "伊藤計劃 (Project Itoh)", "A medical utopia of total health surveillance and the end of consciousness.", "一个全面健康监控的医疗乌托邦，以及意识的终结。", person="Project Itoh", ol_title="Harmony", id="itoh-2008-harmony", wiki="Project Itoh"),
 F("global", 2017, "The Marrow Thieves", "Cherie Dimaline", "Indigenous people are hunted for their bone marrow, which holds the ability to dream.", "原住民因骨髓中保存着做梦的能力而遭到猎捕。", lenses=["indigenous"], also=["futurisms"]),
 F("global", 2018, "Trail of Lightning", "Rebecca Roanhorse", "A monster hunter in Dinétah after a climate apocalypse.", "气候末日之后，迪内塔（纳瓦霍）土地上的怪物猎人。", lenses=["indigenous"]),
]
