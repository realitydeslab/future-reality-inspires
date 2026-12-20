import _w
from _w import W

_w.FIELD = "screen"


def M(sub, year, title, director, en, zh, wiki, yt=None, **kw):
    return W(sub, kw.pop("kind", "film"), year, title, director, kw.pop("venue", ""), kw.pop("url", ""), en, zh, wiki=wiki, yt=yt, **kw)


WORKS = [
 # ---- classic cinema
 M("classic", 1902, "A Trip to the Moon (Le Voyage dans la Lune)", "Georges Méliès", "The first science fiction film: a shell fired at the Moon's eye.", "第一部科幻电影：一枚炮弹击中月亮的眼睛。", "A Trip to the Moon", classic=True, commons=True),
 M("classic", 1927, "Metropolis", "Fritz Lang", "A vertical city of masters and workers and the robot Maria: the century's template of the future city.", "主人与工人分居上下的垂直城市，以及机器人玛丽亚：二十世纪“未来城市”的模板。", "Metropolis (1927 film)", classic=True, start=True, lenses=["city", "ai"]),
 M("classic", 1936, "Things to Come", "William Cameron Menzies (written by H. G. Wells)", "Wells's future history on film: war, plague and a technocratic utopia launching to the Moon.", "Wells 的未来史被拍成电影：战争、瘟疫，以及向月球发射的技术官僚乌托邦。", "Things to Come", lenses=["city"]),
 M("classic", 1951, "The Day the Earth Stood Still", "Robert Wise", "An alien envoy and his robot warn Earth about nuclear weapons.", "一位外星使者和他的机器人警告地球人不要使用核武器。", "The Day the Earth Stood Still"),
 M("classic", 1962, "La Jetée", "Chris Marker", "A time-travel story told almost entirely in still photographs.", "一个几乎完全用静止照片讲述的时间旅行故事。", "La Jetée", classic=True),
 M("classic", 1965, "Alphaville", "Jean-Luc Godard", "A city ruled by the computer Alpha 60, shot in 1960s Paris without sets.", "一座由电脑 Alpha 60 统治的城市，在 1960 年代的巴黎实景拍摄，没有布景。", "Alphaville (film)", lenses=["ai"]),
 M("classic", 1968, "2001: A Space Odyssey", "Stanley Kubrick", "From bone tool to HAL 9000 and the Star Child: a future designed with NASA advisers and real companies.", "从骨头工具到 HAL 9000 与星童：一个与 NASA 顾问和真实企业共同设计的未来。", "2001: A Space Odyssey (film)", "2001: A SPACE ODYSSEY Trailer|Warner Bros", classic=True, start=True, lenses=["ai"]),
 M("classic", 1972, "Solaris", "Andrei Tarkovsky", "Tarkovsky's adaptation of Lem: the ocean returns the dead to the scientists who orbit it.", "Tarkovsky 改编自 Lem：海洋把死者送回绕它运行的科学家身边。", "Solaris (1972 film)"),
 M("classic", 1979, "Stalker", "Andrei Tarkovsky", "Three men cross the Zone to reach a room that grants wishes.", "三个人穿越“禁区”，去寻找一间能实现愿望的房间。", "Stalker (1979 film)", classic=True),
 M("classic", 1979, "Alien", "Ridley Scott", "The 'used future' of a working-class spaceship and H. R. Giger's creature.", "工人阶级飞船的“用旧了的未来”，以及 H. R. Giger 设计的异形。", "Alien (film)", None),
 M("classic", 1982, "Blade Runner", "Ridley Scott", "Rain-soaked Los Angeles 2019 and replicants who want more life: the look of cyberpunk.", "雨中的 2019 年洛杉矶，以及想要更多生命的复制人：赛博朋克的样貌。", "Blade Runner", "Blade Runner 1982 trailer|Warner Bros", classic=True, start=True, lenses=["city", "ai"]),
 M("classic", 1985, "Brazil", "Terry Gilliam", "A retro-futurist bureaucracy of ducts and forms.", "一个由管道与表格构成的复古未来官僚体制。", "Brazil (1985 film)"),
 M("classic", 1984, "The Terminator", "James Cameron", "Skynet's killer robot sent back in time: the popular image of hostile AI.", "天网派回过去的杀手机器人：大众心目中敌对 AI 的形象。", "The Terminator", lenses=["ai"]),
 M("classic", 1973, "World on a Wire (Welt am Draht)", "Rainer Werner Fassbinder", "A two-part TV film about a simulated world inside a computer, decades before The Matrix.", "一部两集电视电影：讲述电脑中的模拟世界，比《黑客帝国》早了几十年。", "World on a Wire"),
 # ---- cyberpunk, anime, simulation
 M("cyber", 1988, "Akira", "Katsuhiro Otomo", "Neo-Tokyo 2019, psychic power and the city's collapse; an anime milestone.", "2019 年的新东京、超能力与城市的崩塌：动画的里程碑。", "Akira (1988 film)", classic=True, lenses=["city"]),
 M("cyber", 1995, "Ghost in the Shell", "Mamoru Oshii", "A cyborg agent hunts the Puppet Master, an AI born in the net.", "一位赛博格特工追捕诞生于网络的 AI“傀儡师”。", "Ghost in the Shell (1995 film)", classic=True, lenses=["ai"]),
 M("cyber", 1982, "Tron", "Steven Lisberger", "A programmer is digitised into the computer: an early image of cyberspace.", "一位程序员被数字化进入电脑：赛博空间的早期图像。", "Tron"),
 M("cyber", 1999, "The Matrix", "The Wachowskis", "Reality as a simulation run by machines; 'red pill' entered the language.", "现实是机器运行的模拟；“红色药丸”进入了日常语言。", "The Matrix", "The Matrix 1999 trailer|Warner Bros", classic=True),
 M("cyber", 1998, "Serial Experiments Lain", "Ryūtarō Nakamura (director), Chiaki J. Konaka (writer)", "A girl dissolves into the Wired: an anime about networked identity.", "一个女孩消融进“Wired”网络：一部关于网络身份的动画。", "Serial Experiments Lain", kind="film"),
 M("cyber", 1998, "The Truman Show", "Peter Weir", "A man discovers his whole life is a staged TV world.", "一个人发现自己的一生都是被布置好的电视世界。", "The Truman Show"),
 M("cyber", 2006, "Paprika", "Satoshi Kon", "A device lets therapists enter dreams, until dreams leak into reality.", "一台设备让治疗师进入梦境，直到梦境渗入现实。", "Paprika (2006 film)"),
 # ---- near futures & AI
 M("near", 1997, "Gattaca", "Andrew Niccol", "A genetically ranked society and a man who fakes his genome.", "一个按基因分级的社会，以及一个伪造自己基因组的人。", "Gattaca"),
 M("near", 2002, "Minority Report", "Steven Spielberg", "Precrime, gestural interfaces and personalised ads, designed with a futurist think tank.", "犯罪预防、手势界面与个性化广告，与未来学者智库共同设计。", "Minority Report (film)", classic=True, start=True, also=["designfiction"], lenses=["policy"]),
 M("near", 2006, "Children of Men", "Alfonso Cuarón", "Britain in 2027, after two decades of human infertility; a near future built from the present.", "人类不育二十年后的 2027 年英国：一个由当下构建出来的近未来。", "Children of Men"),
 M("near", 2008, "WALL-E", "Andrew Stanton (Pixar)", "A trash-compacting robot on an abandoned Earth; humans live as passengers of a cruise ship.", "被遗弃的地球上一台压缩垃圾的机器人；人类成了一艘游轮上的乘客。", "WALL-E", lenses=["ecology", "ai"]),
 M("near", 2008, "Sleep Dealer", "Alex Rivera", "Mexican workers plug into the US via remote-labour 'nodes': a Latinx future of globalised work.", "墨西哥工人通过远程劳动“节点”接入美国：全球化劳动的拉丁裔未来。", "Sleep Dealer", also=["futurisms"], lenses=["decolonial"]),
 M("near", 2009, "Pumzi", "Wanuri Kahiu", "A Kenyan short film about a seed and a scientist in a post-water-war Africa.", "一部肯尼亚短片：水战争之后的非洲，一颗种子和一位科学家。", "Pumzi", also=["futurisms"], lenses=["black", "ecology"]),
 M("near", 2011, "Black Mirror", "Charlie Brooker", "An anthology series of near-future technologies turned against their users.", "一部选集剧：近未来技术反过来对付它们的使用者。", "Black Mirror", classic=True, kind="film", lenses=["ai"]),
 M("near", 2013, "Her", "Spike Jonze", "A man falls in love with his operating system: a soft, warm near future without screens.", "一个男人爱上他的操作系统：一个柔和、温暖、几乎没有屏幕的近未来。", "Her (2013 film)", classic=True, start=True, lenses=["ai"]),
 M("near", 2014, "Ex Machina", "Alex Garland", "A Turing test that becomes a test of the tester.", "一场图灵测试变成了对测试者的测试。", "Ex Machina (film)", lenses=["ai"]),
 M("near", 2016, "Arrival", "Denis Villeneuve", "Learning an alien language changes how the linguist experiences time.", "学习一种外星语言，改变了语言学家对时间的体验。", "Arrival (film)", classic=True),
 M("near", 2017, "Blade Runner 2049", "Denis Villeneuve", "Thirty years later: a replicant blade runner and his holographic companion.", "三十年后：一个复制人银翼杀手和他的全息伴侣。", "Blade Runner 2049", lenses=["ai"]),
 M("near", 2018, "Black Panther", "Ryan Coogler", "Wakanda, an African nation never colonised: Afrofuturism in a blockbuster.", "从未被殖民的非洲国家瓦坎达：大片中的非洲未来主义。", "Black Panther (film)", also=["futurisms"], lenses=["black"], classic=True),
 M("near", 2019, "The Wandering Earth", "Frant Gwo", "China's first big-budget SF film, from Liu Cixin's novella.", "中国第一部大制作科幻电影，改编自刘慈欣的中篇小说。", "The Wandering Earth", lenses=["chinese"]),
 M("near", 2021, "Neptune Frost", "Saul Williams, Anisia Uzeyman", "An Afrofuturist musical about coltan miners and a hacker collective in Burundi.", "一部非洲未来主义音乐片：布隆迪的钶钽铁矿工人与黑客集体。", "Neptune Frost", lenses=["black"]),
 M("near", 2021, "After Yang", "Kogonada", "A family mourns their broken android son and finds his memories.", "一家人哀悼坏掉的仿生人儿子，并发现了他的记忆。", "After Yang", lenses=["ai"]),
 M("near", 2019, "Years and Years", "Russell T Davies", "A Manchester family through fifteen years of near-future British politics.", "一个曼彻斯特家庭穿越十五年的近未来英国政治。", "Years and Years (TV series)", lenses=["policy"]),
 # ---- designing screen futures
 W("design", "book", 2012, "Make It So: Interaction Design Lessons from Science Fiction", "Nathan Shedroff, Christopher Noessel", "Rosenfeld Media", "https://rosenfeldmedia.com/books/make-it-so/",
   "What interaction designers can learn from the interfaces of SF films and TV.", "交互设计师能从科幻影视的界面中学到什么。", classic=True, also=["designfiction"]),
 W("design", "book", 2011, "Lab Coats in Hollywood: Science, Scientists, and Cinema", "David A. Kirby", "MIT Press", "",
   "How science consultants shape films and how films shape science.", "科学顾问如何塑造电影，电影又如何塑造科学。"),
 W("design", "artefact", 1999, "Minority Report think tank", "Alex McDowell, Steven Spielberg, with Peter Schwartz, Stewart Brand, Jaron Lanier et al.", "DreamWorks / 20th Century Fox", "",
   "A three-day summit of futurists convened to design the world of 2054 before the film was shot.", "开拍之前召集未来学者开了三天会，设计 2054 年的世界。", wiki="Minority Report (film)", also=["designfiction", "experiential"], year_ok=True),
 W("design", "video", 2010, "John Underkoffler: Pointing to the future of UI", "John Underkoffler", "TED", "https://www.ted.com/talks/john_underkoffler_pointing_to_the_future_of_ui",
   "The scientific adviser of Minority Report demonstrates g-speak, the real interface built from the film's.", "《少数派报告》的科学顾问演示 g-speak：根据电影界面做出来的真实界面。", yt="John Underkoffler Pointing to the future of UI TED|TED"),
 W("design", "paper", 2015, "Gravitational lensing by spinning black holes in astrophysics, and in the movie Interstellar", "Oliver James, Eugénie von Tunzelmann, Paul Franklin, Kip S. Thorne", "Classical and Quantum Gravity 32", "",
   "The visual-effects code built for Interstellar's black hole produced a peer-reviewed physics paper.", "为《星际穿越》黑洞制作的视觉特效代码，产出了一篇同行评审的物理论文。",
   doi="10.1088/0264-9381/32/6/065001", lenses=[]),
 W("design", "book", 1979, "Sentinel", "Syd Mead", "Dragon's Dream", "",
   "The 'visual futurist' of Blade Runner and Tron, whose industrial-design renderings defined how futures look.", "《银翼杀手》与《电子世界争霸战》的“视觉未来主义者”，他的工业设计效果图定义了未来的样子。", person="Syd Mead", year_ok=True),
 W("design", "project", 2001, "Sci-fi interfaces", "Christopher Noessel", "scifiinterfaces.com", "https://scifiinterfaces.com/",
   "A long-running blog that reviews the interfaces of SF films as if they were real products.", "一个长期运营的博客，把科幻电影中的界面当作真实产品来评测。", year_ok=True),
 W("design", "project", 2010, "Territory Studio", "Territory Studio", "Territory Studio", "https://territorystudio.com/",
   "Studio behind the screen graphics of Blade Runner 2049, The Martian and Ex Machina.", "为《银翼杀手 2049》《火星救援》《机械姬》制作屏幕图形的工作室。"),
 # ---- games, music & media
 W("media", "game", 2000, "Deus Ex", "Warren Spector (Ion Storm)", "Eidos Interactive", "", "A cyberpunk conspiracy game of augmentation, surveillance and AI governance.", "一款关于人体增强、监控与 AI 治理的赛博朋克阴谋游戏。", wiki="Deus Ex (video game)", lenses=["play", "ai"]),
 W("media", "game", 2018, "Detroit: Become Human", "David Cage (Quantic Dream)", "Sony Interactive Entertainment", "", "Androids in 2038 Detroit gain awareness; players choose their path to rights.", "2038 年底特律的仿生人觉醒；玩家为它们选择通往权利的道路。", wiki="Detroit: Become Human", lenses=["play", "ai"]),
 W("media", "game", 2020, "Cyberpunk 2077", "CD Projekt Red", "CD Projekt", "", "An open-world Night City adapted from Mike Pondsmith's tabletop game.", "改编自 Mike Pondsmith 桌游的开放世界“夜之城”。", wiki="Cyberpunk 2077", lenses=["play", "city"]),
 W("media", "music", 1978, "The Man-Machine", "Kraftwerk", "Kling Klang / EMI", "", "Kraftwerk's album of robots, metropolis and the human as machine.", "Kraftwerk 关于机器人、大都市与“人即机器”的专辑。", wiki="The Man-Machine", also=["futurisms"]),
 W("media", "film", 1974, "Space Is the Place", "John Coney, starring Sun Ra", "North American Star System", "", "Sun Ra proposes to transport Black Americans to a new planet through music.", "Sun Ra 提议用音乐把美国黑人运往一颗新的星球。", wiki="Space Is the Place", also=["futurisms"], lenses=["black"], classic=True),
 W("media", "music", 1999, "All Is Full of Love", "Björk, directed by Chris Cunningham", "One Little Indian", "", "Two robots in love, assembled by machines: the music video as tender machine future.", "两个相爱的机器人被机器组装：音乐录影带里温柔的机器未来。", wiki="All Is Full of Love", yt="Björk All Is Full of Love|björk", lenses=["ai"]),
 W("media", "music", 2018, "Dirty Computer", "Janelle Monáe", "Wondaland / Bad Boy / Atlantic", "", "An 'emotion picture' and album about memory-erasing authorities and queer Black freedom.", "一部“情感电影”与专辑：关于抹除记忆的当局与酷儿黑人的自由。", wiki="Dirty Computer", lenses=["black", "feminist"], also=["futurisms"]),
]
