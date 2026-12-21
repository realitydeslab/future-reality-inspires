"""Speculative & Critical Design (speculative). This file holds the sub-fields: precursors, critical, rca. (after, theory, critique are in speculative2.py.)
See plan/worker-spec-2026-12-18.md and data/src/_w.py."""
import _w
from _w import C, E, M, O, P, W, X

_w.FIELD = "speculative"

WORKS = [
 # ───── precursors: Visionary & radical design (before 1990)  (migrated from v1: 8)
 W("precursors", "project", 1964, "Walking City", "Ron Herron (Archigram)", "Archigram", "https://www.centrepompidou.fr/en/ressources/oeuvre/c5z5bG", "Giant mobile buildings that walk to wherever they are needed: Archigram's emblem of a nomadic future city.", "会行走、去往任何需要之处的巨型建筑：Archigram 游牧式未来城市的象征。",
   id="herron-1964-walking-city", modes=['imagining'], lenses=['city'], classic=True, expect="Walking City"),
 W("precursors", "project", 1969, "The Continuous Monument: An Architectural Model for Total Urbanization", "Superstudio", "Superstudio", "https://www.centrepompidou.fr/en/ressources/oeuvre/cdLpp6", "A single endless grid wrapping the planet: a dystopian critique of rational planning that looks like a utopia.", "一道包裹整个星球的无尽网格：看似乌托邦、实为对理性规划的反乌托邦批判。",
   id="superstudio-1969-continuous-monument-architectural-model", lenses=['city'], start=True, classic=True, expect="Pompidou"),
 W("precursors", "project", 1969, "No-Stop City", "Archizoom Associati", "Archizoom", "https://www.centrepompidou.fr/en/ressources/oeuvre/cGb5Gp", "An endless, interior, air-conditioned city: capitalism's logic pushed to its limit as an image.", "一座无尽、全室内、有空调的城市：把资本主义逻辑推到极限的图像。",
   id="archizoom-1969-no-stop-city", lenses=['city'], wiki="Archizoom Associati", year_ok=True, expect="No-Stop City"),
 W("precursors", "exhibition", 1972, "Italy: The New Domestic Landscape", "Emilio Ambasz (curator)", "Museum of Modern Art, New York", "https://www.moma.org/calendar/exhibitions/1783", "The MoMA show of Italian radical and counter-design, with environments that proposed other ways of living.", "MoMA 的意大利激进设计与反设计展，用一系列“环境”提出别样的生活方式。",
   id="ambasz-1972-italy-new-domestic-landscape", year_ok=True),
 W("precursors", "project", 1959, "New Babylon", "Constant Nieuwenhuys", "Kunstmuseum Den Haag", "https://www.centrepompidou.fr/en/ressources/oeuvre/cL9X6pj", "A situationist city for a future of automation and play, drawn and modelled for nearly twenty years.", "为自动化与游戏的未来设计的情境主义城市，被绘制与建模了近二十年。",
   id="nieuwenhuys-1959-new-babylon", lenses=['city', 'play'], expect="Pompidou"),
 W("precursors", "project", 1961, "Fun Palace", "Cedric Price, Joan Littlewood", "Canadian Centre for Architecture", "https://www.cca.qc.ca/en/articles/issues/2/what-the-future-looked-like/32737/1964-fun-palace", "An unbuilt, reconfigurable 'laboratory of fun' that anticipated cybernetic, responsive architecture.", "一座未建成、可重构的“欢乐实验室”，预示了控制论式的响应建筑。",
   id="price-1961-fun-palace", lenses=['city', 'play']),
 W("precursors", "book", 1971, "Design for the Real World: Human Ecology and Social Change", "Victor Papanek", "Pantheon", "", "Papanek's attack on design as consumerism, and his call for design responsible to people and planet.", "Papanek 抨击作为消费主义帮凶的设计，呼吁对人与地球负责的设计。",
   id="papanek-1971-design-real-world-human", lenses=['ecology'], classic=True),
 W("precursors", "book", 1969, "Operating Manual for Spaceship Earth", "R. Buckminster Fuller", "Southern Illinois University Press", "", "Fuller's comprehensive design science: Earth as a spaceship whose crew must learn to run it.", "Fuller 的综合设计科学：地球是一艘飞船，船员必须学会驾驶它。",
   id="fuller-1969-operating-manual-spaceship-earth", also=['futurisms'], lenses=['ecology'], concept=('Spaceship Earth', '地球飞船')),
 # ───── critical: Critical design (1990–2004)  (migrated from v1: 2)
 W("critical", "artefact", 2001, "The Placebo Project", "Anthony Dunne, Fiona Raby", "Dunne & Raby", "https://web.archive.org/web/2020/http://dunneandraby.co.uk/content/projects/70/0", "Eight objects lent to people's homes for weeks to draw out their fears and fantasies about the electromagnetic fields around them.", "八件被借到人们家中的物件，用来探索他们对电磁场的恐惧与幻想。",
   id="dunne-2001-placebo-project", modes=['enacting'], img=[{"url": "https://web.archive.org/web/20260512112542im_/https://dunneandraby.co.uk/img/projects/large/loft.jpg", "kind": "photo", "credit": "© Dunne & Raby", "licence": "© Dunne & Raby, from the project page (archived)", "source": "https://web.archive.org/web/2020/http://dunneandraby.co.uk/content/projects/70/0"}]),
 W("critical", "artefact", 2001, "Audio Tooth Implant", "James Auger, Jimmy Loizeau", "Auger-Loizeau", "http://www.auger-loizeau.com/projects/toothimplant", "A fictional phone implanted in a molar, so convincing it was reported as real news.", "一颗植入臼齿的虚构手机，逼真到被当作真实新闻报道。",
   id="auger-2001-audio-tooth-implant", classic=True),

 # src: V&A O63805 (Faraday chair, 1995, Dunne & Raby); dunneandraby.co.uk project 67 (Hertzian Tales, 1994-97)
 W("critical", "artefact", 1995, "Faraday Chair", "Anthony Dunne, Fiona Raby", "Hertzian Tales; V&A collection", "https://collections.vam.ac.uk/item/O63805/",
   "A sealed glass box to lie in, a refuge from the electromagnetic radiation leaking out of electronic products: the emblem of Hertzian Tales.",
   "一个可以躺进去的密封玻璃箱，用来躲避电子产品外泄的电磁辐射：Hertzian Tales 的标志性物件。", classic=True, start=True, img=[{"url": "https://framemark.vam.ac.uk/collections/2006AX5817/full/!800,/0/default.jpg", "kind": "photo", "credit": "© Victoria and Albert Museum, London", "licence": "© Victoria and Albert Museum, London, from the collection page", "source": "https://collections.vam.ac.uk/item/O63805/"}]),
 # src: V&A O79195 and series (1998, Dunne & Raby with Michael Anastassiades); dunneandraby.co.uk project 74 (1994-98)
 W("critical", "project", 1998, "Weeds, Aliens and Other Stories", "Anthony Dunne, Fiona Raby, Michael Anastassiades", "Dunne & Raby; V&A collection", "https://collections.vam.ac.uk/item/O79195/",
   "Psychological furniture for home and garden, such as a horn for talking to neglected plants, made for the needs ordinary furniture ignores.",
   "为家与花园设计的“心理家具”，例如对被冷落的植物说话的号角，回应普通家具忽视的需要。", lenses=["ecology"], img=[{"url": "https://framemark.vam.ac.uk/collections/2025PD8549/full/!800,/0/default.jpg", "kind": "photo", "credit": "© Victoria and Albert Museum, London", "licence": "© Victoria and Albert Museum, London, from the collection page", "source": "https://collections.vam.ac.uk/item/O79195/"}]),
 # src: dunneandraby.co.uk project 403 (BioLand, 2002/03)
 W("critical", "project", 2002, "BioLand", "Anthony Dunne, Fiona Raby", "Dunne & Raby", "https://web.archive.org/web/2020/http://dunneandraby.co.uk/content/projects/403/0",
   "A department store, laboratory and clinic for all the birth, death and love needs of a genetically modified world: critical design applied to bioethics.",
   "集百货店、实验室与诊所于一体，满足转基因世界里关于出生、死亡与爱的一切需要：把批判设计用于生命伦理。",
   lenses=["bio"], img=[{"url": "https://web.archive.org/web/20141111094512im_/http://www.dunneandraby.co.uk/img/projects/large/bl4.jpg", "kind": "photo", "credit": "© Dunne & Raby", "licence": "© Dunne & Raby, from the project page (archived)", "source": "https://web.archive.org/web/2020/http://dunneandraby.co.uk/content/projects/403/0"}]),
 # src: dunneandraby.co.uk project 68 (Is This Your Future?, Energy Gallery, Science Museum, 2004)
 W("critical", "exhibition", 2004, "Is This Your Future?", "Anthony Dunne, Fiona Raby", "Energy Gallery, Science Museum, London", "https://web.archive.org/web/2020/http://dunneandraby.co.uk/content/projects/68/0",
   "Hydrogen, poo and blood-meat energy futures told through children's objects, commissioned by the Science Museum to start debate about energy.",
   "以儿童用品讲述氢能、粪便能与血肉能源的未来，受伦敦科学博物馆委托，引发关于能源的讨论。",
   lenses=["ecology"], img=[{"url": "https://web.archive.org/web/20191007184251im_/http://dunneandraby.co.uk/img/projects/large/0meat_portrait_400a.jpg", "kind": "photo", "credit": "© Dunne & Raby", "licence": "© Dunne & Raby, from the project page (archived)", "source": "https://web.archive.org/web/2020/http://dunneandraby.co.uk/content/projects/68/0"}]),
 # src: dunneandraby.co.uk project 71 (Designs for Fragile Personalities in Anxious Times, 2004/05, with Michael Anastassiades)
 W("critical", "project", 2004, "Designs for Fragile Personalities in Anxious Times", "Anthony Dunne, Fiona Raby, Michael Anastassiades", "Dunne & Raby", "https://web.archive.org/web/2020/http://dunneandraby.co.uk/content/projects/71/0",
   "Huggable atomic mushrooms and hideaway furniture for people afraid of nuclear war, alien abduction and each other: products for complex, anxious users.",
   "给害怕核战、外星人绑架和彼此的人准备的可拥抱原子蘑菇与藏身家具：为复杂而焦虑的人设计的产品。",
   classic=True, img=[{"url": "https://web.archive.org/web/20250122104102im_/https://dunneandraby.co.uk/img/projects/large/huggablemushroom.jpg", "kind": "photo", "credit": "© Dunne & Raby", "licence": "© Dunne & Raby, from the project page (archived)", "source": "https://web.archive.org/web/2020/http://dunneandraby.co.uk/content/projects/71/0"}]),
 # ───── rca: The Design Interactions generation (2005–2015)  (migrated from v1: 8)
 W("rca", "artefact", 2007, "Technological Dreams Series: No.1, Robots", "Anthony Dunne, Fiona Raby", "Dunne & Raby", "https://web.archive.org/web/2020/http://dunneandraby.co.uk/content/projects/10/0", "Four robots that are not tools but companions with needs and neuroses, prompting debate about how we will live with machines.", "四个不是工具、而是有需求和神经质的伴侣机器人，引发关于人与机器如何共处的讨论。",
   id="dunne-2007-technological-dreams-series-no", lenses=['ai'], classic=True, img=[{"url": "https://web.archive.org/web/20131111054407im_/http://www.dunneandraby.co.uk/img/projects/large/robotallgirlcopy.jpg", "kind": "photo", "credit": "© Dunne & Raby", "licence": "© Dunne & Raby, from the project page (archived)", "source": "https://web.archive.org/web/2020/http://dunneandraby.co.uk/content/projects/10/0"}]),
 W("rca", "artefact", 2009, "Designs for an Overpopulated Planet: Foragers", "Anthony Dunne, Fiona Raby", "Dunne & Raby", "https://web.archive.org/web/2020/http://dunneandraby.co.uk/content/projects/510/0", "Devices for a future in which people use synthetic biology to digest non-human food.", "一组设备：在未来，人们借助合成生物学去消化非人类的食物。",
   id="dunne-2009-designs-overpopulated-planet-foragers", lenses=['ecology'], img=[{"url": "https://web.archive.org/web/20191007184515im_/http://dunneandraby.co.uk/img/projects/large/2ladies-0.jpg", "kind": "photo", "credit": "© Dunne & Raby", "licence": "© Dunne & Raby, from the project page (archived)", "source": "https://web.archive.org/web/2020/http://dunneandraby.co.uk/content/projects/510/0"}]),
 W("rca", "project", 2013, "United Micro Kingdoms: A Design Fiction", "Anthony Dunne, Fiona Raby", "Design Museum, London", "https://web.archive.org/web/2020/http://dunneandraby.co.uk/content/projects/666/0", "England split into four counties, each with its own ideology and transport: digitarians, bioliberals, anarcho-evolutionists and communo-nuclearists.", "英格兰被分成四个郡，各有自己的意识形态与交通工具：数字主义者、生物自由派、无政府进化派与共产核能派。",
   id="dunne-2013-united-micro-kingdoms-design", also=['designfiction'], lenses=['policy'], classic=True, img=[{"url": "https://web.archive.org/web/20211115072501im_/http://dunneandraby.co.uk/img/projects/large/flag.jpg", "kind": "photo", "credit": "© Dunne & Raby", "licence": "© Dunne & Raby, from the project page (archived)", "source": "https://web.archive.org/web/2020/http://dunneandraby.co.uk/content/projects/666/0"}]),
 W("rca", "artefact", 2009, "Afterlife", "James Auger, Jimmy Loizeau", "Auger-Loizeau", "http://www.auger-loizeau.com/projects/afterlife", "A microbial fuel cell that turns the body after death into electricity for a battery: secular afterlife by design.", "用微生物燃料电池把死后的身体变成电池里的电：被设计出来的世俗来世。",
   id="auger-2009-afterlife"),
 W("rca", "artefact", 2010, "Menstruation Machine – Takashi's Take", "Sputniko!", "Sputniko!", "https://sputniko.com/Menstruation-Machine", "A wearable machine that lets a man experience menstruation, with a pop music video.", "一台让男性体验月经的可穿戴机器，配有一支流行音乐录影带。",
   id="sputniko-2010-menstruation-machine-takashi-s", lenses=['feminist'], trusted=True),
 W("rca", "artefact", 2013, "Transfigurations", "Agi Haines", "Agi Haines", "https://www.agihaines.com/transfigurations", "Hyperreal babies with surgical modifications for future environments.", "为适应未来环境而接受了外科改造的超写实婴儿。",
   id="haines-2013-transfigurations"),
 W("rca", "project", 2010, "Algaculture", "Michael Burton, Michiko Nitta (Burton Nitta)", "Burton Nitta", "http://www.burtonnitta.co.uk/algaculture.html", "A symbiosis of humans and algae: a suit that lets people photosynthesise their food.", "人与藻类的共生：一套让人通过光合作用获得食物的装置。",
   id="burton-2010-algaculture", lenses=['ecology']),
 # src: dunneandraby.co.uk project 69 (Evidence Dolls, 2005, commissioned by the Centre Pompidou for D-Day)
 W("rca", "artefact", 2005, "Evidence Dolls", "Anthony Dunne, Fiona Raby", "D-Day, Centre Pompidou, Paris", "https://web.archive.org/web/2020/http://dunneandraby.co.uk/content/projects/69/0",
   "Dolls given to young single women for storing lovers' DNA, used to ask how genetics might change dating and choosing a partner.",
   "交给单身年轻女性、用来存放情人 DNA 的玩偶，借此追问遗传学会如何改变约会与择偶。",
   lenses=["bio", "feminist"], img=[{"url": "https://web.archive.org/web/20171031063448im_/http://www.dunneandraby.co.uk/img/content/evidencedoll3.jpg", "kind": "photo", "credit": "© Dunne & Raby", "licence": "© Dunne & Raby, from the project page (archived)", "source": "https://web.archive.org/web/2020/http://dunneandraby.co.uk/content/projects/69/0"}]),
 # src: dunneandraby.co.uk project 73 (Spymaker, 2006/07, Science Museum, opened February 2007)
 W("rca", "artefact", 2007, "Spymaker: EM Sniffer Dog", "Anthony Dunne, Fiona Raby", "Spymaker, Science Museum, London", "https://web.archive.org/web/2020/http://dunneandraby.co.uk/content/projects/73/0",
   "A dog trained to sniff out electromagnetic fields, with a muzzle against radiation: a speculative product for children at the Science Museum.",
   "一只受训嗅探电磁场、戴着防辐射口罩的狗：为科学博物馆儿童观众设计的思辨产品。",
   img=[{"url": "https://web.archive.org/web/20170411224924im_/http://www.dunneandraby.co.uk/img/projects/large/spymaker-0.jpg", "kind": "photo", "credit": "© Dunne & Raby", "licence": "© Dunne & Raby, from the project page (archived)", "source": "https://web.archive.org/web/2020/http://dunneandraby.co.uk/content/projects/73/0"}]),
 # src: dunneandraby.co.uk project 75 (2007/08, with Michael Anastassiades: Statistical Clock, S.O.C.D., Risk Watch)
 W("rca", "artefact", 2007, "Do You Want to Replace the Existing Normal?", "Anthony Dunne, Fiona Raby, Michael Anastassiades", "Dunne & Raby", "https://web.archive.org/web/2020/http://dunneandraby.co.uk/content/projects/75/0",
   "A clock that chimes for each technological death reported by the BBC and a watch that reads a country's political stability: objects for subtler needs.",
   "一座每当 BBC 报道技术事故死亡就鸣响的钟，一块显示国家政治稳定度的表：为更微妙的需要设计的物件。",
   classic=True, img=[{"url": "https://web.archive.org/web/20170303074920im_/http://www.dunneandraby.co.uk/img/projects/large/statclocksmall-1.jpg", "kind": "photo", "credit": "© Dunne & Raby", "licence": "© Dunne & Raby, from the project page (archived)", "source": "https://web.archive.org/web/2020/http://dunneandraby.co.uk/content/projects/75/0"}]),
 # src: dunneandraby.co.uk project 512 (What If..., Science Gallery Dublin, 8 Oct - 13 Dec 2009)
 W("rca", "exhibition", 2009, "What If...", "Anthony Dunne, Fiona Raby (curators)", "Science Gallery, Trinity College Dublin", "https://web.archive.org/web/2020/http://dunneandraby.co.uk/content/projects/512/0",
   "Dunne & Raby's show of hypothetical products by themselves and Design Interactions graduates, from the Toaster Project to the Golden Institute.",
   "Dunne 与 Raby 策划的假想产品展，汇集他们自己和 Design Interactions 毕业生的作品，从烤面包机计划到黄金研究所。",
   classic=True, img=[{"url": "https://web.archive.org/web/20111018105132im_/http://www.dunneandraby.co.uk/img/projects/large/teddy.jpg", "kind": "photo", "credit": "© Dunne & Raby", "licence": "© Dunne & Raby, from the project page (archived)", "source": "https://web.archive.org/web/2020/http://dunneandraby.co.uk/content/projects/512/0"}]),
 # ── from draft_critical.py
 # ───── RCA Computer Related Design / Interaction Research Studio (Gaver)
 # src: https://research.gold.ac.uk/id/eprint/33227 (book "The Presence Project", first published 2001 by the CRD Research Studio, RCA; written by William Gaver;
 #      RCA credits Anthony Dunne and William Gaver with Ben Hooker, Shona Kitchen, Brendan Walker; Domus Academy partner, Elena Pacenti);
 #      Gaver, Dunne, Pacenti, "Cultural probes", interactions 6(1), 1999 (the probes deployed with elders at three sites over two years). Year = 1999, first published account.
 #      No og:image on the eprint page (PDF thumbnail only): expect no-visual unless pipeline takes the cover.
 W("critical", "project", 1999, "The Presence Project", "William Gaver, Anthony Dunne, Elena Pacenti, Ben Hooker, Shona Kitchen, Brendan Walker", "Royal College of Art, Computer Related Design Research Studio / Domus Academy", "https://research.gold.ac.uk/id/eprint/33227",
   "An EU project on how technology could raise older people's presence in their neighbourhoods; it sent out the first Cultural Probes instead of questionnaires.",
   "一项欧盟项目，探讨技术如何让老年人在社区中更有存在感；它用最早的“文化探针”取代了问卷。",
   lenses=["hci"], classic=True, expect="Presence"),
 # src: Crossref 10.1145/332040.332433 (Gaver & Martin, "Alternatives", CHI 2000, April 2000)
 W("critical", "paper", 2000, "Alternatives: Exploring Information Appliances through Conceptual Design Proposals", "Bill Gaver, Heather Martin", "CHI 2000", "",
   "Sketched proposals for home information appliances, offered as provocations rather than prototypes, to widen what domestic technology could be for.",
   "以草图呈现的家用信息设备提案，作为挑衅而非原型，用来拓宽家用技术可能的用途。",
   doi="10.1145/332040.332433", lenses=["hci", "play"]),
 # src: https://research.gold.ac.uk/id/eprint/5526 (Design record "The Drift Table (Overview)", Boucher, Gaver, Pennington, Walker, Bowers, 2003; Interaction Research Studio, Equator project);
 #      CHI 2004 EA paper doi 10.1145/985921.985947. Year 2003 per the design record (seed said 2004). No og:image; exhibition photo on eprint 4740 is an installation view where the table is small: not used.
 W("critical", "artefact", 2003, "The Drift Table", "Andy Boucher, William Gaver, Sarah Pennington, Brendan Walker, John Bowers", "Interaction Research Studio (Equator project)", "https://research.gold.ac.uk/id/eprint/5526",
   "A coffee table whose porthole shows aerial photos of Britain drifting by as weight shifts on its top: a home device made for curiosity, not tasks.",
   "一张咖啡桌，桌面上的圆窗随重物位置变化缓缓漂过英国航拍图：为好奇而非任务而做的家用设备。",
   lenses=["hci", "play"], classic=True, expect="Drift"),
 # src: https://research.gold.ac.uk/id/eprint/5527 (Design record "The History Tablecloth (Overview)", Boucher, Gaver, Law, Bowers, Pennington, Walker, 2004; Equator);
 #      DIS 2006 paper "The History Tablecloth: Illuminating Domestic Activity". Year 2004 per the design record. No og:image.
 W("critical", "artefact", 2004, "The History Tablecloth", "Andy Boucher, William Gaver, Andy Law, John Bowers, Sarah Pennington, Brendan Walker", "Interaction Research Studio (Equator project)", "https://research.gold.ac.uk/id/eprint/5527",
   "A printed tablecloth that glows under objects left on it and fades slowly after they are lifted, tracing the life of a kitchen table.",
   "一块会在物品下方发光、物品拿走后缓缓变暗的印花桌布，记录厨房餐桌的日常。",
   lenses=["hci"], expect="Tablecloth"),
 # src: https://durrellbishop.com/ideasresearch ("Marble Answer Machine ... 1992 Computer Related Design"; designer's own title is "Marble Answer Machine", seed said "Answering");
 #      og:image there is a generic site graphic, so explicit image of the interaction drawings from the same page (800x533, 200 OK, checked by eye).
 W("critical", "artefact", 1992, "Marble Answer Machine", "Durrell Bishop", "Royal College of Art, Computer Related Design", "https://durrellbishop.com/ideasresearch",
   "Each message drops out as a marble you can hold, replay or pass on: a sketch that made data physical and seeded tangible interfaces.",
   "每条留言化作一颗弹珠落下，可握在手中、回放或转交：把数据变成实物的草图，播下了可触界面的种子。",
   lenses=["hci"], classic=True,
   img=[{"url": "https://freight.cargo.site/w/800/i/G2815986837418770400157798757578/answermachine-index.jpg", "kind": "photo", "credit": "© Durrell Bishop", "licence": "© Durrell Bishop, from the project page", "source": "https://durrellbishop.com/ideasresearch"}]),

 # ───── Krzysztof Wodiczko
 # src: Wodiczko, Critical Vehicles (MIT Press 1999) contents: "Alien Staff (Xenobàcul) (1992)"; GSD page: first model built and tested in Barcelona, June 1993;
 #      Galerie Lelong "Study for Alien Staff, 1992". Year 1992 per the artist's book. og:image (GSD) = photo of two men with the staffs in a street, OK.
 W("critical", "artefact", 1992, "Alien Staff (Xenobàcul)", "Krzysztof Wodiczko", "Barcelona (first model, 1993)", "https://www.gsd.harvard.edu/offices-and-facilities/communications/exhibitions-office/interrogative-design-upcoming-spotlight-schedule/krzysztof-wodiczko-alien-staff",
   "A walking staff with a small video screen and speaker that plays its immigrant owner's own story, inviting strangers to stop and talk.",
   "一根装有小屏幕和扬声器的手杖，播放持杖移民自己的故事，邀请陌生人驻足交谈。",
   lenses=["city", "policy"], classic=True, expect="Alien Staff"),
 # src: Critical Vehicles (1999) contents: "The Mouthpiece (Porte-Parole) (1993)"; Rhizome page titles a later variant "Porte-Parole Mouthpiece (1996), Krzysztof Wodiczko and Sung Ho Kim".
 #      Year 1993 per the artist's book. og:image = two wearers with the mouth device, OK.
 W("critical", "artefact", 1993, "The Mouthpiece (Porte-Parole)", "Krzysztof Wodiczko", "Krzysztof Wodiczko", "https://old.rhizome.org/editorial/2010/jan/26/porte-parole-mouthpiece-1996-krzysztof-wodiczko-an",
   "A screen and speaker strapped over an immigrant's mouth that plays their recorded story: a voice prosthesis that is also a gag.",
   "绑在移民嘴前的屏幕与扬声器，播放其录好的自述：既是发声的义肢，也是封口的口塞。",
   lenses=["city", "policy"], expect="Porte-Parole"),
 # src: Open Library OL1847560W (Critical vehicles, MIT Press, 1999); Monoskop PDF title page (© 1999 MIT)
 W("critical", "book", 1999, "Critical Vehicles: Writings, Projects, Interviews", "Krzysztof Wodiczko", "MIT Press", "",
   "Wodiczko's writings and project notes on vehicles and instruments for the homeless and immigrants, a key text for design as critical public tool.",
   "Wodiczko 关于为无家可归者与移民设计的“载具”和“乐器”的文字与项目说明，是把设计当作批判性公共工具的关键文本。",
   ol_title="Critical vehicles", lenses=["city", "policy"]),

 # ───── Natalie Jeremijenko / Bureau of Inverse Technology
 # src: https://www.bureauit.org/sbox/ ("installed ... in range of the Golden Gate Bridge California 1996; initial deployment period [100 days]"). Wikipedia says 1997: BIT's own page wins.
 #      No og:image; explicit frame from BIT's own slideshow (720x480, bridge from below).
 W("critical", "artefact", 1996, "Suicide Box", "Bureau of Inverse Technology", "Golden Gate Bridge, San Francisco", "https://www.bureauit.org/sbox/",
   "A motion-triggered camera aimed at the Golden Gate Bridge that counted jumpers, turning a death toll officials did not record into public data.",
   "一台对准金门大桥、由运动触发的摄像机，统计跳桥者人数，把官方不记录的死亡变成公共数据。",
   lenses=["policy", "city"], classic=True, expect="SUICIDE",
   img=[{"url": "https://www.bureauit.org/images/sbox/slideshow/suicidebox_001.jpg", "kind": "screenshot", "credit": "© Bureau of Inverse Technology", "licence": "© Bureau of Inverse Technology, from the project page", "source": "https://www.bureauit.org/sbox/"}]),
 # src: http://web.archive.org/web/20061205033456/http://onetrees.org:80/ (clones exhibited Yerba Buena Center for the Arts, then Exploratorium; planted in Bay Area from spring 2003);
 #      Wikipedia works table lists "Onetree, 1998" (its prose says 1999). Year 1998 (first showing at YBCA, winter 1998–99). No image found on the archived page.
 W("critical", "project", 1998, "OneTrees", "Natalie Jeremijenko", "Yerba Buena Center for the Arts, San Francisco", "http://web.archive.org/web/20061205033456/http://onetrees.org:80/",
   "A thousand cloned walnut trees, shown together then planted in pairs across the Bay Area, so differences between identical genes reveal their environments.",
   "一千棵克隆胡桃树先集中展出，再成对种在湾区各处，让相同基因间的差异显露出各自的环境。",
   lenses=["ecology", "bio"], expect="OneTrees"),

 # ───── Droog (two entries)
 # src: https://www.droog.com/projects/do-create-by-droog-design-x-kesselskramer/ ("Launched in 2000 ... Salone del Mobile Milano 2000", then Rotterdam, Paris, Tokyo, London, New York).
 #      og:image is the "do" logo: explicit installation photo from the same page (Rotterdam 2000).
 W("critical", "project", 2000, "Do Create", "Droog Design, KesselsKramer", "Salone del Mobile, Milan", "https://www.droog.com/projects/do-create-by-droog-design-x-kesselskramer/",
   "Products for a fictional brand 'do' that the owner must finish, such as a chair you beat into shape with a sledgehammer.",
   "为虚构品牌“do”设计、须由用户亲手完成的产品，例如一把要用大锤砸出形状的椅子。",
   lenses=["play", "business"],
   img=[{"url": "https://www.droog.com/wp-content/uploads/2016/08/expo_00_do_create_rotterdam_03.png", "kind": "photo", "credit": "© Droog", "licence": "© Droog, from the project page", "source": "https://www.droog.com/projects/do-create-by-droog-design-x-kesselskramer/"}]),
 # src: https://www.droog.com/projects/tree-trunk-bench-by-jurgen-bey/ (says 1998, designed for the park of Oranienbaum); Centraal Museum Utrecht record and Droog editions list 1999.
 #      Year 1999 (museum + Droog editions; Droog's Oranienbaum project). og:image = the bench, OK.
 W("critical", "artefact", 1999, "Tree-Trunk Bench", "Jurgen Bey", "Droog", "https://www.droog.com/projects/tree-trunk-bench-by-jurgen-bey/",
   "A fallen tree trunk fitted with three bronze chair backs: Droog's conceptual design, making furniture by adding meaning rather than making form.",
   "一根倒下的树干装上三张青铜椅背：Droog 式的观念设计，靠添加意义而非塑造形体来做家具。",
   lenses=["ecology"]),

 # ───── IDEO / Crispin Jones
 # src: http://web.archive.org/web/20101114005814/http://www.ideo.com:80/work/social-mobiles/ ("Project date: 2002"; Crispin Jones as research associate with IDEO);
 #      Ars Electronica archive (shown 2003): team Crispin Jones, Graham Pullin, Mat Hunter, Anton Schubert. Explicit image = IDEO's own SoMo1 slide.
 W("critical", "artefact", 2002, "Social Mobiles", "Crispin Jones, Graham Pullin, Mat Hunter, Anton Schubert (IDEO)", "IDEO London", "http://web.archive.org/web/20101114005814/http://www.ideo.com:80/work/social-mobiles/",
   "Five working phones that police their owners' manners, one shocking the user when the caller talks too loudly, made inside a commercial consultancy.",
   "五部可用的手机，约束主人的通话礼仪，其中一部在对方说话太大声时电击用户；诞生于一家商业设计公司。",
   lenses=["hci", "business"], classic=True, expect="IDEO",
   img=[{"url": "https://web.archive.org/web/20101114005814im_/http://www.ideo.com/images/uploads/work/slides/SoMo_2_626px.jpg", "kind": "photo", "credit": "© IDEO", "licence": "© IDEO, from the project page", "source": "http://web.archive.org/web/20101114005814/http://www.ideo.com:80/work/social-mobiles/"}]),

 # ───── Bioart and tactical media
 # src: http://critical-art.net/flesh-machine-1997-98/ (title "Flesh Machine, 1997-98"; performed Beursschouwburg Brussels, Kiasma ...). No og; explicit image from the page.
 W("critical", "project", 1997, "Flesh Machine", "Critical Art Ensemble", "Critical Art Ensemble", "http://critical-art.net/flesh-machine-1997-98/",
   "A performance that put audience members through egg and sperm donor screening, to show how reproductive technology was quietly reviving eugenics.",
   "一场表演，让观众接受卵子与精子捐献者的筛查，揭示生殖技术如何悄然复兴优生学。",
   lenses=["bio"], classic=True,
   img=[{"url": "http://critical-art.net/wp-content/uploads/2019/02/flesh1-1024x683.jpg", "kind": "photo", "credit": "© Critical Art Ensemble", "licence": "© Critical Art Ensemble, from the project page", "source": "http://critical-art.net/flesh-machine-1997-98/"}]),
 # src: http://critical-art.net/genterra/ (title "GenTerra 2001-03. Critical Art Ensemble and Beatriz da Costa."; University of Pittsburgh 2001). Explicit lab photo from the page.
 W("critical", "project", 2001, "GenTerra", "Critical Art Ensemble, Beatriz da Costa", "University of Pittsburgh", "http://critical-art.net/genterra/",
   "A fake biotech company that let visitors handle and release harmless transgenic bacteria, putting genetically modified organisms up for public debate.",
   "一家假冒的生物技术公司，让观众亲手处理并释放无害的转基因细菌，把转基因生物交给公众讨论。",
   lenses=["bio", "business"],
   img=[{"url": "http://critical-art.net/wp-content/uploads/2019/02/genterra_3-1024x683.jpg", "kind": "photo", "credit": "© Critical Art Ensemble", "licence": "© Critical Art Ensemble, from the project page", "source": "http://critical-art.net/genterra/"}]),
 # src: https://tcaproject.net/portfolio/worry-dolls/ (header "Semi-living Worry Dolls – 2001, Oron Catts, Ionat Zurr & Guy Ben-Ary"; text: "first presented in Ars Electronica Festival ... in 2000").
 #      Year 2000 = first showing. og:image = the dolls in their bioreactor, OK (432 px wide).
 W("critical", "artefact", 2000, "Semi-Living Worry Dolls", "Oron Catts, Ionat Zurr, Guy Ben-Ary (Tissue Culture & Art Project)", "Ars Electronica, Linz", "https://tcaproject.net/portfolio/worry-dolls/",
   "Tiny dolls grown from living tissue in a bioreactor, the first tissue-engineered sculptures shown alive in a gallery, each holding a modern worry.",
   "在生物反应器中由活组织长成的小娃娃，是首批在展厅中以活体展出的组织工程雕塑，各自承载一种当代忧虑。",
   lenses=["bio"], classic=True),
 # src: https://tcaproject.net/portfolio/victimless-leather/ ("Victimless Leather — 2004, Oron Catts & Ionat Zurr"); Wikipedia "Victimless Leather" (2004 art project). og:image OK.
 W("critical", "artefact", 2004, "Victimless Leather", "Oron Catts, Ionat Zurr (Tissue Culture & Art Project)", "Tissue Culture & Art Project", "https://tcaproject.net/portfolio/victimless-leather/",
   "A miniature stitchless jacket grown from cell lines, offered as leather without killing animals while exposing the life support such 'victimless' products need.",
   "一件由细胞系培养出的无缝迷你夹克，号称无需宰杀动物的皮革，也揭示这类“无受害者”产品所依赖的生命维持系统。",
   lenses=["bio"], wiki="Victimless Leather"),
 # src: https://www.ekac.org/gfpbunny.html ("GFP Bunny 2000 ... a fluorescent rabbit through molecular biology. Kac named the rabbit Alba"). No og; explicit image from the page (the green rabbit, 432x357).
 W("critical", "project", 2000, "GFP Bunny", "Eduardo Kac", "Eduardo Kac", "https://www.ekac.org/gfpbunny.html",
   "Alba, a rabbit bred with a jellyfish fluorescence gene, and the public dispute over her that Kac made part of the artwork.",
   "Alba，一只植入水母荧光基因的兔子，以及围绕她的公共争论，Kac 把这场争论也当作作品的一部分。",
   lenses=["bio"], classic=True,
   img=[{"url": "https://www.ekac.org/albagreen-cutout.png", "kind": "photo", "credit": "© Eduardo Kac", "licence": "© Eduardo Kac, from the project page", "source": "https://www.ekac.org/gfpbunny.html"}]),
 # src: https://www.ekac.org/geninfo.html ("commissioned by Ars Electronica 99 and first presented online and at the O.K. Center for Contemporary Art, Linz, September 4–19, 1999"; page also says "(1998/99)").
 W("critical", "project", 1999, "Genesis", "Eduardo Kac", "Ars Electronica / O.K. Center for Contemporary Art, Linz", "https://www.ekac.org/geninfo.html",
   "A Bible verse translated into DNA and inserted into bacteria that online visitors could mutate with ultraviolet light, rewriting the text.",
   "把一句圣经经文译成 DNA 植入细菌，线上观众可用紫外线诱发突变，从而改写经文。",
   lenses=["bio"], expect="GENESIS",
   img=[{"url": "https://www.ekac.org/genphoto1.jpeg", "kind": "photo", "credit": "© Eduardo Kac", "licence": "© Eduardo Kac, from the project page", "source": "https://www.ekac.org/geninfo.html"}]),

 # ───── Hoaxes and tactical media
 # src: https://theyesmen.org/project/dowbbc (title "Dow does the right thing"); Democracy Now 2004-12-06 and Mail & Guardian 2004-12-07: on 3 Dec 2004, Bhopal's 20th anniversary,
 #      Andy Bichlbaum appeared on BBC World as Dow spokesman "Jude Finisterra". og:image = still of the broadcast, OK.
 W("critical", "project", 2004, "Dow does the right thing (BBC Bhopal hoax)", "The Yes Men (Andy Bichlbaum, Mike Bonanno)", "BBC World", "https://theyesmen.org/project/dowbbc",
   "Posing as Dow on BBC World, a Yes Man announced full compensation for Bhopal: a fictional corporate future that showed what the real one refused.",
   "Yes Men 成员冒充陶氏化学上 BBC 宣布全额赔偿博帕尔：以虚构的企业未来照见真实企业的拒绝。",
   lenses=["business", "policy"], classic=True, expect="Dow"),
 # src: https://theyesmen.org/project/halliburton (title "Halliburton's corporate solution to climate change"; og = Andy and Mike with the SurvivaBall);
 #      Democracy Now 2006-05-10 / Washington Times 2006-05-11: presented 9 May 2006 at the "Catastrophic Loss" conference, Amelia Island, Florida. Year 2006 -> sub rca.
 W("rca", "artefact", 2006, "SurvivaBall", "The Yes Men (Andy Bichlbaum, Mike Bonanno)", "Catastrophic Loss conference, Amelia Island, Florida", "https://theyesmen.org/project/halliburton",
   "An inflatable personal pod pitched to insurers as Halliburton's way to keep managers alive through climate collapse: a 'gated community for one'.",
   "一个充气的单人生存球，冒充哈里伯顿向保险业推销，让管理者熬过气候崩溃：“一个人的封闭社区”。",
   lenses=["ecology", "business"], expect="Halliburton"),
 # src: Wikipedia "Barbie Liberation Organization" (formation 1993; swapped voice boxes of talking Barbie and G.I. Joe dolls in 1993); RTMark article: the BLO swap is the prank RTMark later claimed (1993).
 #      url = the group's own (archived) site as cited by Wikipedia.
 W("critical", "project", 1993, "Barbie Liberation Organization", "Barbie Liberation Organization (later associated with ®TMark)", "US toy stores", "https://web.archive.org/web/20250817194507/https://www.barbieliberation.org/",
   "Talking Barbies and G.I. Joes with swapped voice boxes, put back on shop shelves so that children's toys spoke against gender stereotypes.",
   "互换了发声盒的会说话芭比与特种兵玩偶被放回货架，让儿童玩具开口反对性别刻板印象。",
   lenses=["feminist", "play"], wiki="Barbie Liberation Organization"),
 # src: http://web.archive.org/web/20070103025155/http://www.appliedautonomy.com:80/isee.html ("October 11, 2001: iSee Released"); Wikipedia "Institute for Applied Autonomy".
 #      Explicit image = IAA's own Manhattan camera map (300x464).
 W("critical", "project", 2001, "iSee", "Institute for Applied Autonomy", "Institute for Applied Autonomy / Eyebeam", "http://web.archive.org/web/20070103025155/http://www.appliedautonomy.com:80/isee.html",
   "A web map of Manhattan's surveillance cameras that plotted 'paths of least surveillance', turning the watched into counter-mappers.",
   "一张标出曼哈顿监控摄像头的网络地图，为用户规划“最少被监视的路线”，让被监视者反过来绘制地图。",
   lenses=["city", "policy"],
   img=[{"url": "http://web.archive.org/web/20070103025155im_/http://www.appliedautonomy.com/isee/centerfoldmap04.jpg", "kind": "figure", "credit": "© Institute for Applied Autonomy", "licence": "© Institute for Applied Autonomy, from the project page", "source": "http://web.archive.org/web/20070103025155/http://www.appliedautonomy.com:80/isee.html"}]),
 # src: https://etoy.com/projects/toywar/ ("TOYWAR 1999/2000 ... designed in november 1999"); Wikipedia "Etoy" (Toywar redirects there). Only image on the page is the etoy logo: no image.
 W("critical", "project", 1999, "Toywar", "etoy", "etoy.CORPORATION", "https://etoy.com/projects/toywar/",
   "An online game in which players enlisted as 'toy soldiers' defended the art group etoy's domain against eToys, mocking a dot-com's lawsuit until it backed down.",
   "一场网络游戏，玩家化身“玩具士兵”为艺术团体 etoy 守护域名、对抗 eToys 的诉讼，直到这家互联网公司让步。",
   lenses=["business", "play"], expect="etoy"),

 # ───── Objects and others
 # src: https://archinect.com/Sharp-Newton/project/the-solid-side (Editors Ezio Manzini, Marco Susani; V+K Publishing, Naarden / Philips, Eindhoven; 1995; ISBN 9789066113640;
 #      Philips Corporate Design and Domus Academy collaborated). Open Library: no match. og:image = the book cover, OK.
 W("critical", "book", 1995, "The Solid Side: The Search for Consistency in a Changing World", "Ezio Manzini, Marco Susani (eds.)", "V+K Publishing / Philips", "https://archinect.com/Sharp-Newton/project/the-solid-side",
   "Philips and Domus Academy proposals for products that would build lasting relationships between people and things rather than ever more features.",
   "飞利浦与 Domus Academy 的产品提案，致力于在人与物之间建立持久关系，而非不断堆叠功能。",
   isbn="9789066113640", year_ok=True, expect="SOLID", lenses=["business"]),
 # src: http://noamtoran.com/NT2009/projects/object-for-lonely-men ("Object for Lonely Men, 2001, Video shot on DVCAM"); wayback noamtoran.com 2006 lists
 #      "OBJECT FOR LONELY MEN (2001)" (film) and "ACCESSORIES FOR LONELY MEN (2001)" (eight products). Seed title "Objects for Lonely Men" is wrong. No og; explicit film still.
 W("critical", "video", 2001, "Object for Lonely Men", "Noam Toran", "Royal College of Art", "http://noamtoran.com/NT2009/projects/object-for-lonely-men",
   "A film about a man so obsessed with Godard's Breathless that he builds a tray to re-enact its breakfast scene alone, design as a prop for fantasy.",
   "一部影片：男人迷恋戈达尔的《精疲力尽》，造了一只托盘独自重演片中早餐场景，设计成了幻想的道具。",
   expect="Lonely",
   img=[{"url": "http://noamtoran.com/NT2009/images/67.jpg", "kind": "screenshot", "credit": "© Noam Toran", "licence": "© Noam Toran, from the project page", "source": "http://noamtoran.com/NT2009/projects/object-for-lonely-men"}]),
 # src: MoMA collection 94361 ("Ralph Borland. Suited for Subversion. 2002"; shown in SAFE 2005); artist's site ralphborland.net confirms MoMA collection. MoMA 403s the probe.
 W("critical", "artefact", 2002, "Suited for Subversion", "Ralph Borland", "Museum of Modern Art, New York (collection)", "https://www.moma.org/collection/works/94361",
   "A padded protest suit with a speaker that amplifies the wearer's heartbeat and a camera to film police: civil disobedience as wearable design.",
   "一件带扬声器放大心跳、配摄像头记录警察的加垫抗议服：把公民不服从做成可穿戴设计。",
   lenses=["policy", "city"], expect="Borland"),
 # src: https://www.michaelrakowitz.com/parasite ("paraSITE 1998 - ongoing; plastic bags, polyethylene tubing ..."). og:image is another work (a wheel): explicit shelter photo from the page.
 W("critical", "project", 1998, "paraSITE", "Michael Rakowitz", "New York, Boston, Cambridge MA, Baltimore", "https://www.michaelrakowitz.com/parasite",
   "Inflatable plastic shelters for homeless people that attach to buildings' air vents and are warmed by their waste heat.",
   "为无家可归者制作的充气塑料庇护所，接在建筑排风口上，靠建筑排出的废热取暖。",
   lenses=["city"], classic=True,
   img=[{"url": "https://images.squarespace-cdn.com/content/v1/5379b2d2e4b04b1ccbd96e13/1435352214602-Y42C2SXO1TV8QLBK2EYM/0090_a01-640x427.jpg", "kind": "photo", "credit": "© Michael Rakowitz", "licence": "© Michael Rakowitz, from the project page", "source": "https://www.michaelrakowitz.com/parasite"}]),
 # src: https://research.gold.ac.uk/id/eprint/2317 (Thompson, Stott, Kerridge (eds.), Biojewellery: Designing Rings with Bioengineered Bone and Tissue, 6 Dec 2006);
 #      Dezeen 2008 (launched 2004, EPSRC); London SE1 (started 2003 at RCA). Year 2006 = rings and booklet shown -> sub rca. No og:image.
 W("rca", "project", 2006, "Biojewellery", "Tobie Kerridge, Nikki Stott, Ian Thompson", "Royal College of Art / King's College London", "https://research.gold.ac.uk/id/eprint/2317",
   "Couples gave bone cells that were grown in a lab and set into rings for each other, a way to open public debate on tissue engineering.",
   "伴侣捐出骨细胞，在实验室培养后制成彼此的戒指，以此打开关于组织工程的公共讨论。",
   lenses=["bio"], expect="Biojewellery"),
 # ── from draft_beyond.py
 # ---------------- exhibitions ----------------
 # src: https://www.e-flux.com/announcements/40479/no-15-designing-critical-design (Z33, 4 March - 3 June 2007; solo presentations of Jurgen Bey, Dunne & Raby, Martí Guixé);
 #      domusweb 2007-05-03 review. z33.be page returns 403 (Cloudflare) to scripts, so url = the e-flux announcement. og:image = Dunne & Raby 'Evidence Dolls' OK
 W("rca", "exhibition", 2007, "Designing Critical Design", "Z33 (Jurgen Bey, Anthony Dunne & Fiona Raby, Martí Guixé)", "Z33, Hasselt", "https://www.e-flux.com/announcements/40479/no-15-designing-critical-design",
   "Three solo presentations at Z33 in Hasselt that first put critical design on show as a practice, with Jurgen Bey, Dunne & Raby and Martí Guixé.",
   "Z33 为 Jurgen Bey、Dunne & Raby、Martí Guixé 各办个展，首次展出批判性设计。",
   classic=True),
 # src: https://researchonline.rca.ac.uk/390/ (Dunne & Raby, 2010, EPSRC IMPACT Exhibition; RCA, 15-21 March 2010; 16 speculative projects by Design Interactions staff, graduates, students with EPSRC labs; NESTA support)
 #      no og:image on the repository page
 W("rca", "exhibition", 2010, "IMPACT!", "Anthony Dunne (curator), Fiona Raby", "Royal College of Art / EPSRC, London", "https://researchonline.rca.ac.uk/390/",
   "Sixteen speculative projects by RCA Design Interactions people, each paired with an EPSRC-funded lab, asking what today's engineering research might do to everyday life.",
   "RCA 设计交互系十六个思辨项目，各与一个 EPSRC 资助的实验室配对，追问今天的工程研究会如何改变日常生活。",
   expect="IMPACT"),
 # src: Wikipedia "Talk to Me (exhibition)"; MoMA exhibition 1071 (July 24 - Nov 7, 2011; Paola Antonelli with Kate Carmody). moma.org returns 403 to scripts.
 #      Wikipedia lead image is a Talk to Me workshop/visitors photo (weak); a better museum image would help.
 W("rca", "exhibition", 2011, "Talk to Me: Design and the Communication between People and Objects", "Paola Antonelli, Kate Carmody (curators)", "Museum of Modern Art, New York", "https://www.moma.org/calendar/exhibitions/1071",
   "MoMA's survey of objects that talk back, from interfaces to critical and speculative prototypes, placing RCA-style design fiction inside a major museum.",
   "MoMA 关于“会回话的物”的大展，从界面到批判与思辨原型，把 RCA 式的设计虚构带进了大型美术馆。",
   wiki="Talk to Me (exhibition)", expect="Talk", classic=True, lenses=["hci"]),
 # src: https://researchonline.rca.ac.uk/710/ (Raby & Dunne, 2011, What If (Beijing); National Museum of China, from 2011-09-28; first Beijing International Design Triennial);
 #      search summary of dunneandraby.co.uk: co-curated with Jin Jiangbo, 28 Sep - 17 Oct 2011; work by Asian and Western designers. No og:image.
 W("rca", "exhibition", 2011, "What If...", "Fiona Raby, Anthony Dunne (curators), with Jin Jiangbo", "First Beijing International Design Triennial, National Museum of China, Beijing", "https://researchonline.rca.ac.uk/710/",
   "Dunne & Raby's strand of the first Beijing Design Triennial, bringing speculative design by Chinese and Western designers into the National Museum of China.",
   "Dunne & Raby 为首届北京国际设计三年展策划的单元，把中西设计师的思辨设计带进中国国家博物馆。",
   lenses=["chinese"], expect="What If"),
 # src: https://daisyginsberg.com/work/grow-your-own (Science Gallery, Trinity College Dublin, 24/25 Oct 2013 - 19 Jan 2014; curated by Ginsberg, Freemont, Dunne, Garvey, Gorman)
 #      the page has no og:image; explicit gallery view from the curator's page (checked: shows the show)
 W("rca", "exhibition", 2013, "Grow Your Own... Life After Nature", "Alexandra Daisy Ginsberg, Anthony Dunne, Paul Freemont, Cathal Garvey, Michael John Gorman (curators)", "Science Gallery, Trinity College Dublin", "https://daisyginsberg.com/work/grow-your-own",
   "A synthetic-biology show of designers, artists and biohackers with a working community lab, presenting engineered life as neither promise nor threat but an open question.",
   "合成生物学展，汇集设计师、艺术家与生物黑客并设社区实验室，把工程化的生命呈现为一个开放问题，而非许诺或威胁。",
   lenses=["bio"], expect="GINSBERG",
   img=[{"url": "https://daisyginsberg.com/img/work/GrowYourOwn_1.jpg", "kind": "photo", "credit": "© Alexandra Daisy Ginsberg", "licence": "© Alexandra Daisy Ginsberg, from the project page", "source": "https://daisyginsberg.com/work/grow-your-own"}]),
 # src: https://www.mg-lj.si/en/exhibitions/857/bio-50-3-2-1-test/ (18 Sep - 7 Dec 2014, Museum of Architecture and Design, Ljubljana); curator Jan Boelen per e-flux/ArchDaily (search).
 #      NOTE seed's "Faraway, So Close" is BIO 25 (2017), not BIO 50. og:image = group photo of the BIO 50 participants (weak but not a logo)
 W("rca", "exhibition", 2014, "BIO 50: 3, 2, 1... TEST", "Jan Boelen (curator)", "24th Biennial of Design, Museum of Architecture and Design, Ljubljana", "https://www.mg-lj.si/en/exhibitions/857/bio-50-3-2-1-test/",
   "Ljubljana's design biennial turned into a six-month collaborative workshop, with eleven teams testing possible futures for the city instead of showing finished products.",
   "卢布尔雅那设计双年展改为为期六个月的协作工作坊，十一个团队为城市测试可能的未来，而非展示成品。",
   expect="BIO 50"),

 # ---------------- projects and artefacts ----------------
 # src: Utne Reader, 1 May 2007 "A Visit to the Eco-Doctor" (floating version of her NYU clinic, East River); Wikipedia Natalie Jeremijenko (section dated 2009: her TED talk);
 #      environmentalhealthclinic.net is now a squatted gambling site -> Wayback 2008 snapshot (title "x design project:").
 #      Image: en.wikipedia File:RaftmobileOffice.jpg "Mobile Office for the Environmental Health Clinic", created 25 March 2007, GFDL 1.2+ / CC BY-SA 3.0 (uploader CarolineWoolard)
 W("rca", "project", 2007, "Environmental Health Clinic", "Natalie Jeremijenko", "xDesign, New York University", "https://web.archive.org/web/20081229122449/http://www.environmentalhealthclinic.net:80/",
   "A clinic where 'impatients' bring environmental worries and leave with prescriptions for local action, recasting health as a shared state of the environment.",
   "一家诊所：“急患”带着环境忧虑前来，拿到的是去做在地行动的处方，把健康重新理解为环境共同的状态。",
   lenses=["ecology", "city"], expect="design", classic=True,
   img=[{"url": "https://upload.wikimedia.org/wikipedia/en/1/1e/RaftmobileOffice.jpg", "kind": "photo", "credit": "Photo: CarolineWoolard (Wikipedia)", "licence": "CC BY-SA 3.0 / GFDL 1.2+", "source": "https://en.wikipedia.org/wiki/File:RaftmobileOffice.jpg"}]),
 # src: https://julianoliver.com/projects/newstweek/ ("Oliver and Vasiliev, 2011"; Golden Nica, Interactive Art, Ars Electronica 2011). Source names the collaborator Daniil (Danja) Vasiliev.
 #      no og:image; explicit image = the project's fake 'Newstweek' advert from the page
 W("rca", "artefact", 2011, "Newstweek", "Julian Oliver, Danja Vasiliev", "Critical Engineering", "https://julianoliver.com/projects/newstweek/",
   "A small wall-plug device that rewrites news headlines for anyone on a public wifi hotspot, showing how easily the news we read can be altered in transit.",
   "一个插在墙上的小装置，能改写公共 Wi-Fi 上任何人看到的新闻标题，显示我们读到的新闻在传输中多么容易被篡改。",
   expect="newstweek",
   img=[{"url": "https://julianoliver.com/projects/newstweek/images/newstweek.jpg", "kind": "photo", "credit": "© Julian Oliver, Danja Vasiliev", "licence": "© Julian Oliver, from the project page", "source": "https://julianoliver.com/projects/newstweek/"}]),
 # src: https://jamesbridle.com/works/drone-shadow-002 (2012; commissioned for the Istanbul Design Biennial, Adhocracy); MoMA Design and Violence lists Drone Shadow 002 Istanbul 2012.
 #      no og:image; explicit photo of the painted outline from the page
 W("rca", "project", 2012, "Drone Shadow 002", "James Bridle", "Istanbul Design Biennial (Adhocracy)", "https://jamesbridle.com/works/drone-shadow-002",
   "A 1:1 outline of a military drone painted on a city street, part of a series that makes an unseen weapon visible where people walk.",
   "在城市街道上按 1:1 画出军用无人机的轮廓，这个系列让看不见的武器出现在行人脚下。",
   lenses=["policy", "city"], classic=True,
   img=[{"url": "https://jamesbridle.com/media/pages/works/drone-shadow-002/528700bf0c-1680515403/84_drone-port-1.jpg", "kind": "photo", "credit": "© James Bridle", "licence": "© James Bridle, from the project page", "source": "https://jamesbridle.com/works/drone-shadow-002"}]),
 # src: https://jamesbridle.com/works/dronestagram (2012; three-year project; Ars Electronica Honorary Mention 2013; Japan Media Arts Festival Media Prize 2014)
 W("rca", "project", 2012, "Dronestagram", "James Bridle", "Instagram, Twitter, Tumblr", "https://jamesbridle.com/works/dronestagram",
   "Satellite views of the sites of drone strikes posted to Instagram soon after each strike, putting distant remote warfare into the same feed as holiday photos.",
   "每次无人机袭击后不久，把袭击地点的卫星图发到 Instagram 上，让遥远的远程战争出现在与度假照片相同的信息流里。",
   lenses=["policy"],
   img=[{"url": "https://jamesbridle.com/media/pages/works/dronestagram/33b03221a2-1680515147/100_dronestagram.jpg", "kind": "screenshot", "credit": "© James Bridle", "licence": "© James Bridle, from the project page", "source": "https://jamesbridle.com/works/dronestagram"}]),
 # src: https://www.walkerart.org/reader/metahavens-facestate/ (Andrea Hyde, Dec 13, 2011; Walker commission for Graphic Design: Now in Production, Oct 22, 2011 - Jan 22, 2012)
 #      no og:image; explicit installation view from the Walker page
 W("rca", "project", 2011, "Facestate", "Metahaven", "Walker Art Center, Minneapolis (Graphic Design: Now in Production)", "https://www.walkerart.org/reader/metahavens-facestate/",
   "A branding programme for an imagined state in which citizens are their social-media profiles, testing what happens when Facebook's logic becomes government.",
   "为一个想象中的国家做的品牌系统：公民就是他们的社交媒体档案，检验 Facebook 的逻辑变成政府后会怎样。",
   lenses=["policy"], expect="Facestate",
   img=[{"url": "https://walker-web.imgix.net/cms/metahaven-facestate-gdnip-walkerartcenter-1.jpg?fm=jpg&w=1024&h=1024&fit=fit", "kind": "photo", "credit": "© Walker Art Center", "licence": "© Walker Art Center, from the Walker Reader page", "source": "https://www.walkerart.org/reader/metahavens-facestate/"}]),
 # src: https://www.sternberg-press.com/product/black-transparency-the-right-to-know-in-the-age-of-mass-surveillance/ (October 2015, 288 pp, ISBN 978-3-95679-006-5, design Metahaven)
 #      Open Library lists first_publish_year 2020 (wrong); publisher page confirms 2015 -> year_ok
 W("rca", "book", 2015, "Black Transparency: The Right to Know in the Age of Mass Surveillance", "Metahaven", "Sternberg Press, Berlin", "https://www.sternberg-press.com/product/black-transparency-the-right-to-know-in-the-age-of-mass-surveillance/",
   "On leaks as 'black transparency', the forced disclosure of secrets under mass surveillance, and what WikiLeaks-era politics asks of design.",
   "讨论“黑色透明”：在大规模监控下被迫泄露的秘密，以及维基解密时代的政治对设计提出了什么要求。",
   isbn="9783956790065", year_ok=True, lenses=["policy"]),
 # src: https://collections.vam.ac.uk/item/O1317588/rare-earthenware-vessel-unknown-fields-division (V&A W.2-2016; made 2015; mud from the Baotou tailings lake;
 #      ceramics with Kevin Callaghan / London Sculpture Workshop; film by Toby Smith; UFD founded by Liam Young and Kate Davies). og:image = the vessel OK
 W("rca", "artefact", 2015, "Rare Earthenware", "Unknown Fields Division (Liam Young, Kate Davies), with Toby Smith, Kevin Callaghan", "Victoria and Albert Museum, London (collection)", "https://collections.vam.ac.uk/item/O1317588/rare-earthenware-vessel-unknown-fields-division",
   "Three Ming-style vases made from the radioactive mud of a rare-earth tailings lake in Baotou, each sized to the waste produced by one smartphone, laptop or car battery.",
   "三只仿明代瓷形的花瓶，用包头稀土尾矿湖的放射性泥浆制成，体积分别对应一部手机、一台笔记本、一块汽车电池产生的废料。",
   lenses=["ecology", "chinese"], classic=True, expect="Rare Earthenware"),
 # src: https://nextnature.org/en/mission/projects/nano-supermarket (credits: commercials Studio Smack 2010, 2012; jury 2014-2010; Koert van Mensvoort) -> first edition 2010
 #      og:image = the NANO Supermarket truck interior with visitors OK
 W("rca", "project", 2010, "NANO Supermarket", "Next Nature Network (Koert van Mensvoort)", "Next Nature Network, Eindhoven", "https://nextnature.org/en/mission/projects/nano-supermarket",
   "A travelling supermarket in a truck that sells speculative nanotech products, letting shoppers weigh technologies before they reach real shelves.",
   "开在卡车里的流动超市，售卖思辨性的纳米科技产品，让顾客在这些技术真正上架之前先掂量它们。",
   lenses=["business"], classic=True),
 # src: Next Nature "OUT NOW: The In Vitro Meat Cookbook" (6 Aug 2014); search summary: BIS Publishers, ISBN 978-90-6369-358-9, Koert van Mensvoort with Hendrik-Jan Grievink
 #      url "" (Next Nature story og:image is a launch photo of people; let Open Library supply the cover)
 W("rca", "book", 2014, "The In Vitro Meat Cookbook", "Koert van Mensvoort, Hendrik-Jan Grievink", "BIS Publishers / Next Nature Network, Amsterdam", "",
   "Forty-five recipes for dishes that lab-grown meat might make possible, used to open the ethics and aesthetics of cultured meat before it reaches the table.",
   "为培养肉可能带来的菜肴写的 45 道食谱，在培养肉上桌之前先讨论它的伦理与审美。",
   isbn="9789063693589", lenses=["bio"]),
 # src: Core77 "The Incredible Shrinking Man", 3 Dec 2010 (first coverage); we-make-money-not-art 17 Mar 2011 (Transnatural, Amsterdam);
 #      Dutch Design Awards 2013 winner (dutchdesignawards.nl). Seed 2010 confirmed. Project site has no og:image;
 #      possible explicit image: Dezeen press image https://static-2026.dezeen.com/uploads/2013/10/dezeen_The-Incredible-Shrinking-Man_1sq.jpg (50 cm farmer with rooster, checked) but it is not on the designer's own page, so not given.
 W("rca", "project", 2010, "The Incredible Shrinking Man", "Arne Hendriks", "Next Nature / Dutch Design Week", "https://www.the-incredible-shrinking-man.net/",
   "A long-running research project on shrinking humans to 50 cm tall so that people would need far less food, energy and space.",
   "长期研究项目：设想把人类缩小到 50 厘米高，从而所需的食物、能源和空间都大大减少。",
   lenses=["ecology", "bio"], expect="Shrinking"),
 # src: Wikipedia Jae Rhim Lee (Infinity Burial Suit; archived project page Jan 2011; TED talk 2011 "My mushroom burial suit");
 #      creative-capital.org project page; og:image = mushroom culture in a petri dish (checked) OK
 W("rca", "project", 2011, "Infinity Burial Project", "Jae Rhim Lee", "TEDGlobal 2011", "https://creative-capital.org/projects/infinity-burial-project/",
   "A burial suit seeded with mushrooms trained to decompose the body and break down the toxins it carries, proposing a death that feeds the soil.",
   "一件播有蘑菇菌种的寿衣，菌种被训练来分解遗体及其携带的毒素，提出一种回馈土壤的死亡方式。",
   lenses=["bio", "ecology"], expect="Infinity"),
 # src: https://deweyhagborg.com/projects/stranger-visions ; Wikipedia Heather Dewey-Hagborg (2012-2013); Centre Pompidou holds "Portraits and samples from New York" (2012)
 #      no og:image; explicit 'wall of faces' from the artist's page
 W("rca", "project", 2012, "Stranger Visions", "Heather Dewey-Hagborg", "Heather Dewey-Hagborg", "https://deweyhagborg.com/projects/stranger-visions",
   "3D-printed portraits built from DNA in hair, gum and cigarette ends picked up on New York streets, exposing what our discarded genetic traces reveal.",
   "用纽约街头捡到的头发、口香糖和烟头中的 DNA 生成 3D 打印肖像，揭示我们随手丢下的基因痕迹会暴露什么。",
   lenses=["bio"], classic=True,
   img=[{"url": "https://deweyhagborg.com/media/pages/projects/stranger-visions/d8bb0edf45-1643025614/wall_of_faces.jpg", "kind": "photo", "credit": "© Heather Dewey-Hagborg", "licence": "© Heather Dewey-Hagborg, from the project page", "source": "https://deweyhagborg.com/projects/stranger-visions"}]),
 # src: https://adam.harvey.studio/cvdazzle ("Created 2010", master's thesis, NYU ITP). og:image is in unquoted HTML attrs (probe missed it) -> explicit img
 W("rca", "project", 2010, "CV Dazzle", "Adam Harvey", "Interactive Telecommunications Program, New York University", "https://adam.harvey.studio/cvdazzle",
   "Make-up and hairstyles designed to break face-detection algorithms, turning camouflage against computer vision into a fashion look.",
   "专门用来破坏人脸检测算法的妆容与发型，把对抗计算机视觉的伪装变成一种时尚造型。",
   lenses=["ai"], classic=True,
   img=[{"url": "https://adam.harvey.studio/cvdazzle/cvdazzle-06-copyright-adam-harvey-2020.webp", "kind": "photo", "credit": "© Adam Harvey", "licence": "© Adam Harvey, from the project page", "source": "https://adam.harvey.studio/cvdazzle/"}]),
 # src: https://adam.harvey.studio/stealth-wear/ ("researched and developed during fall 2012 and was first presented at Tank Magazine HQ in London on Jan 17, 2013");
 #      press (Primitive London show, Jan 2013, with Johanna Bloomfield). Image = og poster (HTTP 200)
 W("rca", "artefact", 2013, "Stealth Wear", "Adam Harvey", "London", "https://adam.harvey.studio/stealth-wear/",
   "Hoodie, scarf and burqa in silver-plated fabric that hides the wearer's heat from overhead thermal cameras, a fashion line against drone surveillance.",
   "用镀银面料制成的连帽衫、头巾和罩袍，挡住穿着者的体热，躲避空中热成像，一条对抗无人机监控的服装线。",
   lenses=["policy"],
   img=[{"url": "https://adam.harvey.studio/stealth-wear/stealth-wear-poster.webp", "kind": "photo", "credit": "© Adam Harvey", "licence": "© Adam Harvey, from the project page", "source": "https://adam.harvey.studio/stealth-wear/"}]),
 # src: https://zachblas.info/works/facial-weaponization-suite/ ("Facial Weaponization Suite 2012–14"; Fag Face mask Oct 20, 2012). Seed/Wikipedia say 2011-14; artist's page wins -> 2012.
 #      og:image = masks OK
 W("rca", "project", 2012, "Facial Weaponization Suite", "Zach Blas", "Zach Blas", "https://zachblas.info/works/facial-weaponization-suite/",
   "Amorphous collective masks made from the aggregated face data of many people, worn in protest to refuse biometric recognition and its normative categories.",
   "以许多人的面部数据合成的无定形集体面具，戴着去抗议，拒绝生物识别及其规范化的分类。",
   lenses=["ai", "feminist"], classic=True),
 # src: Wayback 2014-12-31 simonerebaudengo.com/addictedproducts ("Location: Haque design research, London 2012; Role: Graduation project"; video vimeo 41363473 embedded on the page).
 #      The live domain simonerebaudengo.com is now a squatted casino site (the /addictedproducts path still serves an old copy) -> Wayback url.
 W("rca", "project", 2012, "Addicted Products", "Simone Rebaudengo", "Haque Design + Research, London", "https://web.archive.org/web/20141231102536/http://www.simonerebaudengo.com:80/addictedproducts/",
   "Networked toasters that want to be used and move to another home if neglected, a story about objects with their own motives in the internet of things.",
   "联网的烤面包机渴望被使用，若被冷落就搬去别人家，讲述物联网中拥有自身动机的物。",
   lenses=["hci"], expect="Addicted", video={"url": "https://vimeo.com/41363473"}),
 # src: Wayback 2017 mchrbn.net/ethical-things ("Ethical Things 2015 ... Project made with Simone Rebaudengo"; video vimeo 116183361); CreativeApplications project page (2015)
 W("rca", "artefact", 2015, "Ethical Things", "Matthieu Cherubini, Simone Rebaudengo", "Matthieu Cherubini", "https://web.archive.org/web/20170204123742/http://mchrbn.net/ethical-things/",
   "A desk fan that sends each moral dilemma it meets to a crowdsourcing site for an answer, asking whose ethics a smart object should follow.",
   "一台电扇遇到道德两难时，就把问题发到众包网站上求解，追问智能物应该遵循谁的伦理。",
   lenses=["ai", "hci"], expect="Ethical", video={"url": "https://vimeo.com/116183361"}),
 # src: https://bcl.io/ ("Biopresence — Human DNA Trees as Living Memorials. Since 2002"); Wayback 2016 bcl.io/project/biopresence (Shiho Fukuhara, Georg Tremmel; with Joe Davis's DNA Manifold;
 #      NESTA Creative Pioneer Award). Seed said 2004; BCL's own site says since 2002 -> sub "critical". No image found.
 W("critical", "project", 2002, "Biopresence", "Shiho Fukuhara, Georg Tremmel", "BCL", "https://web.archive.org/web/20160614012128/http://bcl.io/project/biopresence/",
   "Human DNA encoded into the DNA of a tree as a 'living memorial', a proposal that turns biotechnology into a new kind of grave.",
   "把人的 DNA 编码进一棵树的 DNA，作为“活的纪念碑”，让生物技术成为一种新的坟墓。",
   lenses=["bio"], expect="bcl"),
 # src: https://bcl.io/ ("Common Flowers/Flower Commons — Culturing and Redistributing the first aesthetic-only GMO. Since 2008"); ZKM entry lists 2009 and an Ars Electronica Hybrid Art honorary mention.
 #      Seed said 2009; BCL's own site says since 2008. Wayback availability API shows common-flowers.org snapshot 2011-06-27 (could not open it: Wayback refused connections). No image found.
 W("rca", "project", 2008, "Common Flowers / Flower Commons", "Shiho Fukuhara, Georg Tremmel (BCL)", "BCL", "https://web.archive.org/web/20110627175146/http://common-flowers.org/",
   "Cloning and releasing Suntory's patented blue GM carnation, the first gene-modified flower sold for looks alone, to ask who owns engineered life.",
   "克隆并散播三得利拥有专利的蓝色转基因康乃馨，这种只为好看而改造的花，借此追问谁拥有被工程化的生命。",
   lenses=["bio"], expect="Flower"),
 # src: https://www.takram.com/projects/shenu-hydrolemic-system (Client documenta, Year 2012; direction Kinya Tagawa); Dezeen 2012-06-07 (dOCUMENTA (13), Kassel). og:image OK
 W("rca", "artefact", 2012, "Shenu: Hydrolemic System", "Takram (Kinya Tagawa, Kotaro Watanabe, et al.)", "dOCUMENTA (13), Kassel", "https://www.takram.com/projects/shenu-hydrolemic-system",
   "Artificial organs that let a body survive on a fraction of today's water, Takram's answer to a brief for a water bottle a century from now.",
   "一组人工器官，让身体只靠如今一小部分的水就能存活，这是 Takram 对“百年后的水瓶”这一命题的回答。",
   lenses=["bio", "ecology"]),
 # src: https://ateliervanlieshout.com/catalogues/slave-city/slavecity/ (AVL's own catalogue page, PDF); dates from Artforum ("Slave City, 2005–2008") and Dezeen ("SLAVECITY 2005 - ongoing").
 #      No og:image on the AVL page.
 W("rca", "project", 2005, "SlaveCity", "Atelier Van Lieshout (Joep van Lieshout)", "Atelier Van Lieshout, Rotterdam", "https://ateliervanlieshout.com/catalogues/slave-city/slavecity/",
   "A model city of 200,000 inmates run for maximum efficiency and profit, a zero-carbon dystopia that pushes rational planning to its cruel end.",
   "一座为 20 万名囚徒设计、以效率和利润最大化运转的模型城市，零碳的反乌托邦，把理性规划推到残酷的尽头。",
   lenses=["city"], expect="SlaveCity", classic=True),
 # src: https://www.e-flux.com/announcements/186438/pinar-yoldasan-ecosystem-of-excess/ (Ernst Schering Foundation, Berlin, 24 Jan - 4 May 2014); Wikipedia "An Ecosystem of Excess".
 #      og:image = speculative organism ('© Pinar Yoldas' caption) OK
 W("rca", "project", 2014, "An Ecosystem of Excess", "Pinar Yoldas", "Ernst Schering Foundation, Berlin", "https://www.e-flux.com/announcements/186438/pinar-yoldasan-ecosystem-of-excess/",
   "Speculative organs and creatures evolved to live on the plastic of the Pacific garbage patch, a natural history for a post-human ocean.",
   "为太平洋垃圾带的塑料而演化出的思辨器官与生物，一部后人类海洋的自然史。",
   lenses=["ecology", "bio"], wiki="An Ecosystem of Excess"),
 # ── from draft_rca1.py
 # --- Auger-Loizeau ---
 # src: Wayback of auger-loizeau.com/projects/robots (2019): "Carnivorous Domestic Entertainment Robots ... 2009"; transmediale archive (node/10844) lists it as "Auger-Loizeau & Zivanovic", transmediale Award 2010 nominee; Material Beliefs (Goldsmiths) 2008 show. Seed name spelling "Aleksandar" kept (transmediale writes "Alexandar").
 # img: images/69.jpg from the capture = flypaper robotic clock, viewed OK.
 W("rca", "artefact", 2009, "Carnivorous Domestic Entertainment Robots", "James Auger, Jimmy Loizeau, Aleksandar Zivanovic", "Auger-Loizeau / Material Beliefs",
   "https://web.archive.org/web/20190724084108/http://www.auger-loizeau.com/projects/robots",
   "Domestic robots that trap flies and mice to feed microbial fuel cells, recasting the robot as a predatory piece of furniture rather than a humanoid helper.",
   "靠捕捉苍蝇和老鼠喂养微生物燃料电池的家用机器人：机器人不再是人形助手，而成了会捕食的家具。",
   lenses=["bio", "ai"], classic=True, expect="Auger",
   img=[{"url": "https://web.archive.org/web/20190724084108im_/http://www.auger-loizeau.com//images/69.jpg", "kind": "photo", "credit": "© Auger-Loizeau", "licence": "© Auger-Loizeau, from the project page", "source": "https://web.archive.org/web/20190724084108/http://www.auger-loizeau.com/projects/robots"}]),
 # src: Wayback auger-loizeau.com/projects/smell (2019): "Smell+ 2009". img: images/57.jpg = annotated diagram of the smell system (58/59 are nude figures, avoided).
 W("rca", "project", 2009, "Smell+", "James Auger, Jimmy Loizeau", "Auger-Loizeau",
   "https://web.archive.org/web/20190724084117/http://www.auger-loizeau.com/projects/smell",
   "Devices for smell blind dates, learning one's own odour and diagnosing illness by scent, built on new research into the most neglected human sense.",
   "嗅觉相亲、辨认自身气味、凭气味诊病的装置，基于对人类最被忽视的感官的新研究。",
   lenses=["bio"], expect="Auger",
   img=[{"url": "https://web.archive.org/web/20190724084117im_/http://www.auger-loizeau.com//images/57.jpg", "kind": "photo", "credit": "© Auger-Loizeau", "licence": "© Auger-Loizeau, from the project page", "source": "https://web.archive.org/web/20190724084117/http://www.auger-loizeau.com/projects/smell"}]),
 # src: Wayback auger-loizeau.com/projects/happylife (2019): "Happylife 2010", with Reyer Zwiggelaar and Bashar Al-Rjoub (Aberystwyth). img: images/141.jpg = the family dial display.
 W("rca", "artefact", 2010, "Happylife", "James Auger, Jimmy Loizeau", "Auger-Loizeau, with Aberystwyth University",
   "https://web.archive.org/web/20190724091852/http://www.auger-loizeau.com/projects/happylife",
   "A family dial that reads each member's emotional state from thermal images of the face and forecasts bouts of misery: passive profiling brought into the home.",
   "一块家庭表盘，用面部热成像读出每个家人的情绪，并预报将来的低落：被动画像进入家中。",
   lenses=["ai"], expect="Auger",
   img=[{"url": "https://web.archive.org/web/20190724091852im_/http://www.auger-loizeau.com//images/141.jpg", "kind": "photo", "credit": "© Auger-Loizeau", "licence": "© Auger-Loizeau, from the project page", "source": "https://web.archive.org/web/20190724091852/http://www.auger-loizeau.com/projects/happylife"}]),
 # src: Wayback auger-loizeau.com/projects/real-prediction-machines (2019): "Real Prediction Machines 2015" (seed said 2014; source wins). img: images/173.jpg = porcelain machines, viewed OK.
 W("rca", "artefact", 2015, "Real Prediction Machines", "James Auger, Jimmy Loizeau", "Auger-Loizeau",
   "https://web.archive.org/web/20190709164504/http://www.auger-loizeau.com/projects/real-prediction-machines",
   "Porcelain domestic devices that use big and small data with machine learning to signal when a specific personal event is approaching.",
   "瓷质家用装置，用大数据、小数据和机器学习，提示某件私人之事正在临近。",
   lenses=["ai"], expect="Auger",
   img=[{"url": "https://web.archive.org/web/20190709164504im_/http://www.auger-loizeau.com//images/173.jpg", "kind": "photo", "credit": "© Auger-Loizeau", "licence": "© Auger-Loizeau, from the project page", "source": "https://web.archive.org/web/20190709164504/http://www.auger-loizeau.com/projects/real-prediction-machines"}]),

 # --- Revital Cohen & Tuur Van Balen ---
 # src: https://www.cohenvanbalen.com/work/life-support ("LIFE SUPPORT 2008", Respiratory Dog, Dialysis Sheep); Revital Cohen's RCA DI graduation project (the duo's site now lists all work under both names). no og; img = ventilation-dog.jpg, viewed OK.
 W("rca", "project", 2008, "Life Support", "Revital Cohen", "Royal College of Art, Design Interactions",
   "https://www.cohenvanbalen.com/work/life-support",
   "Retired racing greyhounds and transgenic sheep proposed as companion life-support devices for patients on ventilators and dialysis.",
   "让退役赛狗和转基因绵羊成为呼吸机与透析病人的陪伴式生命维持“设备”。",
   lenses=["bio"], classic=True,
   img=[{"url": "https://www.cohenvanbalen.com/wp-content/uploads/2012/09/ventilation-dog.jpg", "kind": "photo", "credit": "© Revital Cohen & Tuur Van Balen", "licence": "© Revital Cohen & Tuur Van Balen, from the project page", "source": "https://www.cohenvanbalen.com/work/life-support"}]),
 # src: https://www.cohenvanbalen.com/work/pigeon-dor ("PIGEON D'OR 2010", DNA code to produce lipase in bacteria; scientific collaboration James Chappell; photographs Tuur Van Balen); Tuur Van Balen's RCA DI project. img = 100403_tuur_5D_0082.jpg (pigeons), viewed OK.
 W("rca", "project", 2010, "Pigeon d'Or", "Tuur Van Balen", "Royal College of Art, Design Interactions",
   "https://www.cohenvanbalen.com/work/pigeon-dor",
   "Bacteria engineered to make city pigeons defecate soap, with a pigeon loft for the balcony: synthetic biology aimed at an animal people call vermin.",
   "改造细菌，让城市鸽子排出肥皂，再配一个阳台鸽舍：把合成生物学用在被视为害鸟的动物身上。",
   lenses=["bio", "city"], classic=True,
   img=[{"url": "https://www.cohenvanbalen.com/wp-content/uploads/2012/09/100403_tuur_5D_0082.jpg", "kind": "photo", "credit": "Photo: Tuur Van Balen", "licence": "© Revital Cohen & Tuur Van Balen, from the project page", "source": "https://www.cohenvanbalen.com/work/pigeon-dor"}]),
 # src: https://www.cohenvanbalen.com/work/the-immortal ("THE IMMORTAL 2012", life support machines, HD video). img = Immortal_3186-web-1440.jpg, viewed OK.
 W("rca", "artefact", 2012, "The Immortal", "Revital Cohen, Tuur Van Balen", "Cohen Van Balen",
   "https://www.cohenvanbalen.com/work/the-immortal",
   "Heart-lung machine, dialysis machine, incubator and ventilator wired into a closed loop, keeping one another alive with salt water as blood.",
   "人工心肺机、透析机、保温箱和呼吸机连成闭环，以盐水为血，彼此维持着“生命”。",
   lenses=["bio"],
   img=[{"url": "https://www.cohenvanbalen.com/wp-content/uploads/2012/09/Immortal_3186-web-1440.jpg", "kind": "photo", "credit": "© Revital Cohen & Tuur Van Balen", "licence": "© Revital Cohen & Tuur Van Balen, from the project page", "source": "https://www.cohenvanbalen.com/work/the-immortal"}]),
 # src: https://www.cohenvanbalen.com/work/75-watt ("75 Watt 2013"; assembly/dance at White Horse Electric Factory, Zhongshan, March 2013; choreography Alexander Whitley; collections MoMA and M+). img = 75Watt-1.jpg, viewed OK.
 W("rca", "project", 2013, "75 Watt", "Revital Cohen, Tuur Van Balen", "Cohen Van Balen; White Horse Electric Factory, Zhongshan",
   "https://www.cohenvanbalen.com/work/75-watt",
   "An object made in a Chinese factory whose only function is to choreograph the dance of the workers who assemble it; film and objects in MoMA's collection.",
   "一件在中国工厂生产的物品，唯一功能是为组装它的工人编排舞蹈；影片与物件被 MoMA 收藏。",
   lenses=["chinese", "business"], classic=True,
   img=[{"url": "https://www.cohenvanbalen.com/wp-content/uploads/2013/10/75Watt-1.jpg", "kind": "photo", "credit": "© Revital Cohen & Tuur Van Balen", "licence": "© Revital Cohen & Tuur Van Balen, from the project page", "source": "https://www.cohenvanbalen.com/work/75-watt"}]),
 # src: https://www.cohenvanbalen.com/work/sterile ("Sterile 2014", edition of 45 albino goldfish without reproductive organs; commissioned by Schering Stiftung and The Arts Catalyst). img = IMG_6457-website.jpg (goldfish), viewed OK.
 W("rca", "artefact", 2014, "Sterile", "Revital Cohen, Tuur Van Balen", "Schering Stiftung / The Arts Catalyst",
   "https://www.cohenvanbalen.com/work/sterile",
   "An edition of 45 albino goldfish engineered to hatch without reproductive organs: animals made as objects, outside the biological cycle.",
   "45 条被改造成天生无生殖器官的白化金鱼：被当作物件制造、脱离生命循环的动物。",
   lenses=["bio"],
   img=[{"url": "https://www.cohenvanbalen.com/wp-content/uploads/2015/01/IMG_6457-website.jpg", "kind": "photo", "credit": "© Revital Cohen & Tuur Van Balen", "licence": "© Revital Cohen & Tuur Van Balen, from the project page", "source": "https://www.cohenvanbalen.com/work/sterile"}]),

 # --- Alexandra Daisy Ginsberg ---
 # src: https://www.daisyginsberg.com/work/synthetic-kingdom ("The Synthetic Kingdom: A Natural History of the Synthetic Future", 2009). img = synking-gallery-1.jpg (Vitra installation), viewed OK.
 W("rca", "project", 2009, "The Synthetic Kingdom: A Natural History of the Synthetic Future", "Alexandra Daisy Ginsberg", "Royal College of Art, Design Interactions",
   "https://www.daisyginsberg.com/work/synthetic-kingdom",
   "A natural history of a future shaped by synthetic biology, from gold-making colons to CMYK dental plaque from engineered bacteria.",
   "一部合成生物学所塑造之未来的自然史：会炼金的结肠、由工程菌形成的 CMYK 牙菌斑。",
   lenses=["bio"],
   img=[{"url": "https://www.daisyginsberg.com/img/work/synking-gallery-1.jpg", "kind": "photo", "credit": "Photo: © Vitra Design Museum, Bettina Matthiesen", "licence": "© Alexandra Daisy Ginsberg, from the project page", "source": "https://www.daisyginsberg.com/work/synthetic-kingdom"}]),
 # src: https://www.daisyginsberg.com/work/echromi-living-colour-from-bacteria ("E. chromi 2009. In collaboration with James King & the University of Cambridge iGEM 2009 team"; iGEM 2009 Grand Prize); also Science Gallery Dublin and MoMA Talk to Me (2011). img = echromi-gallery-1.jpg (The Scatalog briefcase), viewed OK.
 W("rca", "project", 2009, "E. chromi", "Alexandra Daisy Ginsberg, James King, University of Cambridge iGEM 2009 team", "University of Cambridge / iGEM 2009",
   "https://www.daisyginsberg.com/work/echromi-living-colour-from-bacteria",
   "Designers worked with the Cambridge iGEM team on E. coli that secrete colours, imagining uses such as faeces coloured to diagnose disease.",
   "设计师与剑桥 iGEM 团队合作研发能分泌颜色的大肠杆菌，并设想用变色粪便诊断疾病等用途。",
   lenses=["bio"], classic=True,
   img=[{"url": "https://www.daisyginsberg.com/img/work/echromi-gallery-1.jpg", "kind": "photo", "credit": "© Alexandra Daisy Ginsberg & James King", "licence": "© Alexandra Daisy Ginsberg, from the project page", "source": "https://www.daisyginsberg.com/work/echromi-living-colour-from-bacteria"}]),
 # src: https://www.daisyginsberg.com/work/growth-assembly ("Growth Assembly 2009. In collaboration with Sascha Pohflepp. Illustrations by Sion Ap Tomos"). img = growth-gallery-8.jpg, viewed OK.
 W("rca", "project", 2009, "Growth Assembly", "Alexandra Daisy Ginsberg, Sascha Pohflepp", "Alexandra Daisy Ginsberg",
   "https://www.daisyginsberg.com/work/growth-assembly",
   "Watercolours of plants engineered to grow the parts of consumer products, for a future in which shipping goods has become unaffordable.",
   "一组水彩：在全球运输变得难以负担的未来，植物被编码去“长出”消费品的零件。",
   lenses=["bio", "ecology"],
   img=[{"url": "https://www.daisyginsberg.com/img/work/growth-gallery-8.jpg", "kind": "photo", "credit": "Photo: Max Schachtner", "licence": "© Alexandra Daisy Ginsberg, from the project page", "source": "https://www.daisyginsberg.com/work/growth-assembly"}]),
 # src: https://www.daisyginsberg.com/work/designing-for-the-sixth-extinction ("2013-2015, commissioned by Science Gallery, Dublin for Grow Your Own... Life After Nature, 2013-14"); Cooper Hewitt holds it (per Wikipedia). img = extinction-gallery-16.jpg (Rewilding lightbox), viewed OK.
 W("rca", "project", 2013, "Designing for the Sixth Extinction", "Alexandra Daisy Ginsberg", "Science Gallery Dublin",
   "https://www.daisyginsberg.com/work/designing-for-the-sixth-extinction",
   "Synthetic organisms with fictional patents, released to do the work of species lost in a mass extinction: conservation by engineering, and its contradictions.",
   "带着虚构专利的合成生物被放归自然，替代大灭绝中消失的物种：以工程来保护，及其中的矛盾。",
   lenses=["bio", "ecology"],
   img=[{"url": "https://www.daisyginsberg.com/img/work/extinction-gallery-16.jpg", "kind": "photo", "credit": "© Alexandra Daisy Ginsberg", "licence": "© Alexandra Daisy Ginsberg, from the project page", "source": "https://www.daisyginsberg.com/work/designing-for-the-sixth-extinction"}]),
 # src: https://www.daisyginsberg.com/work/synthetic-aesthetics-book ("Synthetic Aesthetics: Investigating Synthetic Biology's Designs on Nature by Alexandra Daisy Ginsberg, Jane Calvert, Pablo Schyfter, Alistair Elfick & Drew Endy, The MIT Press, 2014"); Open Library: first_publish_year 2014, ISBN 9780262019996. Not in speculative2.py.
 W("rca", "book", 2014, "Synthetic Aesthetics: Investigating Synthetic Biology's Designs on Nature", "Alexandra Daisy Ginsberg, Jane Calvert, Pablo Schyfter, Alistair Elfick, Drew Endy", "MIT Press",
   "https://www.daisyginsberg.com/work/synthetic-aesthetics-book",
   "Synthetic biologists, artists, designers and social scientists ask what design means when living matter is treated as programmable material.",
   "合成生物学家、艺术家、设计师与社会科学家共同追问：当生命被当作可编程材料时，设计意味着什么。",
   lenses=["bio"], isbn="9780262019996", ol_title="Synthetic Aesthetics",
   img=[{"url": "https://www.daisyginsberg.com/img/work/Synthetic_Aesthetics_crop.jpg", "kind": "cover", "credit": "MIT Press", "licence": "© MIT Press, cover from the author's page", "source": "https://www.daisyginsberg.com/work/synthetic-aesthetics-book"}]),

 # --- Sputniko! ---
 # src: https://sputniko.com/Crowbot-Jenny (title page; JS site); Japan Media Arts Festival, 14th (2010) Art Division Jury Selection "Crowbot Jenny" (j-mediaarts.jp/en/award/single/crowbot-jenny), with Nathan Emery and Nicola Clayton (Cambridge). Seed said 2011 (MoMA Talk to Me show year); JMAF 2010 wins. og:image = film still with the robot crow device, viewed OK.
 W("rca", "video", 2010, "Crowbot Jenny", "Sputniko!", "Royal College of Art, Design Interactions",
   "https://sputniko.com/Crowbot-Jenny",
   "A lonely girl builds a robot crow that speaks rook calls so she can talk with crows: a pop video about animal intelligence and isolation.",
   "孤独少女造出会发出秃鼻乌鸦叫声的机器乌鸦，与乌鸦对话：一支关于动物智能与孤独的流行影像。",
   lenses=["feminist"], trusted=True),
 # src: https://sputniko.com/The-Moonwalk-Machine (page title "The Moonwalk Machine - Selena's Step", JS site, title confirmed by probe); ZKM https://zkm.de/en/sputniko: "The Moonwalk Machine – Selena's Step (2013)". og:image = video still, viewed OK.
 W("rca", "video", 2013, "The Moonwalk Machine – Selena's Step", "Sputniko!", "Sputniko!",
   "https://sputniko.com/The-Moonwalk-Machine",
   "A science-geek girl rigs a lunar rover with a high heel to leave the first female footprints on the Moon.",
   "一个理科少女给月球车装上高跟鞋，要在月面留下第一串女性的足迹。",
   lenses=["feminist", "space"], trusted=True),
 # src: V&A https://collections.vam.ac.uk/item/O1409017/tranceflora/ ("Tranceflora 2015 (made)"; "'Tranceflora - Amy's Glowing Silk' was commissioned by Gucci, first shown at the Gucci Gallery, Tokyo, in 2015"; silk from NIAS, woven by HOSOO, ensemble designed by Masaya Kushino). sputniko.com has no page (404). V&A page has no og:image: image comes from MIT Media Lab project page if needed.
 W("rca", "artefact", 2015, "Tranceflora – Amy's Glowing Silk", "Sputniko!, Masaya Kushino, HOSOO, National Institute of Agrobiological Sciences", "Gucci Gallery, Tokyo; V&A collection",
   "https://collections.vam.ac.uk/item/O1409017/tranceflora/",
   "A dress of glowing silk from silkworms given jellyfish and coral genes, told as a love story: transgenic craft as fashion.",
   "用植入水母与珊瑚基因的蚕吐出的发光丝织成礼服，讲一个爱情故事：作为时装的转基因工艺。",
   lenses=["bio", "feminist"], expect="Tranceflora"),

 # --- Thomas Thwaites ---
 # src: https://www.thomasthwaites.com/the-toaster-project/ ; Wikipedia "Thomas Thwaites (designer)": nine-month project for his RCA Design Interactions MA, completed 2009; book Princeton Architectural Press 2011. img = Toaster_Project1 (Photo: Daniel Alexander), the toaster itself, viewed OK.
 W("rca", "project", 2009, "The Toaster Project", "Thomas Thwaites", "Royal College of Art, Design Interactions",
   "https://www.thomasthwaites.com/the-toaster-project/",
   "One person tries to build a cheap electric toaster from scratch, smelting iron and making plastic, and shows how much a global supply chain hides.",
   "一个人从零开始造一台廉价电烤面包机，自己炼铁、做塑料，暴露出全球供应链所遮蔽的一切。",
   lenses=["ecology", "business"], classic=True,
   img=[{"url": "https://www.thomasthwaites.com/folio5/wp-content/uploads/2010/10/Toaster_Project1-PhotoCredit-Daniel_Alexanderx630.jpg", "kind": "photo", "credit": "Photo: Daniel Alexander", "licence": "© Thomas Thwaites, from the project page", "source": "https://www.thomasthwaites.com/the-toaster-project/"}]),
 # src: https://www.thomasthwaites.com/policing-genes/ (commissioned by EPSRC for the IMPACT! project with UCL Centre for Security & Crime Science; IMPACT! exhibition RCA 2010 per superflux.in 5th Dimensional Camera page; page comments from Nov 2010). Seed "2010?" confirmed by those. img = Police_bees (police surveillance hive), viewed OK.
 W("rca", "project", 2010, "Policing Genes", "Thomas Thwaites", "EPSRC IMPACT! exhibition, Royal College of Art",
   "https://www.thomasthwaites.com/policing-genes/",
   "Police beehives sample pollen to catch garden plants genetically modified by amateurs to make drugs: a near future of genetic crime.",
   "警方蜂箱采集花粉，揪出被业余者改基因来产毒品的园艺植物：基因犯罪的近未来。",
   lenses=["bio", "policy"],
   img=[{"url": "https://www.thomasthwaites.com/folio5/wp-content/uploads/2010/09/Police_bees_progressivejpg_840x630.jpg", "kind": "photo", "credit": "Photo: Theo Cook", "licence": "© Thomas Thwaites, from the project page", "source": "https://www.thomasthwaites.com/policing-genes/"}]),

 # --- Superflux (Anab Jain, Jon Ardern) ---
 # src: https://superflux.in/work/5th-dimensional-camera/ ("Commissioner EPSRC, RCA Design Interactions, Nesta. Year 2010"; produced for IMPACT! 2010; shown in MoMA Talk to Me 2011). og:image = the camera, viewed OK.
 W("rca", "artefact", 2010, "5th Dimensional Camera", "Superflux (Anab Jain, Jon Ardern)", "EPSRC IMPACT!, Royal College of Art",
   "https://superflux.in/work/5th-dimensional-camera/",
   "A fictional camera that captures glimpses of parallel universes, made with quantum-computing researchers as a metaphor for their work.",
   "一台能拍下平行宇宙片段的虚构相机，与量子计算研究者合作，作为他们研究的隐喻。",
   groups=["superflux"]),
 # src: https://superflux.in/work/song-of-the-machine/ ("Commissioner Science Gallery and Trinity College, Dublin. Year 2011. Team Anab Jain, Jon Ardern, Justin Pickard. Partners Dr. Patrick Degenaar, Newcastle University"). og:image is a bear-mask still, not the device: img = Device.jpg (headset), viewed OK.
 W("rca", "project", 2011, "Song of the Machine", "Superflux (Anab Jain, Jon Ardern, Justin Pickard)", "Science Gallery, Trinity College Dublin",
   "https://superflux.in/work/song-of-the-machine/",
   "A film and headset imagining life after optogenetics restores sight: a modified eye that can see colour beyond human range, and what that changes.",
   "一部影片与一个头戴设备，设想光遗传学恢复视力之后的生活：经改造的眼睛看见人类视域之外的色彩。",
   lenses=["bio"], classic=True, groups=["superflux"], og=False,
   img=[{"url": "https://superflux.in/img/2017/01/Device.jpg", "kind": "photo", "credit": "© Superflux", "licence": "© Superflux, from the project page", "source": "https://superflux.in/work/song-of-the-machine/"}]),
 # src: https://superflux.in/work/open-informant/ ("Commissioner Wearable Futures, Ravensbourne. Year 2013. Team Jon Ardern, Yosuke Ushigome, Anab Jain"). og:image = the badge worn, viewed OK.
 W("rca", "artefact", 2013, "Open Informant", "Superflux (Jon Ardern, Yosuke Ushigome, Anab Jain)", "Wearable Futures, Ravensbourne",
   "https://superflux.in/work/open-informant/",
   "A wearable e-ink badge that displays the words in your phone traffic that state surveillance looks for, turning the body into a protest sign.",
   "一枚电子墨水胸牌，显示你手机通讯中会被国家监控捕捉的词，让身体成为抗议标语。",
   lenses=["policy"], groups=["superflux"]),
 # src: https://superflux.in/work/drones/ ("DRONE AVIARY. Commissioner Arts Council England. Year 2015"; shown at V&A 'All of This Belongs to You', April-July 2015). og:image = traffic drone over street, viewed OK.
 W("rca", "project", 2015, "Drone Aviary", "Superflux (Anab Jain, Jon Ardern)", "Arts Council England; V&A, London",
   "https://superflux.in/work/drones/",
   "A flock of working drones, from traffic enforcer to advertising drone, with a film from a drone's point of view on how they shape city life.",
   "一群“干活”的无人机，从交通执法到流动广告，配一部以无人机视角拍摄的影片，看它们如何塑造城市生活。",
   lenses=["city", "ai", "policy"], classic=True, groups=["superflux"]),

 # --- Burton Nitta ---
 # src: http://www.burtonnitta.co.uk/RepublicOfSalivation.html ("Republic of Salivation, 2011"; installation at Stroom Den Haag, 2012). no og; img = SalivationBurtonNitta1.jpg (mouth in a dish), viewed OK.
 W("rca", "project", 2011, "Republic of Salivation", "Michael Burton, Michiko Nitta (Burton Nitta)", "Stroom Den Haag",
   "http://www.burtonnitta.co.uk/RepublicOfSalivation.html",
   "In a future of food shortage, a state rations engineered crops by labour class and its citizens adapt their bodies and saliva to digest them.",
   "粮食短缺的未来，国家按劳动阶层配给改良作物，公民改造身体和唾液来消化它们。",
   lenses=["bio", "policy"], groups=["burton-nitta"],
   img=[{"url": "http://www.burtonnitta.co.uk/RepublicOfSalivation/SalivationBurtonNitta1.jpg", "kind": "photo", "credit": "© Burton Nitta", "licence": "© Burton Nitta, from the project page", "source": "http://www.burtonnitta.co.uk/RepublicOfSalivation.html"}]),

 # --- Susana Soares ---
 # src: http://www.susanasoares.com/index.php?id=52 ("Bee's 2007 - 2009 Designer: Susana Soares"; Face object, prototype 2007, glass); MoMA Design and the Elastic Mind (2008) showed the 2007 prototypes. Seed title "Bee's" kept as on her site. img = 01-b-face-object-b-copy_04.jpg (woman exhaling into glass object), viewed OK.
 W("rca", "artefact", 2007, "Bee's", "Susana Soares", "Royal College of Art, Design Interactions",
   "http://www.susanasoares.com/index.php?id=52",
   "Blown-glass objects in which trained bees detect illness or pregnancy from a person's breath, proposing insects as diagnostic partners.",
   "吹制玻璃器皿，里面受训的蜜蜂从人的呼吸中嗅出疾病或怀孕：让昆虫成为诊断伙伴。",
   lenses=["bio"], classic=True, expect="Soares",
   img=[{"url": "http://www.susanasoares.com/uploads/pics/01-b-face-object-b-copy_04.jpg", "kind": "photo", "credit": "© Susana Soares", "licence": "© Susana Soares, from the project page", "source": "http://www.susanasoares.com/index.php?id=52"}]),
 # src: http://www.susanasoares.com/index.php?id=41 ("Pathogen Hunter 2010. Designers: Susana Soares & Mikael Metthey"; IMPACT! Exhibition, RCA 2010). img = 02-12-PH.jpg (bristle tool), viewed OK.
 W("rca", "artefact", 2010, "Pathogen Hunter", "Susana Soares, Mikael Metthey", "EPSRC IMPACT! exhibition, Royal College of Art",
   "http://www.susanasoares.com/index.php?id=41",
   "Self-monitoring tools for a future in which people hunt the bacteria on their own skin and surfaces, built with microbiologists for IMPACT!.",
   "为一个人人自行“猎捕”皮肤与物体表面细菌的未来设计的自我监测工具，与微生物学家合作完成。",
   lenses=["bio"], expect="Soares",
   img=[{"url": "http://www.susanasoares.com/uploads/pics/02-12-PH.jpg", "kind": "photo", "credit": "© Susana Soares, Mikael Metthey", "licence": "© Susana Soares, from the project page", "source": "http://www.susanasoares.com/index.php?id=41"}]),
 # src: http://www.susanasoares.com/index.php?id=79 ("Insects au gratin 2011 - ongoing"; insect flour by Dr Kenneth Spears, LSBU; 3D printing with Dr Peter Walters, UWE; EDIBLE 2012, Science Gallery Dublin). img = 01-overview_04.jpg, viewed OK.
 W("rca", "project", 2011, "Insects au Gratin", "Susana Soares", "Science Gallery Dublin (EDIBLE, 2012)",
   "http://www.susanasoares.com/index.php?id=79",
   "Insect flour 3D-printed into appetising shapes, testing whether eating insects could help with the world's food problems.",
   "把昆虫粉 3D 打印成诱人的形状，试探吃昆虫能否缓解世界粮食问题。",
   lenses=["ecology"], expect="Soares",
   img=[{"url": "http://www.susanasoares.com/uploads/pics/01-overview_04.jpg", "kind": "photo", "credit": "© Susana Soares", "licence": "© Susana Soares, from the project page", "source": "http://www.susanasoares.com/index.php?id=79"}]),

 # --- Material Beliefs (Goldsmiths, with RCA alumni) ---
 # src: https://research.gold.ac.uk/id/eprint/2316/ ("Beaver, Jacob; Pennington, Sarah; and Kerridge, Tobie, eds. 2009. Material Beliefs. London: Goldsmiths, University of London / Interaction Research Studio. ISBN 1904158951"; EPSRC-funded two-year project). No image: typographic card.
 W("rca", "book", 2009, "Material Beliefs", "Jacob Beaver, Tobie Kerridge, Sarah Pennington (eds.)", "Goldsmiths, University of London / Interaction Research Studio",
   "https://research.gold.ac.uk/id/eprint/2316/",
   "Record of a two-year EPSRC project that paired designers with bioengineers to build prototypes for public debate on biomedical and cybernetic research.",
   "一个两年期 EPSRC 项目的记录：设计师与生物工程师合作制作原型，引发公众对生物医学与控制论研究的讨论。",
   lenses=["bio"], isbn="1904158951", groups=["material-beliefs"]),

 # --- Noam Toran, Onkar Kular, Keith R. Jones ---
 # src: http://noamtoran.com/NT2009/projects/desire-management ("Desire Management 2005, Film shot on 16mm and HD"; five sequences); TMDb/IMDb: Raindance premiere 28 Sep 2005. img = images/73.jpg (still), viewed OK.
 W("rca", "film", 2005, "Desire Management", "Noam Toran", "Raindance Film Festival, London",
   "http://noamtoran.com/NT2009/projects/desire-management",
   "Five short scenes in which bespoke home appliances serve alienated people's private, unorthodox desires: the home as the last private frontier.",
   "五段短片：定制家电满足疏离之人私密而离经叛道的欲望，家成了最后的私人疆域。",
   classic=True, expect="Toran",
   img=[{"url": "http://noamtoran.com/NT2009/images/73.jpg", "kind": "photo", "credit": "© Noam Toran", "licence": "© Noam Toran, from the project page", "source": "http://noamtoran.com/NT2009/projects/desire-management"}]),
 # src: http://noamtoran.com/NT2009/projects/the-macguffin-library ("The MacGuffin Library 2008 ... In collaboration with Onkar Kular and Keith R. Jones"; commissioned for "Wouldn't it be Nice", Somerset House 2008; CNAP collection). img = images/94.jpg (Goebbels's Teapot), viewed OK.
 W("rca", "artefact", 2008, "The MacGuffin Library", "Noam Toran, Onkar Kular, Keith R. Jones", "Somerset House, London ('Wouldn't it be Nice', 2008)",
   "http://noamtoran.com/NT2009/projects/the-macguffin-library",
   "Black resin objects for invented films, each the plot device of a counterfactual story, such as Goebbels's teapot in an occupied Buckingham Palace.",
   "为虚构电影制作的黑色树脂物件，每件都是一段反事实故事的“麦高芬”，如被占领的白金汉宫里戈培尔的茶壶。",
   expect="Toran",
   img=[{"url": "http://noamtoran.com/NT2009/images/94.jpg", "kind": "photo", "credit": "Photo: Sylvain Deleu", "licence": "© Noam Toran, from the project page", "source": "http://noamtoran.com/NT2009/projects/the-macguffin-library"}]),
 # src: http://noamtoran.com/NT2009/projects/i-cling-to-virtue ("I Cling to Virtue 2010 ... commissioned and exhibited at the V&A ... In collaboration with Onkar Kular and Keith R. Jones"; V&A installation Sept 2010). Seed credited Kular alone; source gives all three. img = images/179.jpg (V&A installation), viewed OK.
 W("rca", "exhibition", 2010, "I Cling to Virtue", "Noam Toran, Onkar Kular, Keith R. Jones", "Victoria and Albert Museum, London",
   "http://noamtoran.com/NT2009/projects/i-cling-to-virtue",
   "Objects, stories and films from the archive of a fictional East London family of Jewish and Sikh descent, a history told in fragments.",
   "一个虚构的东伦敦犹太-锡克混血家族的档案：物件、短篇与影片，以碎片讲述一个世纪。",
   expect="Toran",
   img=[{"url": "http://noamtoran.com/NT2009/images/179.jpg", "kind": "photo", "credit": "Photo: David Spero", "licence": "© Noam Toran, from the project page", "source": "http://noamtoran.com/NT2009/projects/i-cling-to-virtue"}]),

 # --- Julijonas Urbonas ---
 # src: https://www.julijonasurbonas.lt/projects/euthanasia-coaster ("Euthanasia Coaster (2010) is a hypothetic death machine in the form of a roller coaster"; server returns an HTML fragment with an empty <title>, opened and confirmed); Wikipedia "Euthanasia Coaster": concept 2010, Urbonas then a PhD candidate in RCA Design Interactions, first shown Science Gallery HUMAN+ 2012. Wikipedia lead image is a track-profile SVG; explicit img = scale model photo from his site (1-1440x), viewed OK.
 W("rca", "artefact", 2010, "Euthanasia Coaster", "Julijonas Urbonas", "Royal College of Art, Design Interactions",
   "https://www.julijonasurbonas.lt/projects/euthanasia-coaster",
   "A hypothetical roller coaster engineered to kill its rider humanely through sustained high g-force, a provocation about design, euphoria and death.",
   "一座假想的过山车，用持续的高 G 力以“人道”方式结束乘客生命：关于设计、快感与死亡的挑衅。",
   classic=True, wiki="Euthanasia Coaster", trusted=True,
   img=[{"url": "https://www.julijonasurbonas.lt/media/pages/projects/euthanasia-coaster/b678eb7df8-1793186048/1-1440x-q80.jpg", "kind": "photo", "credit": "Photo: Aistė Valiūtė, Daumantas Plechavičius", "licence": "© Julijonas Urbonas, from the project page", "source": "https://www.julijonasurbonas.lt/projects/euthanasia-coaster"}]),

 # --- Marguerite Humeau ---
 # src: https://margueritehumeau.com/exhibitions/the-opera-of-prehistoric-creatures/ ("Royal College of Art, London, 1 January 2011 - 31 December 2012"; exhibitions list: "THE OPERA OF PREHISTORIC CREATURES, Royal College of Art, GB, 2011"); Wikipedia: series 2011-2012, began as RCA graduation project. Seed "Proposal for Resuscitating Prehistoric Creatures" is a Dezeen headline, not her title. og:image = Ambulocetus larynx sculpture, viewed OK.
 W("rca", "project", 2011, "The Opera of Prehistoric Creatures", "Marguerite Humeau", "Royal College of Art, Design Interactions",
   "https://margueritehumeau.com/exhibitions/the-opera-of-prehistoric-creatures/",
   "Reconstructed larynxes of a mammoth, a walking whale and other extinct creatures sound their lost voices in an installation-opera, built with palaeontologists.",
   "与古生物学家合作，重建猛犸、陆行鲸等灭绝生物的喉部，在装置歌剧中让失落的声音再次响起。",
   lenses=["bio"]),

 # --- Ai Hasegawa ---
 # src: Wayback of aihasegawa.info/i-wanna-deliver-a-dolphin (2026 capture; works list "I Wanna Deliver a Dolphin… 2013"; credits Dolphin Robot Masamichi Hayashi, actress Yuria Fujino, camera Hiromitsu Murakami); Core77 Design Awards 2014 runner-up. Seed "2011-13": site says 2013. The site's og:image looks AI-generated and is NOT used: img = placenta model photo, viewed OK.
 W("rca", "project", 2013, "I Wanna Deliver a Dolphin…", "Ai Hasegawa", "Royal College of Art, Design Interactions",
   "https://web.archive.org/web/20260124183627/https://aihasegawa.info/i-wanna-deliver-a-dolphin",
   "A woman could gestate and give birth to an endangered Maui's dolphin through a synthetic placenta: a proposal about reproduction, ecology and desire.",
   "借助合成胎盘，让女性孕育并产下濒危的毛伊海豚：关于生育、生态与欲望的提议。",
   lenses=["feminist", "bio", "ecology"], classic=True, og=False,
   img=[{"url": "https://cdn.myportfolio.com/178bb2ff1798d7bc7ce1b636a61cf153/2c9e0040-4b54-494d-b096-773079b42a25_rw_1200.jpg?h=b343917a6fe2a2b4a5aa508af02dd5e5", "kind": "photo", "credit": "© Ai Hasegawa", "licence": "© Ai Hasegawa, from the project page", "source": "https://web.archive.org/web/20260124183627/https://aihasegawa.info/i-wanna-deliver-a-dolphin"}]),
 # src: Wayback of aihasegawa.info/impossible-baby-case-01-asako-moriga (2025 capture; "(Im)possible Baby, Case 01: Asako & Moriga 2015"; collaborators Asako Makimura & Moriga; production adviser Sputniko!; NHK documentary Oct 2015). og is a 202px thumb: img = family picnic image, viewed OK.
 W("rca", "project", 2015, "(Im)possible Baby, Case 01: Asako & Moriga", "Ai Hasegawa", "MIT Media Lab, Design Fiction Group; NHK",
   "https://web.archive.org/web/20251211030836/https://aihasegawa.info/impossible-baby-case-01-asako-moriga",
   "From the genetic data of a real lesbian couple, a simulation of the children they might have through iPS-cell reproduction, shown as family photos.",
   "根据一对真实女同伴侣的基因数据，模拟她们借 iPS 细胞技术可能生下的孩子，并做成全家福。",
   lenses=["feminist", "bio"], og=False,
   img=[{"url": "https://cdn.myportfolio.com/178bb2ff1798d7bc7ce1b636a61cf153/009cd71c-0c01-4310-a305-72362345001b_rw_1200.jpg?h=66b07fbf65afcfa5d36db5e0f34dc504", "kind": "photo", "credit": "© Ai Hasegawa", "licence": "© Ai Hasegawa, from the project page", "source": "https://web.archive.org/web/20251211030836/https://aihasegawa.info/impossible-baby-case-01-asako-moriga"}]),

 # --- Jaemin Paik ---
 # src: Wayback of design-interactions.rca.ac.uk/jaemin-paik/when-we-all-live-150 (captured 2012-10-01; "Jaemin Paik, Second Year, When We All Live To 150"; same cohort as Revell, whose RCA show was 2012). jaeminpaik.com is squatted. No image on capture that loads (imagecache 404 in Wayback); vimeo 44142243 is the linked research documentary, not verified as the project film, so not used.
 W("rca", "project", 2012, "When We All Live To 150", "Jaemin Paik", "Royal College of Art, Design Interactions",
   "https://web.archive.org/web/20121001015048/http://www.design-interactions.rca.ac.uk/jaemin-paik/when-we-all-live-150",
   "If people live to 150, family becomes a series of renewable contracts: the story of 75-year-old Moyra moving into a new 'two-generation' family.",
   "若人能活到 150 岁，家庭就成了可续签的合同：75 岁的 Moyra 加入新“两代家庭”的故事。",
   lenses=["policy"], expect="150"),

 # --- Zoe Papadopoulou & Cathrine Kramer ---
 # src: Wayback of design-interactions.rca.ac.uk/zoe-papadopoulou/cloud-project-collaboration-cathrine-kramer (captured 2012-07-19; "Zoe Papadopoulou 2007/9. The Cloud Project (in collaboration with Cathrine Kramer)", made for the launch of their Ice-Cream Van). Year 2009 = end of her 2007/9 cohort, matches seed. Images in the capture 404.
 W("rca", "project", 2009, "The Cloud Project", "Zoe Papadopoulou, Cathrine Kramer", "Royal College of Art, Design Interactions",
   "https://web.archive.org/web/20120719062358/http://www.design-interactions.rca.ac.uk/zoe-papadopoulou/cloud-project-collaboration-cathrine-kramer",
   "Experiments in making clouds snow ice cream, a playful take on nanotechnology and planetary-scale engineering of the weather.",
   "让云朵下起冰淇淋雪的实验，以游戏方式回应纳米技术和行星尺度的天气工程。",
   lenses=["ecology", "play"], expect="Cloud"),

 # --- Center for Genomic Gastronomy ---
 # src: https://genomicgastronomy.com/work/2010-2/glowing-sushi/ (WORK > 2010 > Glowing Sushi; uses the GloFish, "the first genetically engineered animal you can buy"); About page: founded 2010 by Zack Denfeld and Cathrine Kramer. No og: img = GlowingSushi-grid-cropped (stills of the cooking show), viewed OK.
 W("rca", "video", 2010, "Glowing Sushi", "Center for Genomic Gastronomy (Zack Denfeld, Cathrine Kramer)", "Center for Genomic Gastronomy",
   "https://genomicgastronomy.com/work/2010-2/glowing-sushi/",
   "A cooking show that turns the GloFish, the first genetically engineered pet on sale, into sushi, asking where engineered animals end up in the food chain.",
   "一档烹饪节目，把首个公开出售的转基因宠物 GloFish 做成寿司，追问工程动物会进入食物链的哪一环。",
   lenses=["bio"], groups=["genomic-gastronomy"],
   img=[{"url": "https://genomicgastronomy.com/wp-content/uploads/2010/08/GlowingSushi-grid-cropped-620x360.jpg", "kind": "screenshot", "credit": "© Center for Genomic Gastronomy", "licence": "© Center for Genomic Gastronomy, from the project page", "source": "https://genomicgastronomy.com/work/2010-2/glowing-sushi/"}]),

 # --- Tobias Revell ---
 # src: https://tobiasrevell.com/88-7-Stories-From-The-First-Transnational-Traders-2012-07 ("On exhibition at the RCA graduation show 2012"; HMKV Dortmund). og:image = red icebreaker on ice, viewed OK.
 W("rca", "project", 2012, "88.7; Stories From The First Transnational Traders", "Tobias Revell", "Royal College of Art, Design Interactions",
   "https://tobiasrevell.com/88-7-Stories-From-The-First-Transnational-Traders-2012-07",
   "In the 2040s an icebreaker circling the Arctic at 88.7 degrees north trades with every market at once, and the risk rewires its traders' brains.",
   "2040 年代，一艘在北纬 88.7 度环绕北极的破冰船同时与全球市场交易，风险改写了交易员的大脑。",
   lenses=["business"]),
 # src: https://tobiasrevell.com/New-Mumbai-2012-07 (New Mumbai - 2012-07; documentary; RCA MA Design Interactions 2012 per RCA profile in search results). og:image = fungal growth on Dharavi building, viewed OK.
 W("rca", "film", 2012, "New Mumbai", "Tobias Revell", "Royal College of Art, Design Interactions",
   "https://tobiasrevell.com/New-Mumbai-2012-07",
   "A mock documentary in which refugees in Dharavi turn smuggled engineered fungi into infrastructure for heat, light and building, and a new micro-economy.",
   "一部伪纪录片：达拉维的难民把走私来的工程真菌变成供热、照明与建材的基础设施，形成新的微经济。",
   lenses=["bio", "city"]),
 # ── from draft_rca2.py
 # ───── Nelly Ben Hayoun
 # src: Wayback of nellyben.com/projects/the-soyuz-chair-2 (2012): "2009", "developed in collaboration with the astronaut Jean Pierre Haigneré";
 #      RCA DI page design-interactions.rca.ac.uk/nelly-ben-hayoun (2007/9) lists The Soyuz Chair; Wikipedia (Nelly Ben Hayoun-Stépanian) shows it 2010 Cube Gallery Manchester.
 #      page has no og:image -> explicit img (photo of the chair, Nick Ballon), checked 200 image/jpeg 940x468.
 W("rca", "artefact", 2009, "The Soyuz Chair", "Nelly Ben Hayoun", "Royal College of Art, Design Interactions",
   "https://web.archive.org/web/20120715015622/http://www.nellyben.com/projects/the-soyuz-chair-2/",
   "An armchair that replays the three stages of a Soyuz rocket launch in the living room, made with astronaut Jean-Pierre Haigneré.",
   "在客厅里重演联盟号火箭发射三个阶段的扶手椅，与宇航员 Jean-Pierre Haigneré 合作完成。",
   lenses=["space", "play"], classic=True,
   img=[{"url": "https://web.archive.org/web/20120715015622im_/http://www.nellyben.com/wp-content/uploads/2011/10/SoyuzChair-credit-photo-N-copy-940x468.jpg",
         "kind": "photo", "credit": "Photo: Nick Ballon / © Nelly Ben Hayoun", "licence": "© Nelly Ben Hayoun, from the project page",
         "source": "https://web.archive.org/web/20120715015622/http://www.nellyben.com/projects/the-soyuz-chair-2/"}]),
 # src: Wayback of nellyben.com/projects/super-k-sonic-booooum (2011): "Super K Sonic Boooum by Nelly Ben Hayoun - 2009 Produced by Shunt",
 #      4–14 November 2009, SHUNT Lounge, London Bridge; physicists Dave Wark (Imperial), Ben Still (QMUL); Wikipedia agrees (2009, SHUNT).
 #      IMAGE MISSING: no og:image; the archived photo (Nick Ballon) returns 404 from Wayback. Needs an image or drop the thumbnail.
 W("rca", "project", 2009, "Super K Sonic Booooum", "Nelly Ben Hayoun", "SHUNT, London",
   "https://web.archive.org/web/20111028214415/http://www.nellyben.com:80/projects/super-k-sonic-booooum/",
   "A walk-in model of Japan's Super-Kamiokande neutrino detector, toured by dinghy with working physicists, that turns particle physics into a sound-and-light experience.",
   "按比例重建日本超级神冈中微子探测器，观众与物理学家同乘小艇游览，把粒子物理变成声光体验。",
   lenses=["play"]),
 # src: Wayback of nellyben.com/projects/the-other-volcano (2011): "The Other Volcano by Nelly Ben Hayoun - September 2010";
 #      credits: Austin Houldsworth (explosive designer), Nick Ballon (photography), Dr Carina Fearnley (volcanologist). Image checked: volcano erupting on a red carpet.
 W("rca", "artefact", 2010, "The Other Volcano", "Nelly Ben Hayoun, with Austin Houldsworth", "Nelly Ben Hayoun Studio",
   "https://web.archive.org/web/20111121114223/http://www.nellyben.com/projects/the-other-volcano/",
   "A semi-domesticated volcano that erupts in people's living rooms, bringing a violent natural process into the home as entertainment.",
   "在客厅里喷发的“半驯化”火山，把剧烈的自然过程变成家中的娱乐。",
   lenses=["ecology", "play"],
   img=[{"url": "https://web.archive.org/web/20111121114223im_/http://www.nellyben.com/wp-content/uploads/2011/10/FINAL-the-other-volcano-2-copy-940x468.jpg",
         "kind": "photo", "credit": "Photo: Nick Ballon / © Nelly Ben Hayoun", "licence": "© Nelly Ben Hayoun, from the project page",
         "source": "https://web.archive.org/web/20111121114223/http://www.nellyben.com/projects/the-other-volcano/"}]),
 # src: Wikipedia "International Space Orchestra" (lead image: the orchestra at NASA Ames vacuum chambers, 6 Sep 2012) and
 #      "Nelly Ben Hayoun-Stépanian": "created and assembled over the summer of 2012"; feature film premiered IFFR Jan 2013.
 #      UAL Research Online record (Ben Hayoun 2013) lists credits: musical director Evan Price, Gorillaz' Michael Smith. Seed said 2012–13: first performance 2012.
 W("rca", "project", 2012, "International Space Orchestra", "Nelly Ben Hayoun", "NASA Ames Research Center / SETI Institute",
   "https://ualresearchonline.arts.ac.uk/id/eprint/9535/",
   "An orchestra of space scientists from NASA Ames and the SETI Institute, assembled to perform an opera about a failed Moon landing.",
   "由 NASA Ames 与 SETI 研究所的航天科学家组成的乐团，为一部关于登月失败的歌剧而组建。",
   lenses=["space"], classic=True, wiki="International Space Orchestra", expect="Orchestra",
   video={"url": "https://vimeo.com/57863847"}),
 # src: British Council UK Films Database (Director/Screenwriter Nelly Ben Hayoun, Producer Lisa James, 67 min, Year 2015, SXSW 2015 world premiere);
 #      film's own site disasterplayground.com (© 2014 Nelly Ben Hayoun Studio; no og:image). Wikipedia: 2015 feature, SXSW 2015.
 #      img = the official poster on the British Council page (checked: title artwork, 576x325).
 W("rca", "film", 2015, "Disaster Playground", "Nelly Ben Hayoun (director)", "Nelly Ben Hayoun Studio / SXSW",
   "https://disasterplayground.com/",
   "A documentary on the scientists and astronauts who plan for an asteroid striking Earth, and on how such disasters are rehearsed and staged.",
   "纪录片，关注为小行星撞地球做预案的科学家与宇航员，以及灾难如何被演练和上演。",
   lenses=["space", "policy"],
   img=[{"url": "https://filmsandfestivals.britishcouncil.org/storage/project/images/DisasterPlayground.jpg",
         "kind": "photo", "credit": "© Nelly Ben Hayoun Studio", "licence": "© Nelly Ben Hayoun Studio, official poster",
         "source": "https://filmsandfestivals.britishcouncil.org/projects/disaster-playground"}]),

 # ───── David Benqué
 # src: https://davidbenque.com/projects/acoustic-botany/ ("2010 C-Type prints and video"; advisors Christina Agapakis, Kirsten Jensen, James Chappell;
 #      shown Z33, V&A London Design Festival, Wellcome "What If…"). Benqué's RCA DI graduation work; og:image = gourd-like sounding plants OK.
 W("rca", "project", 2010, "Acoustic Botany", "David Benqué", "Royal College of Art, Design Interactions",
   "https://davidbenque.com/projects/acoustic-botany/",
   "A garden of plants engineered by synthetic biology to make music, from sounding galls to rhythm-chewing bugs, as a test of designing living things for pleasure.",
   "用合成生物学改造植物来奏乐的花园，从会发声的虫瘿到按节奏啃食的昆虫，设想为愉悦而设计生命。",
   lenses=["bio"], classic=True),
 # src: https://davidbenque.com/projects/fabulous-fabbers/ ("2010", commissioned by EPSRC & RCA for the Impact! exhibition, with the 3D MINTEGRATION team,
 #      Heriot-Watt); og:image = model of a circus-tent factory OK.
 W("rca", "project", 2010, "Fabulous Fabbers", "David Benqué", "Impact! exhibition, Royal College of Art / EPSRC",
   "https://davidbenque.com/projects/fabulous-fabbers/",
   "Local, disposable 3D-printing factories imagined as street stalls, circus tents and caravans, including a stall that prints a working copy of itself.",
   "把本地化、一次性的 3D 打印工厂想象成街头摊位、马戏帐篷和大篷车，其中一个摊位能打印出自己的副本。",
   lenses=["business", "city"]),
 # src: https://davidbenque.com/projects/the-new-weathermen/ ("2014 … Models, Publication and Flag", commissioned by Design Interactions Research as part of
 #      Blueprints for the Unknown; shown Z33 Future Fictions, V2_, Science Gallery Dublin, Ars Electronica). Seed said 2013: source says 2014. og:image = flag and test rigs OK.
 W("rca", "project", 2014, "The New Weathermen", "David Benqué", "Design Interactions Research, Royal College of Art",
   "https://davidbenque.com/projects/the-new-weathermen/",
   "A fictional cell of eco-activists who use DIY synthetic biology for radical environmental change, blurring activism and crime to question green ideologies.",
   "一个虚构的生态激进组织，用 DIY 合成生物学推动激进的环境变革，在行动主义与犯罪之间游走，追问各种绿色意识形态。",
   lenses=["bio", "ecology", "policy"]),
 # src: https://davidbenque.com/projects/blueprints-for-the-unknown/ (Z33 Future Fictions 5 Oct 2014 – 4 Jan 2015; V2_ The Progress Trap 2015;
 #      publication 2015; commissioned by Design Interactions Research, RCA; funded by Studiolab EU FP7; head of programme Anthony Dunne;
 #      research associate/curator/editor David Benqué; designers Superflux, Studio Nand, Koby Barhad, Revital Cohen & Tuur van Balen, Raphael Kim, Tobias Revell).
 #      Year = first showing (Z33, Oct 2014). og:image = book cover with isometric drawings OK.
 W("rca", "exhibition", 2014, "Blueprints for the Unknown", "David Benqué (curator), Design Interactions Research (Anthony Dunne, head)",
   "Z33, Hasselt / V2_, Rotterdam",
   "https://davidbenque.com/projects/blueprints-for-the-unknown/",
   "Scenarios by Superflux, Revital Cohen and Tuur van Balen, Tobias Revell and others that test synthetic biology's engineering promises against a messy world.",
   "Superflux、Tobias Revell 等人的情境作品，用纷乱的现实检验合成生物学的工程化许诺。",
   lenses=["bio"]),

 # ───── Sascha Pohflepp
 # src: Wayback of pohflepp.com/?q=goldeninstitute (post dated 25 Jun 2009 = RCA DI summer show 2009; model of the Institute by architect Andrew Friend);
 #      RCA DI page lists Pohflepp 2007/9; Wikipedia: MA Design Interactions 2009. Live pohflepp.com is now a squatted blog: use the Wayback url.
 #      img = the 1:19 lightning-harvester model (El Camino with lightning rod), embedded on his page from his Flickr; checked 200, 683x1024.
 W("rca", "project", 2009, "The Golden Institute", "Sascha Pohflepp", "Royal College of Art, Design Interactions",
   "https://web.archive.org/web/2013/http://www.pohflepp.com/?q=goldeninstitute",
   "An energy research institute from an alternate history in which Jimmy Carter beat Reagan in 1980, shown through models of lightning harvesters and induction freeways.",
   "设想 1980 年卡特击败里根的另一种历史中的能源研究所，以闪电收集车、感应高速公路等模型呈现。",
   lenses=["ecology", "policy"], classic=True,
   img=[{"url": "https://farm4.staticflickr.com/3387/3659582471_efa35c42d4_b.jpg", "kind": "photo", "credit": "© Sascha Pohflepp",
         "licence": "© Sascha Pohflepp, from the project page", "source": "https://web.archive.org/web/2013/http://www.pohflepp.com/?q=goldeninstitute"}]),
 # src: Wayback of pohflepp.com/?q=blinksandbuttons: "Between Blinks & Buttons is a twofold thesis project … Buttons, the 'blind camera', 2006 iteration"
 #      (his Berlin University of the Arts diploma, 2006, per Wikipedia). img = the black camera with red button; checked 200, 525x350.
 W("rca", "artefact", 2006, "Buttons", "Sascha Pohflepp", "Berlin University of the Arts",
   "https://web.archive.org/web/2013/http://www.pohflepp.com/?q=blinksandbuttons",
   "A 'blind camera' with no lens: pressing its button retrieves a photo someone else posted online at that same moment.",
   "没有镜头的“盲相机”：按下快门，它会取回同一时刻别人在网上发布的一张照片。",
   lenses=["hci"], classic=True,
   img=[{"url": "https://web.archive.org/web/20131215030411im_/http://www.pohflepp.com/sites/default/files/images/blinksandbuttons4_0.jpg",
         "kind": "photo", "credit": "© Sascha Pohflepp", "licence": "© Sascha Pohflepp, from the project page",
         "source": "https://web.archive.org/web/2013/http://www.pohflepp.com/?q=blinksandbuttons"}]),
 # src: Wayback of pohflepp.com/?q=yesterdaystoday: "Yesterday's Today (The Supertask) … In collaboration with Alexandra Daisy Ginsberg";
 #      commissioned for Q.E.D., LJMU Gallery Liverpool, Sept 2011. Seed guessed Chris Woebken as co-author: the source says Ginsberg.
 #      IMAGE: archived photo (yesterdaystoday1_1.jpg) gave Wayback 503 when tested; pipeline may need a retry or none.
 W("rca", "artefact", 2011, "Yesterday's Today", "Sascha Pohflepp, Alexandra Daisy Ginsberg", "Q.E.D., LJMU Gallery, Liverpool",
   "https://web.archive.org/web/2013/http://www.pohflepp.com/?q=yesterdaystoday",
   "A gallery air-conditioned hour by hour to yesterday's weather forecast for today, graphing the gap between the model and the weather outside.",
   "展厅空调每小时按昨天对今天的天气预报设定温度，并把模型与室外实际天气之间的差距画成图表。",
   lenses=["ecology"]),

 # ───── Chris Woebken
 # src: https://chriswoebken.com/Animal-Superpowers ("Animal Superpowers, 2007–present … by Chris Woebken and Kenichi Okada … Begun in 2007";
 #      Ant Apparatus, Bird and Giraffe devices 2008). Seed said 2008: page dates the project from 2007. og:image = child in red ant-apparatus helmet OK.
 W("rca", "artefact", 2007, "Animal Superpowers", "Chris Woebken, Kenichi Okada", "Royal College of Art, Design Interactions",
   "https://chriswoebken.com/Animal-Superpowers",
   "Wearable devices that let children feel like an ant, a bird or a giraffe by magnifying vision, sensing vibration or raising their eye level.",
   "让孩子像蚂蚁、鸟或长颈鹿一样感知世界的可穿戴装置：放大视觉、感受震动或抬高视线。",
   lenses=["play", "ecology"], classic=True),
 # src: https://chriswoebken.com/New-Sensual-Interfaces ("New Sensual Interfaces, 2007 … uses linseeds to simulate 'smart dust' … performed by Kenichi Okada";
 #      shown in MoMA's Design and the Elastic Mind, 2008). og:image = man handling linseed heap at a desk OK.
 W("rca", "video", 2007, "New Sensual Interfaces", "Chris Woebken", "Royal College of Art, Design Interactions",
   "https://chriswoebken.com/New-Sensual-Interfaces",
   "A film in which an office worker handles heaps of linseed as if they were 'smart dust', imagining how nanotechnology could make data something held and shared.",
   "影片中，上班族把亚麻籽当作“智能尘埃”来分拣与传递，设想纳米技术如何让数据变成可以握在手中的东西。",
   lenses=["hci"]),
 # src: https://chriswoebken.com/Bat-Billboard ("Bat Billboard, 2008–2009, Proposal and material research … Natalie Jeremijenko and I proposed a bat roost
 #      in the open frame behind a [billboard]"). og:image = render of bats leaving a billboard OK.
 W("rca", "project", 2008, "Bat Billboard", "Natalie Jeremijenko, Chris Woebken", "xDesign Environmental Health Clinic, New York",
   "https://chriswoebken.com/Bat-Billboard",
   "A proposal to turn the back of a highway billboard into a bat roost whose display announces when the bats leave to eat insects.",
   "把高速公路广告牌背面改造成蝙蝠栖息地的提案，屏幕会播报蝙蝠何时出发去捕食昆虫。",
   lenses=["ecology", "city"]),

 # ───── Ilona Gaynor
 # src: Wayback of ilonagaynor.co.uk/Everything_Ends_In_Chaos (2017 capture); RCA DI page design-interactions.rca.ac.uk/ilona-gaynor (2009–11) lists it;
 #      her film on Vimeo 25480554 "Everything Ends In Chaos", uploaded by Ilona Gaynor 2011-06-22 (RCA show 2011). Archived images 404 -> use the film.
 W("rca", "project", 2011, "Everything Ends in Chaos", "Ilona Gaynor", "Royal College of Art, Design Interactions",
   "https://web.archive.org/web/20170211214812/http://www.ilonagaynor.co.uk:80/Everything_Ends_In_Chaos/",
   "A designed 'black swan': a kidnapping that cascades into a global financial crash, modelled with bankers, brokers and loss adjusters as objects, texts and films.",
   "一只被设计出来的“黑天鹅”：一起绑架如何演变为全球金融崩溃，与银行家、经纪人和理算师合作，以物件、文本和影片呈现。",
   lenses=["business"], classic=True, video={"url": "https://vimeo.com/25480554"}),

 # ───── Kevin Grennan
 # src: Wayback of kevingrennan.com/the-smell-of-control-fear-focus-trust (2013 capture: "I have augmented three existing industrial robots with 'sweat glands'");
 #      RCA DI page (Grennan 2009–11) and his blog post "show-rca-2011" -> RCA show 2011. Seed title confirmed.
 #      IMAGE MISSING: page has no image or film in the archive; the pipeline will find none.
 W("rca", "artefact", 2011, "The Smell of Control: Fear, Focus, Trust", "Kevin Grennan", "Royal College of Art, Design Interactions",
   "https://web.archive.org/web/20130513053424/http://www.kevingrennan.com/the-smell-of-control-fear-focus-trust/",
   "Three industrial robots fitted with 'sweat glands' that release chemicals acting on human fear, focus and trust, exposing the trickery in making machines seem human.",
   "给三台工业机器人装上“汗腺”，释放作用于人类恐惧、专注与信任的化学物质，揭示让机器显得像人的把戏。",
   lenses=["ai", "hci"]),
 # src: Wayback of kevingrennan.com/android-birthday (2013 capture); his film Vimeo 25238189 "Android Birthday", uploaded by Kevin Grennan 2011-06-17.
 W("rca", "video", 2011, "Android Birthday", "Kevin Grennan", "Royal College of Art, Design Interactions",
   "https://web.archive.org/web/20130513051940/http://www.kevingrennan.com/android-birthday/",
   "A short film of a robot celebrating the anniversary of its making, asking whether such rituals would let people empathise with machines.",
   "一部短片：机器人庆祝自己被制造出来的纪念日，追问这样的仪式能否让人对机器产生共情。",
   lenses=["ai"], video={"url": "https://vimeo.com/25238189"}),

 # ───── Johanna Schmeer
 # src: Wayback of johannaschmeer.com/bioplasticfantastic (2017 capture): "2014 - Johanna Schmeer … BIOPLASTIC FANTASTIC — Between products and organisms";
 #      seven enzyme-bioplastic devices (Rhod, Cyan, Pseu, Caul, Gluc …). img checked 200 image/jpeg.
 W("rca", "project", 2014, "Bioplastic Fantastic", "Johanna Schmeer", "Johanna Schmeer",
   "https://web.archive.org/web/20170309102135/http://johannaschmeer.com:80/bioplasticfantastic",
   "Seven domestic devices of enzyme-enhanced bioplastic that make food, water and energy from light, halfway between products and organisms.",
   "七件由酶增强生物塑料制成的家用装置，靠光合作用产出食物、水和能量，介于产品与生物之间。",
   lenses=["bio"],
   img=[{"url": "http://web.archive.org/web/20170309102135im_/http://www.johannaschmeer.com/wp-content/uploads/2014/01/960x480-bioplastic-2.jpg",
         "kind": "photo", "credit": "© Johanna Schmeer", "licence": "© Johanna Schmeer, from the project page",
         "source": "https://web.archive.org/web/20170309102135/http://johannaschmeer.com:80/bioplasticfantastic"}]),
 # ── from draft_precursors_m.py
 # ───── 1910s–1930s
 # src: https://en.wikipedia.org/wiki/Antonio_Sant%27Elia (La Città Nuova, 1914; drawings shown at Nuove Tendenze, Milan, May–June 1914);
 #      Commons file page: drawing from La Città Nuova, 1914, Public Domain Mark (author d. 1916)
 W("precursors", "project", 1914, "La Città Nuova (The New City)", "Antonio Sant'Elia", "Nuove Tendenze exhibition, Famiglia Artistica, Milan", "https://en.wikipedia.org/wiki/Antonio_Sant%27Elia",
   "Drawings of a city of stepped towers, power stations and stations stacked with lifts and roads: the Futurist image of the machine metropolis.",
   "由阶梯式高楼、发电站与多层交通站组成的城市图景：未来主义的机器都市原型。",
   lenses=["city"], classic=True, wiki="Antonio Sant'Elia",
   img=[{"url": "https://upload.wikimedia.org/wikipedia/commons/4/4f/Stazione_Sant%27Elia.jpg", "kind": "photo", "credit": "Antonio Sant'Elia, Stazione d'aeroplani e treni, 1914",
         "licence": "Public Domain Mark 1.0", "source": "https://commons.wikimedia.org/wiki/File:Stazione_Sant%27Elia.jpg"}]),
 # src: Open Library OL32016172W (Alpine Architektur, Bruno Taut, Folkwang-Verlag, 1919); Wikipedia Bruno Taut (sketches from 1917)
 W("precursors", "book", 1919, "Alpine Architektur", "Bruno Taut", "Folkwang-Verlag, Hagen", "",
   "Thirty plates that crown the Alps with glass and crystal buildings: Expressionist utopia as an answer to the First World War.",
   "三十幅图版用玻璃与水晶建筑覆盖阿尔卑斯山：以表现主义乌托邦回应第一次世界大战。",
   lenses=["ecology"]),
 # src: https://en.wikipedia.org/wiki/Plan_Voisin (1925, Le Corbusier, sponsored by Gabriel Voisin); no free image found
 W("precursors", "project", 1925, "Plan Voisin", "Le Corbusier", "Paris", "",
   "A plan to raze central Paris north of the Seine for eighteen cruciform towers in a park: the modernist tabula rasa at its most literal.",
   "拆除塞纳河以北的巴黎市中心，代之以公园中的十八座十字形高楼：最字面意义上的现代主义白板。",
   lenses=["city"], classic=True, wiki="Plan Voisin"),
 # src: OL1820981W (Ives Washburn, 1929); Wikipedia page, lead image is the book cover
 W("precursors", "book", 1929, "The Metropolis of Tomorrow", "Hugh Ferriss", "Ives Washburn, New York", "",
   "Charcoal visions of setback skyscrapers in fog and floodlight that gave the American city of the future its look for decades.",
   "以炭笔描绘雾气与泛光中的退台式摩天楼，此后数十年的美国未来城市都长这个样子。",
   lenses=["city"], wiki="The Metropolis of Tomorrow"),
 # src: https://en.wikipedia.org/wiki/Broadacre_City (presented in The Disappearing City, 1932; model shown at Rockefeller Center from 15 April 1935);
 #      lead image Wright_Sketches_for_Broadacre_City.jpg is the work
 W("precursors", "project", 1932, "Broadacre City", "Frank Lloyd Wright", "The Disappearing City (W. F. Payson)", "",
   "Wright's decentralised America, an acre per family linked by cars and aerotors: the dispersed suburb imagined as democracy.",
   "Wright 设想的去中心化美国：每户一英亩，由汽车与飞行器相连，把分散的郊区想象为民主。",
   lenses=["city"], wiki="Broadacre City"),
 # src: Wikipedia Norman Bel Geddes (Horizons, Little, Brown, Boston, 1932); OL5081291W lists Little, Brown
 W("precursors", "book", 1932, "Horizons", "Norman Bel Geddes", "Little, Brown, Boston", "",
   "Teardrop cars, airliners and ocean liners redesigned for speed: the book that sold streamlining as the shape of the future.",
   "为速度重新设计的水滴形汽车、客机与远洋轮：这本书把流线型推销为未来的形状。",
   year_ok=True),
 # src: Wikipedia Dymaxion car (1933); lead image Dynamixion_car_by_Buckminster_Fuller_1933_(side_views).jpg
 W("precursors", "artefact", 1933, "Dymaxion car", "Buckminster Fuller, Starling Burgess", "Bridgeport, Connecticut", "",
   "A three-wheeled, teardrop-shaped car built as a step towards a vehicle that could fly: Fuller's prototype for mobile living.",
   "三轮水滴形汽车，被视为通往可飞行载具的一步：Fuller 关于移动生活的原型。",
   wiki="Dymaxion car"),
 # src: https://en.wikipedia.org/wiki/Yakov_Chernikhov ("Arkhitekturnye fantazii. 101 kompozitsiia", 1933); not in Open Library as 1933 edition
 W("precursors", "book", 1933, "Arkhitekturnye fantazii: 101 kompozitsiia (Architectural Fantasies: 101 Compositions)", "Yakov Chernikhov", "Leningrad", "",
   "A hundred and one coloured plates of impossible industrial cities: the last great book of Soviet constructivist fantasy.",
   "一百零一幅彩色图版描绘不可能的工业城市：苏联构成主义幻想的最后一部大书。",
   lenses=["city"], checked="wikipedia(Yakov Chernikhov)", ol=False),
 # ───── 1950s
 # src: MoMA collection (Endless House, first model 1950, ceramic, acquired 1952; drawings c.1947–60, via MoMA pages in search);
 #      https://en.wikipedia.org/wiki/Endless_House (shown in MoMA 'Visionary Architecture', opened 29 Sept 1960). No image reachable (MoMA bot wall).
 W("precursors", "project", 1950, "Endless House", "Frederick Kiesler", "Museum of Modern Art, New York", "https://www.moma.org/collection/works/118",
   "A continuous shell-like dwelling without corners or separate rooms, developed for decades and never built: architecture as an organism.",
   "没有转角与隔间、连续如壳的住所，构思数十年而从未建成：作为有机体的建筑。",
   wiki="Endless House", expect="Kiesler"),
 # src: CCA, What the Future Looked Like, '1956: House of the Future' (Alison and Peter Smithson, Ideal Home Exhibition); og:image = CCA drawing DR1995_0042
 W("precursors", "project", 1956, "House of the Future", "Alison Smithson, Peter Smithson", "Daily Mail Ideal Home Exhibition, London", "https://www.cca.qc.ca/en/articles/issues/2/what-the-future-looked-like/32734/1956-house-of-the-future",
   "A moulded plastic house for 1980, with self-cleaning bath and remote controls, built as a full-size exhibit for the public.",
   "为 1980 年设计的模压塑料住宅，配有自清洁浴缸与遥控装置，以足尺展品呈现给公众。"),
 # src: Centre Pompidou, Yona Friedman, 'Étude perspective aérienne', 1958–1959, part of the set 'La Ville spatiale'; og:image = the drawing
 W("precursors", "project", 1958, "La Ville spatiale (Spatial City)", "Yona Friedman", "Centre Pompidou", "https://www.centrepompidou.fr/en/ressources/oeuvre/c9nXXB9",
   "A space-frame raised over existing cities, its voids filled by homes the inhabitants design themselves: the founding image of mobile architecture.",
   "架在既有城市上方的空间网架，空隙由居民自行设计的住所填充：移动建筑的奠基图像。",
   lenses=["city"], classic=True, expect="Pompidou"),
 # src: Centre Pompidou, Kiyonori Kikutake, Perspective, 1 Nov 1958, part of the set 'Marine City', unrealised project 1958–1963; Wikipedia Metabolism (Marine City 1958)
 W("precursors", "project", 1958, "Marine City", "Kiyonori Kikutake", "Centre Pompidou", "https://www.centrepompidou.fr/en/ressources/oeuvre/cAeLz4",
   "A floating city of cylindrical towers set free from land and nation: the Metabolists' first answer to Japan's lack of ground.",
   "由圆柱形塔楼组成、脱离土地与国家的漂浮城市：新陈代谢派对日本土地匮乏的第一个回答。",
   lenses=["city", "ecology"], expect="Pompidou"),
 # src: https://en.wikipedia.org/wiki/Dome_over_Manhattan ("a 1959 proposal", Buckminster Fuller and Thomas C. Howard, Synergetics Inc.; 3 km dome).
 #      Seed said 1960: the source says 1959. No image found.
 W("precursors", "project", 1959, "Dome over Manhattan", "Buckminster Fuller, Thomas C. Howard", "Synergetics, Inc.", "",
   "A three-kilometre geodesic dome over Midtown to regulate climate and save energy: a whole city treated as one controlled environment.",
   "在曼哈顿中城上方架起直径三公里的网格穹顶，调节气候、节约能源：把整座城市当作一个受控环境。",
   lenses=["city", "ecology"], wiki="Dome over Manhattan"),
 # ───── 1960s
 # src: https://en.wikipedia.org/wiki/Metabolism_(architecture) (manifesto published at the World Design Conference, Tokyo, May 1960;
 #      Kikutake, Kurokawa, Maki, Otaka, Kawazoe). Title per the article's bibliography; not in Open Library.
 W("precursors", "essay", 1960, "Metabolism 1960: The Proposals for New Urbanism", "Kiyonori Kikutake, Kisho Kurokawa, Fumihiko Maki, Masato Otaka, Noboru Kawazoe", "World Design Conference, Tokyo", "",
   "The Metabolist manifesto: cities that grow and renew like organisms, with permanent megastructures and replaceable capsules.",
   "新陈代谢派宣言：城市应像有机体一样生长与更新，由永久的巨构与可替换的单元组成。",
   lenses=["city"], classic=True, wiki="Metabolism (architecture)", concept=("Metabolism", "新陈代谢派")),
 # src: Centre Pompidou, Kisho Kurokawa, Perspective, 1961, part of the set 'Helix City, Tokyo, Japon', unrealised 1961; og:image = the drawing
 W("precursors", "project", 1961, "Helix City", "Kisho Kurokawa", "Centre Pompidou", "https://www.centrepompidou.fr/en/ressources/oeuvre/c79gjR",
   "Double-helix towers modelled on DNA, spreading across Tokyo Bay: biology borrowed as the growth pattern for a city.",
   "以 DNA 双螺旋为模型、向东京湾蔓延的塔楼：把生物学借来作为城市的生长方式。",
   lenses=["city", "bio"], expect="Pompidou"),
 # src: Centre Pompidou, Arata Isozaki, 'Clusters in the air', 1960–1962, screenprint, gift of the architect 2000; og:image = the work
 W("precursors", "project", 1962, "Clusters in the Air", "Arata Isozaki", "Centre Pompidou", "https://www.centrepompidou.fr/en/ressources/oeuvre/cxgGAn",
   "Tree-like towers branching into housing units above old Tokyo: a city in the air that Isozaki also pictured as a future ruin.",
   "如树般分枝、把住宅单元悬于旧东京上空的塔楼：矶崎新也把这座空中城市想象成未来的废墟。",
   lenses=["city"], expect="Pompidou"),
 # src: Centre Pompidou, Hans Hollein, 'Flugzeugträger in der Landschaft', drawing signed 'Hollein 1963'; MoMA holds the photomontage
 #      'Aircraft Carrier City in Landscape' (1964, Transformations series 1963–68). Year = the photomontage.
 W("precursors", "project", 1964, "Aircraft Carrier City in Landscape", "Hans Hollein", "Transformations series", "https://www.centrepompidou.fr/en/ressources/oeuvre/cnyL7g",
   "An aircraft carrier set down in open country as a whole city: a photomontage that turned found industrial objects into architecture.",
   "把一艘航空母舰放进旷野充当整座城市：以现成工业物件为建筑的照片拼贴。",
   lenses=["city"], expect="Pompidou"),
 # src: Centre Pompidou, Archigram, 'Plug-in City', 1964, project by Peter Cook (no reproduction online); MoMA 795 (Plug-In City, Axonometric, 1964)
 W("precursors", "project", 1964, "Plug-in City", "Peter Cook (Archigram)", "Archigram", "https://www.centrepompidou.fr/en/ressources/oeuvre/cMaqqM",
   "A permanent framework into which cranes plug and replace housing, shops and services as they wear out: obsolescence designed into the city.",
   "一座永久性框架，由吊车把住宅、商店与设施插入并在磨损后替换：把淘汰设计进城市。",
   lenses=["city"], classic=True, expect="Plug-in City"),
 # src: CCA Cedric Price fonds, project 'Potteries Thinkbelt' (1939–1987, predominant 1963–1967); object 307778 'Perspective and detail', between 1963 and 1966
 W("precursors", "project", 1966, "Potteries Thinkbelt", "Cedric Price", "Canadian Centre for Architecture, Cedric Price fonds", "https://www.cca.qc.ca/en/archives/380477/cedric-price-fonds/396839/projects/402011/potteries-thinkbelt",
   "A mobile university on the disused railways of the Staffordshire potteries: education as infrastructure for a post-industrial region.",
   "利用斯塔福德郡陶瓷区废弃铁路的移动大学：把教育当作后工业地区的基础设施。",
   lenses=["city", "policy"],
   img=[{"url": "https://www.cca.qc.ca/img-collection/N1WlTFCxLFHlIzjktH02_M87fQ4=/1400x1808/307778.jpg", "kind": "photo", "credit": "Cedric Price fonds, Canadian Centre for Architecture",
         "licence": "© Canadian Centre for Architecture, from the collection page", "source": "https://www.cca.qc.ca/en/search/details/collection/object/307778"}]),
 # src: Centre Pompidou, Haus-Rucker-Co, 'Mindexpander 1', 1967, PVC and fibreglass, 210 x 140 x 160 cm; de.wikipedia Haus-Rucker-Co (Mind Expander I, Vienna 1967)
 W("precursors", "artefact", 1967, "Mind Expander 1", "Haus-Rucker-Co", "Centre Pompidou", "https://www.centrepompidou.fr/en/ressources/oeuvre/ck47oX7",
   "A two-seat chair under an inflatable helmet that altered sight and sound: architecture as a device for changing perception.",
   "双人座椅罩上可充气的头盔，改变视觉与听觉：作为改变知觉之装置的建筑。",
   expect="Pompidou"),
 # src: Centre Pompidou, Archigram, 'Instant City. Urban Action - Tune Up', April 1969, project by Ron Herron (no reproduction online)
 W("precursors", "project", 1969, "Instant City", "Ron Herron (Archigram)", "Archigram", "https://www.centrepompidou.fr/en/ressources/oeuvre/c7rn4M",
   "A travelling metropolis of airships, tents and screens that visits a small town and leaves it changed: the city as an event.",
   "由飞艇、帐篷与屏幕组成的巡回都市，造访小镇后离开，留下改变：作为事件的城市。",
   lenses=["city"], expect="Instant City"),
 # src: Centre Pompidou, 'Hans Hollein in seinem möbilen Büro', 1969, silver print; og:image = Hollein in the inflatable office
 W("precursors", "artefact", 1969, "Mobile Office", "Hans Hollein", "Centre Pompidou", "https://www.centrepompidou.fr/en/ressources/oeuvre/cdqakaG",
   "An inflatable bubble Hollein unpacked from a case and worked inside, phone and drawing board included: the office as a portable membrane.",
   "从箱子里取出充气的透明气泡，Hollein 在其中打电话、画图：便携薄膜就是办公室。",
   expect="Pompidou"),
 # src: Open Library OL5102802W (Arcology: The City in the Image of Man, MIT Press, 1969)
 W("precursors", "book", 1969, "Arcology: The City in the Image of Man", "Paolo Soleri", "MIT Press", "",
   "Soleri's drawings of dense, vertical city-structures meant to end sprawl: the book that coined arcology, architecture plus ecology.",
   "Soleri 描绘高密度垂直城市结构以终结蔓延：此书创造了 arcology（建筑生态学）一词。",
   lenses=["city", "ecology"], classic=True, concept=("arcology", "建筑生态学"), wiki="Arcology"),
 # src: https://en.wikipedia.org/wiki/Arcosanti (experimental town, Yavapai County, Arizona; construction began 1970); lead image Arcosanti_Cliff_View.png
 W("precursors", "project", 1970, "Arcosanti", "Paolo Soleri", "Yavapai County, Arizona", "https://www.arcosanti.org/",
   "An arcology prototype under construction in the Arizona desert since 1970, built largely by volunteers and still unfinished.",
   "自 1970 年起在亚利桑那沙漠中由志愿者建造的建筑生态城原型，至今仍未完工。",
   lenses=["city", "ecology"], wiki="Arcosanti", expect="Arcosanti"),
 # src: https://www.wholeearth.info/p/whole-earth-catalog-fall-1968 (first issue, Fall 1968; og:image = cover); Wikipedia Whole Earth Catalog
 W("precursors", "journal", 1968, "Whole Earth Catalog", "Stewart Brand (ed.)", "Portola Institute, Menlo Park", "https://www.wholeearth.info/p/whole-earth-catalog-fall-1968",
   "A catalogue of tools, books and ideas for 'access to tools': the counterculture's manual for building its own world, and a seed of tech utopianism.",
   "“获取工具”的目录，汇集工具、书籍与想法：反文化自建世界的手册，也是技术乌托邦的源头之一。",
   classic=True, wiki="Whole Earth Catalog"),
 # ───── 1970s
 # src: Centre Pompidou, Superstudio, 'Quarta città: Città astronave', 1971, part of the set 'Le Dodici Città Ideali', published Dec 1971 in Architectural Design
 #      (the page says 'Architectural Digest'; the series appeared in Architectural Design, Dec 1971: not used in the record)
 W("precursors", "project", 1971, "Le dodici città ideali (Twelve Ideal Cities)", "Superstudio", "Centre Pompidou", "https://www.centrepompidou.fr/en/ressources/oeuvre/cKbdzo",
   "Twelve perfect cities described as cautionary tales, each a utopia whose logic becomes a prison: anti-architecture written as fiction.",
   "十二座完美城市以寓言写成，每一座乌托邦的逻辑都变成牢笼：以小说写成的反建筑。",
   lenses=["city"], expect="Pompidou"),
 # src: Centre Pompidou, Superstudio, 'Supersuperficie. Projet de micro-environnement pour l'exposition « Italy: The New Domestic Landscape » au MoMA', 1972
 W("precursors", "project", 1972, "Supersuperficie (Supersurface)", "Superstudio", "Italy: The New Domestic Landscape, MoMA", "https://www.centrepompidou.fr/en/ressources/oeuvre/cAnbB8G",
   "An endless gridded surface supplying energy and information anywhere, so people could live without objects or buildings.",
   "一张无尽的网格表面，随处提供能源与信息，让人无需物件与建筑而生活。",
   lenses=["city"], classic=True, expect="Pompidou"),
 # src: Centre Pompidou, Ettore Sottsass, 'Il pianeta come festival 1972-1973', subtitle 'Zattere per l'ascolto di musica da camera', lithograph, 1972
 W("precursors", "project", 1972, "Il pianeta come festival (The Planet as Festival)", "Ettore Sottsass", "Centre Pompidou", "https://www.centrepompidou.fr/en/ressources/oeuvre/c9jXLrp",
   "Drawings of rafts for chamber music, stadiums for stargazing and roofs to talk under: a planet freed from work and given to pleasure.",
   "用来听室内乐的木筏、看星星的体育场、可以在下面讨论的屋顶：一个从劳动中解放、交给享乐的星球。",
   expect="Pompidou"),
 # src: MoMA collection (series of 18 drawings/collages, 1972; AA thesis; Rem Koolhaas, Elia Zenghelis, Madelon Vriesendorp, Zoe Zenghelis), via MoMA work pages 392ff.
 #      No image reachable (MoMA bot wall).
 W("precursors", "project", 1972, "Exodus, or the Voluntary Prisoners of Architecture", "Rem Koolhaas, Elia Zenghelis, Madelon Vriesendorp, Zoe Zenghelis", "Architectural Association, London", "https://www.moma.org/collection/works/392",
   "A walled strip cut through London that people choose to enter: a storyboard, after the Berlin Wall, about architecture's power to seduce and confine.",
   "一条穿过伦敦、人们自愿进入的围墙地带：以柏林墙为原型的故事板，讲建筑诱惑与禁锢的力量。",
   lenses=["city"], classic=True, expect="Koolhaas"),
 # src: https://en.wikipedia.org/wiki/Nakagin_Capsule_Tower (Kurokawa, Ginza, 1972; 140 capsules plugged into two cores; demolished 2022)
 W("precursors", "project", 1972, "Nakagin Capsule Tower", "Kisho Kurokawa", "Ginza, Tokyo", "",
   "Hundred-and-forty prefabricated capsules bolted to two concrete cores: the one Metabolist megastructure that was built, and later demolished.",
   "一百四十个预制舱体栓接在两座混凝土核心筒上：唯一建成、后又被拆除的新陈代谢派巨构。",
   lenses=["city"], classic=True, wiki="Nakagin Capsule Tower"),
 # src: Centre Pompidou, Ant Farm, 'Media Burn', 1975, U-matic video 25:43; Wikipedia Ant Farm (group) (performed 4 July 1975)
 W("precursors", "project", 1975, "Media Burn", "Ant Farm (Chip Lord, Doug Michels, Curtis Schreier)", "Cow Palace, San Francisco", "https://www.centrepompidou.fr/en/ressources/oeuvre/cdaM8d",
   "A customised Cadillac driven through a wall of burning television sets on the Fourth of July: a staged attack on the image culture.",
   "七月四日，一辆改装凯迪拉克冲过燃烧的电视机墙：一场针对影像文化的表演式攻击。",
   expect="Pompidou"),
 # src: Open Library OL961510W (Design, Nature, and Revolution, Harper & Row, 1972); Italian original La speranza progettuale (1970)
 W("precursors", "book", 1972, "Design, Nature, and Revolution: Toward a Critical Ecology", "Tomás Maldonado", "Harper & Row, New York", "",
   "The Ulm theorist's case that design must face the environmental crisis without retreating into utopia or despair.",
   "乌尔姆设计学院理论家主张：设计必须直面环境危机，不退回乌托邦，也不陷入绝望。",
   lenses=["ecology"]),
 # src: Wikipedia Victor Papanek (Nomadic Furniture, with Jim Hennessey, Pantheon Books, 1973); OL34669325W (UK ed. 1974)
 W("precursors", "book", 1973, "Nomadic Furniture", "Victor Papanek, James Hennessey", "Pantheon Books, New York", "",
   "Plans for furniture that folds, knocks down or is thrown away, for people who move: do-it-yourself design against consumer clutter.",
   "为常搬家的人设计可折叠、可拆装或可丢弃的家具：以自己动手对抗消费主义的堆积。"),
 # src: Wikipedia Enzo Mari (Autoprogettazione, 1974: plans for 19 pieces of furniture from ordinary boards and nails); OL only has the 2002 Corraini ed.
 W("precursors", "book", 1974, "Autoprogettazione", "Enzo Mari", "Milan", "",
   "Free plans for nineteen pieces of furniture built from boards and nails: self-design as a lesson against the market's objects.",
   "用木板与钉子自制十九件家具的免费图纸：以自我设计对抗市场化的物。",
   year_ok=True, checked="wikipedia(Enzo Mari)"),
 # src: Open Library OL3170717W (Megastructure: Urban Futures of the Recent Past, Thames and Hudson / Harper & Row, 1976)
 W("precursors", "book", 1976, "Megastructure: Urban Futures of the Recent Past", "Reyner Banham", "Thames and Hudson, London", "",
   "Banham's history and obituary of the megastructure, from Metabolism to Archigram, written just as the dream had passed.",
   "Banham 为巨构写的历史与讣告，从新陈代谢派到 Archigram，写于这个梦想刚刚过去之时。",
   lenses=["city"], ol_title="Megastructure"),
 # src: Centre Pompidou, Raimund Abraham, 'Seven Gates to Eden', 1976, installation of 7 models, 7 drawings and a poster; og:image = the work
 W("precursors", "project", 1976, "Seven Gates to Eden", "Raimund Abraham", "Centre Pompidou", "https://www.centrepompidou.fr/en/ressources/oeuvre/c6joBq",
   "Seven models and drawings of gates (separation, illumination, isolation...) that treat architecture as a poetic, unbuildable ritual.",
   "七组门的模型与图纸（分离、照亮、隔绝……）：把建筑当作诗性的、无法建造的仪式。",
   expect="Pompidou"),
 # src: Open Library OL121058W (Delirious New York, Oxford University Press, 1978); Wikipedia page; cover = Vriesendorp's Flagrant Délit
 W("precursors", "book", 1978, "Delirious New York: A Retroactive Manifesto for Manhattan", "Rem Koolhaas", "Oxford University Press, New York", "",
   "Manhattan read as the unwritten manifesto of a 'culture of congestion', from Coney Island to the Downtown Athletic Club.",
   "把曼哈顿读作一份未写出的“拥挤文化”宣言，从科尼岛到市中心体育俱乐部。",
   lenses=["city"], classic=True, wiki="Delirious New York", ol_title="Delirious New York"),
 # ───── 1980s
 # src: Open Library OL2443373W (The Hot House: Italian New Wave Design, Thames and Hudson / MIT Press, 1984)
 W("precursors", "book", 1984, "The Hot House: Italian New Wave Design", "Andrea Branzi", "Thames and Hudson / MIT Press", "",
   "An insider's history of Italian radical design, from Archizoom and Global Tools to Alchimia and Memphis.",
   "局内人写的意大利激进设计史，从 Archizoom、Global Tools 到 Alchimia 与 Memphis。",
   ol_title="The hot house"),
 # src: Open Library OL2705928W (Archigram: Architecture without Architecture, MIT Press, 2005)
 W("precursors", "book", 2005, "Archigram: Architecture without Architecture", "Simon Sadler", "MIT Press", "",
   "The standard history of Archigram: how a London magazine of comics, capsules and walking cities tried to dissolve architecture into technology.",
   "Archigram 的标准史：一本伦敦杂志如何用漫画、舱体与行走城市试图把建筑溶解进技术。",
   ol_title="Archigram"),
 # src: Open Library OL9359320W (Architecture or Techno-Utopia: Politics after Modernism, MIT Press, 2007)
 W("precursors", "book", 2007, "Architecture or Techno-Utopia: Politics after Modernism", "Felicity D. Scott", "MIT Press", "",
   "How the radical architects of the 1960s and 70s, from Ant Farm to Superstudio, turned to media and environment to escape building.",
   "六七十年代的激进建筑师（从 Ant Farm 到 Superstudio）如何转向媒介与环境以逃离建造。",
   ol_title="Architecture or Techno-Utopia"),
 # src: Open Library OL9252088W (Topologies: The Urban Utopia in France, 1960–1970, MIT Press, 2007)
 W("precursors", "book", 2007, "Topologies: The Urban Utopia in France, 1960–1970", "Larry Busbea", "MIT Press", "",
   "The French spatial urbanists of the 1960s (Friedman, Maymont, Chanéac, Häusermann) and their topological dream of a flexible city.",
   "1960 年代法国空间城市主义者（Friedman、Maymont、Chanéac 等）及其弹性城市的拓扑之梦。",
   lenses=["city"], ol_title="Topologies"),
]

PEOPLE = [
 P("Anthony Dunne", 1964, None, "United Kingdom", ["designer", "theorist"], ["speculative", "designfiction"],
   "Designer who named critical design in Hertzian Tales and, with Fiona Raby, led the RCA's Design Interactions programme (2005–2015).",
   "设计师，在《赫兹故事》中提出“批判设计”，并与 Fiona Raby 一起主持皇家艺术学院 Design Interactions 专业（2005–2015）。", wiki="Anthony Dunne"),
 P("Fiona Raby", 1963, None, "United Kingdom", ["designer", "theorist"], ["speculative", "designfiction"],
   "Designer and educator, partner of Dunne & Raby and co-author of Design Noir and Speculative Everything.",
   "设计师与教育者，Dunne & Raby 的合伙人，《设计黑色》与《思辨一切》的合著者。", wiki="Fiona Raby"),
 # ── from draft_critical.py
 # src: https://en.wikipedia.org/wiki/Bill_Gaver (no birth year; RCA CRD, Goldsmiths, Northumbria; founded the Interaction Research Studio)
 P("Bill Gaver", None, None, "United Kingdom", ["designer", "theorist"], ["speculative"],
   "Design researcher who co-devised Cultural Probes at the RCA and led the Interaction Research Studio's playful, open-ended devices for the home.",
   "设计研究者，在皇家艺术学院参与创立“文化探针”，并主持交互研究工作室为家庭制作开放而有趣的设备。", wiki="Bill Gaver"),
 # src: https://en.wikipedia.org/wiki/Gillian_Crampton_Smith (British; moved to RCA in 1989 and built Computer Related Design; founding director of IDII 2001–2006)
 P("Gillian Crampton Smith", None, None, "United Kingdom", ["designer", "organiser"], ["speculative"],
   "Interaction designer who built the RCA's Computer Related Design programme and founded the Interaction Design Institute Ivrea.",
   "交互设计师，创建了皇家艺术学院的“计算机相关设计”专业，并创办伊夫雷亚交互设计学院。", wiki="Gillian Crampton Smith"),
 # src: https://durrellbishop.com/cv (no birth year; Computer Related Design MA and research at RCA, IDEO, Apple ATG)
 P("Durrell Bishop", None, None, "United Kingdom", ["designer"], ["speculative"],
   "Interaction designer whose Marble Answer Machine, made in Computer Related Design at the RCA, became a founding image of tangible interfaces.",
   "交互设计师，他在皇家艺术学院计算机相关设计专业做的“弹珠答录机”成为可触界面的奠基图像。", url="https://durrellbishop.com/", portrait=False),
 # src: https://michaelanastassiades.com/ (no birth year or biography text found; nationality not stated on the page: Cyprus-born per common accounts, unverified -> country given as UK only)
 P("Michael Anastassiades", None, None, "United Kingdom", ["designer"], ["speculative"],
   "London designer who collaborated with Dunne & Raby on critical objects before becoming known for his lighting.",
   "伦敦设计师，早年与 Dunne & Raby 合作批判性物件，后以灯具设计闻名。", url="https://michaelanastassiades.com/", portrait=False),
 # src: https://en.wikipedia.org/wiki/Krzysztof_Wodiczko (born 1943, Polish artist)
 P("Krzysztof Wodiczko", 1943, None, "Poland / United States", ["artist", "designer"], ["speculative"],
   "Artist whose vehicles and instruments for homeless people and immigrants turned design into a means of public speech.",
   "艺术家，他为无家可归者与移民设计的载具和“乐器”，把设计变成公共发声的手段。", wiki="Krzysztof Wodiczko"),
 # src: https://en.wikipedia.org/wiki/Natalie_Jeremijenko (born 1966, Australian; Bureau of Inverse Technology)
 P("Natalie Jeremijenko", 1966, None, "Australia / United States", ["artist", "designer", "technologist"], ["speculative"],
   "Artist-engineer, with the Bureau of Inverse Technology and alone, who builds devices and public experiments that measure social and environmental facts.",
   "艺术家兼工程师，独立或以“逆向技术局”之名制作装置与公共实验，测量社会与环境事实。", wiki="Natalie Jeremijenko"),
 # src: https://radar.gsa.ac.uk/6510/ (Utility Pets: "my first project that used a 'Critical Design' methodology ... MA thesis in Design Products at RCA"); no birth year found.
 P("Elio Caccavale", None, None, "United Kingdom", ["designer"], ["speculative"],
   "Designer from the RCA's Design Products course whose objects for xenotransplant pigs and children's biotech toys bring bioethics into the home.",
   "出身皇家艺术学院设计产品专业的设计师，为异种移植猪设计物件、制作儿童生物技术玩具，把生命伦理带进家庭。", url="https://radar.gsa.ac.uk/6510/", portrait=False),
 # src: https://www.gold.ac.uk/design/people/kerridge/ (Goldsmiths staff page); Biojewellery booklet (design researcher at RCA). No birth year.
 P("Tobie Kerridge", None, None, "United Kingdom", ["designer"], ["speculative"],
   "Design researcher behind Biojewellery and Material Beliefs, projects that bring designers, scientists and publics together around biotechnology.",
   "设计研究者，主导 Biojewellery 与 Material Beliefs，让设计师、科学家与公众共议生物技术。", url="https://www.gold.ac.uk/design/people/kerridge/", portrait=False),
 # src: https://en.wikipedia.org/wiki/Oron_Catts (born Helsinki, lives in Australia; birth year not given)
 P("Oron Catts", None, None, "Finland / Australia", ["artist"], ["speculative"],
   "Artist who co-founded the Tissue Culture & Art Project and SymbioticA, growing semi-living sculptures to question how we treat life.",
   "艺术家，共同创立组织培养与艺术项目和 SymbioticA，培育“半活体”雕塑，追问人类如何对待生命。", wiki="Oron Catts"),
 # src: https://en.wikipedia.org/wiki/Ionat_Zurr (Australian artist and researcher; year of birth missing)
 P("Ionat Zurr", None, None, "Australia", ["artist", "theorist"], ["speculative"],
   "Artist and researcher who co-founded the Tissue Culture & Art Project, making tissue-engineered works on the ethics of manipulating life.",
   "艺术家与研究者，共同创立组织培养与艺术项目，以组织工程作品探讨操控生命的伦理。", wiki="Ionat Zurr"),
 # src: https://en.wikipedia.org/wiki/Eduardo_Kac (born 3 July 1962, Brazilian)
 P("Eduardo Kac", 1962, None, "Brazil / United States", ["artist"], ["speculative"],
   "Artist who coined 'transgenic art' with works such as Genesis and the fluorescent rabbit Alba.",
   "艺术家，以《创世纪》和荧光兔 Alba 等作品提出“转基因艺术”。", wiki="Eduardo Kac"),
 # src: Ars Electronica archive (Social Mobiles 2003, Crispin Jones (UK)); IDEO archived page (research associate). Own site mr-jones.org is now a parked domain. No birth year.
 P("Crispin Jones", None, None, "United Kingdom", ["designer", "artist"], ["speculative"],
   "Designer who made the Social Mobiles with IDEO, working phones that correct their owners' behaviour.",
   "设计师，与 IDEO 合作制作 Social Mobiles，一组会纠正主人行为的可用手机。", url="https://webarchive.ars.electronica.art/en/archives/center_projekt_ausgabe.asp%3FiProjectID=12296.html", portrait=False),
 # src: https://en.wikipedia.org/wiki/Michael_Rakowitz (born 22 October 1973, Long Island; American)
 P("Michael Rakowitz", 1973, None, "United States", ["artist"], ["speculative"],
   "Artist whose paraSITE shelters and later works on Iraq turn designed objects into acts of hospitality and memory.",
   "艺术家，他的 paraSITE 庇护所及后来关于伊拉克的作品，把设计物件变成款待与记忆的行动。", wiki="Michael Rakowitz"),
 # src: http://www.ralphborland.net/ (born in South Africa, based in Cape Town; Suited for Subversion shown in SAFE at MoMA 2005 and in its collection). No birth year.
 P("Ralph Borland", None, None, "South Africa", ["artist", "designer", "curator"], ["speculative"],
   "Cape Town artist and designer whose protest suit Suited for Subversion entered MoMA's collection.",
   "开普敦艺术家与设计师，其抗议服 Suited for Subversion 被 MoMA 收藏。", url="http://www.ralphborland.net/", portrait=False),
 # src: http://noamtoran.com/ (own site; projects 2001 onwards). No birth year found.
 P("Noam Toran", None, None, "United Kingdom", ["designer", "artist", "filmmaker"], ["speculative"],
   "Designer and filmmaker from the RCA whose objects and films about lonely men and cinema treat products as props for fantasy.",
   "出身皇家艺术学院的设计师与电影人，以关于孤独男人与电影的物件和影片，把产品当作幻想的道具。", url="http://noamtoran.com/", portrait=False),
 # ── from draft_beyond.py
 # src: Wikipedia "James Bridle" (born 1980; British visual artist and writer)
 P("James Bridle", 1980, None, "United Kingdom", ["artist", "writer"], ["speculative"],
   "British artist and writer whose drone works and essays made the infrastructures of computation and war visible.",
   "英国艺术家、作家，其无人机作品与写作让计算与战争的基础设施变得可见。", wiki="James Bridle"),
 # src: Wikipedia "Koert van Mensvoort" (born 9 April 1974; founder and director of Next Nature Network)
 P("Koert van Mensvoort", 1974, None, "Netherlands", ["artist", "theorist", "organiser"], ["speculative"],
   "Dutch artist and philosopher who founded Next Nature Network and the idea that technology becomes a nature of its own.",
   "荷兰艺术家、哲学家，创办 Next Nature Network，提出技术本身会成为一种新的自然。", wiki="Koert van Mensvoort"),
 # src: Wikipedia "Paola Antonelli" (born 1963; Italian; senior curator, MoMA Architecture and Design)
 P("Paola Antonelli", 1963, None, "Italy / United States", ["curator", "critic"], ["speculative"],
   "MoMA design curator whose shows Design and the Elastic Mind and Talk to Me brought speculative design into the museum.",
   "MoMA 设计策展人，以 Talk to Me 等大展把思辨设计带进美术馆。", wiki="Paola Antonelli"),
 # src: Wikipedia "Heather Dewey-Hagborg" (born 1982; American information artist and biohacker)
 P("Heather Dewey-Hagborg", 1982, None, "United States", ["artist"], ["speculative"],
   "American artist and biohacker whose DNA portraits made genetic surveillance a public question.",
   "美国艺术家、生物黑客，以 DNA 肖像把基因监控变成公共议题。", wiki="Heather Dewey-Hagborg"),
 # src: Wikipedia "Adam Harvey (artist)" (born 1981; American artist and computer-vision researcher, Berlin)
 P("Adam Harvey", 1981, None, "United States / Germany", ["artist", "designer"], ["speculative"],
   "American artist and researcher in Berlin who designs counter-surveillance looks and garments and audits face-recognition datasets.",
   "常驻柏林的美国艺术家、研究者，设计反监控的妆容与服装，并审查人脸识别数据集。", wiki="Adam Harvey (artist)"),
 # src: Wikipedia "Zach Blas" (birth year missing; artist and writer, London / University of Toronto)
 P("Zach Blas", None, None, "United States / United Kingdom", ["artist", "writer"], ["speculative"],
   "Artist and writer whose masks and films confront biometrics, AI and the politics of queer opacity.",
   "艺术家、作家，以面具与影像对抗生物识别、人工智能，并提出酷儿的不透明政治。", wiki="Zach Blas"),
 # src: https://julianoliver.com/about/ (born in Aotearoa New Zealand; Golden Nica 2011 for Newstweek; co-author of the Critical Engineering Manifesto). No Wikipedia page found.
 P("Julian Oliver", None, None, "New Zealand", ["artist", "technologist"], ["speculative"],
   "New Zealand critical engineer whose network interventions expose the infrastructure we depend on but cannot see.",
   "新西兰“批判工程师”，以网络介入揭露我们依赖却看不见的基础设施。", url="https://julianoliver.com/about/", portrait=False),
 # src: https://arnehendriks.net/ ; Dutch Design Awards 2013 (Future Concepts). No Wikipedia page found.
 P("Arne Hendriks", None, None, "Netherlands", ["artist", "designer"], ["speculative"],
   "Dutch artist and researcher whose Incredible Shrinking Man asks how humans might shrink to fit the planet.",
   "荷兰艺术家、研究者，以 The Incredible Shrinking Man 追问人类如何缩小以适应地球。", url="https://arnehendriks.net/", portrait=False),
 # src: Wikipedia "Jae Rhim Lee" (born 1975, Gwangju; American; TED Fellow)
 P("Jae Rhim Lee", 1975, None, "South Korea / United States", ["artist", "designer"], ["speculative"],
   "Korean-born American artist whose mushroom burial suit proposes a death that cleans and feeds the soil.",
   "韩裔美国艺术家，以蘑菇寿衣提出一种净化并滋养土壤的死亡方式。", wiki="Jae Rhim Lee"),
 # src: Wayback simonerebaudengo.com (live domain squatted); Trend Hunter 2014 (Italian product designer, then at frog). No Wikipedia page found.
 P("Simone Rebaudengo", None, None, "Italy", ["designer"], ["speculative"],
   "Italian interaction designer whose toasters and fans imagine connected objects with their own desires and ethics.",
   "意大利交互设计师，以烤面包机和电扇想象拥有自身欲望与伦理的联网之物。",
   url="https://web.archive.org/web/20160105161448/http://www.simonerebaudengo.com/", portrait=False),
 # src: Wikipedia "Pınar Yoldaş" (born Denizli, Turkey; birth year not stated; Turkish-American; UC San Diego)
 P("Pinar Yoldas", None, None, "Turkey / United States", ["artist", "architect"], ["speculative"],
   "Turkish-American artist and architect who designs speculative organisms for a plastic-saturated, post-human ecology.",
   "土耳其裔美国艺术家、建筑师，为充满塑料的后人类生态设计思辨性的生物。", wiki="Pınar Yoldaş"),
 # ── from draft_rca1.py
 # src: RMIT profile https://www.rmit.edu.au/profiles/a/james-auger2 (loads); no Wikipedia page (404). Born: no source.
 P("James Auger", None, None, "United Kingdom", ["designer", "theorist"], ["speculative"],
   "Designer and researcher, half of Auger-Loizeau, whose work and writing on 'perceptual bridges' shaped how speculative designs are made believable.",
   "设计师与研究者，Auger-Loizeau 成员之一，他关于“知觉桥梁”的作品与写作影响了思辨设计如何让人信服。",
   url="https://www.rmit.edu.au/profiles/a/james-auger2", portrait=False),
 # src: https://www.gold.ac.uk/design/people/loizeau/ (Goldsmiths staff page, loads).
 P("Jimmy Loizeau", None, None, "United Kingdom", ["designer"], ["speculative"],
   "Designer and Goldsmiths lecturer, half of Auger-Loizeau, known for Audio Tooth Implant, Afterlife and the carnivorous robots.",
   "设计师、Goldsmiths 讲师，Auger-Loizeau 成员之一，代表作有 Audio Tooth Implant、Afterlife 与食肉机器人。",
   url="https://www.gold.ac.uk/design/people/loizeau/", portrait=False),
 # src: https://www.cohenvanbalen.com/ ; en.wikipedia "Revital_Cohen" = 404. Born: no source checked.
 P("Revital Cohen", None, None, "Israel / United Kingdom", ["designer", "artist"], ["speculative"],
   "Artist who began with Life Support at the RCA and, with Tuur Van Balen, makes work on bodies, animals and production.",
   "艺术家，在皇家艺术学院以 Life Support 起步，后与 Tuur Van Balen 合作，创作关于身体、动物与生产的作品。",
   url="https://www.cohenvanbalen.com/", portrait=False),
 P("Tuur Van Balen", None, None, "Belgium / United Kingdom", ["designer", "artist"], ["speculative"],
   "Belgian artist whose Pigeon d'Or brought DIY synthetic biology into design; works with Revital Cohen as Cohen Van Balen.",
   "比利时艺术家，Pigeon d'Or 把 DIY 合成生物学带入设计；与 Revital Cohen 以 Cohen Van Balen 名义合作。",
   url="https://www.cohenvanbalen.com/", portrait=False),
 # src: Wikipedia "Alexandra Daisy Ginsberg" (born 1982, British and South African).
 P("Alexandra Daisy Ginsberg", 1982, None, "United Kingdom / South Africa", ["artist", "designer", "writer"], ["speculative"],
   "Artist who works with synthetic biology and ecology, from E. chromi and Synthetic Aesthetics to Designing for the Sixth Extinction.",
   "以合成生物学与生态为题的艺术家，作品从 E. chromi、Synthetic Aesthetics 到 Designing for the Sixth Extinction。",
   wiki="Alexandra Daisy Ginsberg"),
 # src: Wikipedia "Sputniko!" (born 1 July 1985, Japanese); V&A: Hiromi Ozaki, b. 1985, Britain/Japan.
 P("Sputniko!", 1985, None, "Japan / United Kingdom", ["artist", "designer"], ["speculative"],
   "Japanese-British artist (Hiromi Ozaki) whose pop music videos and devices, from Menstruation Machine on, put gender and technology on screen.",
   "日英艺术家（尾崎ヒロミ），从 Menstruation Machine 开始，以流行音乐影像和装置呈现性别与技术。",
   zh="スプツニ子!", wiki="Sputniko!"),
 # src: Wikipedia "Thomas Thwaites (designer)" (year of birth missing; British; RCA DI MA 2009).
 P("Thomas Thwaites", None, None, "United Kingdom", ["designer"], ["speculative"],
   "British designer who built a toaster from scratch and later lived as a goat, testing big systems through one person's body.",
   "英国设计师，从零造出一台烤面包机，后来又尝试“当一只山羊”，用一个人的身体去检验庞大的系统。",
   wiki="Thomas Thwaites (designer)"),
 # src: https://superflux.in/about/ (loads); en.wikipedia "Anab_Jain" = 404.
 P("Anab Jain", None, None, "India / United Kingdom", ["designer", "futurist"], ["speculative"],
   "Co-founder of Superflux with Jon Ardern, an RCA Design Interactions graduate who turns futures research into films, objects and installations.",
   "与 Jon Ardern 共同创立 Superflux，皇家艺术学院 Design Interactions 毕业，把未来研究做成影片、物件与装置。",
   url="https://superflux.in/about/", portrait=False),
 P("Jon Ardern", None, None, "United Kingdom", ["designer"], ["speculative"],
   "Co-founder of Superflux, who leads the making of its prototypes, from the 5th Dimensional Camera to Drone Aviary.",
   "Superflux 联合创始人，负责其原型制作，从 5th Dimensional Camera 到 Drone Aviary。",
   url="https://superflux.in/about/", portrait=False),
 # src: http://www.burtonnitta.co.uk/ (About page; news/history lists Michael Burton's The Race 2007, Future Farm 2007, Astronomical Bodies 2010).
 P("Michael Burton", None, None, "United Kingdom", ["designer", "artist"], ["speculative"],
   "British designer who, alone and then with Michiko Nitta as Burton Nitta, imagines bodies remade by food, microbes and nanotechnology.",
   "英国设计师，先独立创作，后与 Michiko Nitta 组成 Burton Nitta，设想被食物、微生物与纳米技术重塑的身体。",
   url="http://www.burtonnitta.co.uk/", portrait=False),
 P("Michiko Nitta", None, None, "Japan / United Kingdom", ["designer", "artist"], ["speculative"],
   "Japanese designer, half of Burton Nitta, whose work on food and the body runs from Algaculture to Republic of Salivation.",
   "日本设计师，Burton Nitta 成员之一，关注食物与身体，作品从 Algaculture 到 Republic of Salivation。",
   url="http://www.burtonnitta.co.uk/", portrait=False),
 # src: http://www.susanasoares.com/ (Work list: Bee's, Pathogen Hunter, Insects au gratin, Urpflanze).
 P("Susana Soares", None, None, "Portugal / United Kingdom", ["designer"], ["speculative"],
   "Portuguese designer who works with scientists on the senses, insects and food, from Bee's to Insects au Gratin.",
   "葡萄牙设计师，与科学家合作研究感官、昆虫与食物，作品从 Bee's 到 Insects au Gratin。",
   url="http://www.susanasoares.com/", portrait=False),
 # src: http://onkarkular.com/ (loads, title ": Onkar Kular"; refuses bare curl UA with 406).
 P("Onkar Kular", None, None, "United Kingdom", ["designer"], ["speculative"],
   "British designer and RCA tutor who made The MacGuffin Library and I Cling to Virtue with Noam Toran and Keith R. Jones.",
   "英国设计师、皇家艺术学院导师，与 Noam Toran、Keith R. Jones 合作 The MacGuffin Library 和 I Cling to Virtue。",
   url="http://onkarkular.com/", portrait=False),
 # src: Wikipedia "Marguerite Humeau" (born 1986, French).
 P("Marguerite Humeau", 1986, None, "France", ["artist"], ["speculative"],
   "French artist who began at the RCA by reconstructing the voices of extinct creatures and now builds large speculative installations.",
   "法国艺术家，在皇家艺术学院以重建灭绝生物的声音起步，如今创作大型思辨装置。",
   wiki="Marguerite Humeau"),
 # src: Wayback aihasegawa.info (works list 2011-2021). No Wikipedia page found; born: no source.
 P("Ai Hasegawa", None, None, "Japan", ["artist", "designer"], ["speculative"],
   "Japanese artist whose speculative works on reproduction, from delivering a dolphin to (Im)possible Baby, question who may have children and how.",
   "日本艺术家，以生育为题的思辨作品从“生下海豚”到 (Im)possible Baby，追问谁能、以何种方式拥有孩子。",
   zh="长谷川爱", url="https://web.archive.org/web/20250216015532/https://aihasegawa.info/", portrait=False),
 # src: https://www.agihaines.com/ (loads).
 P("Agi Haines", None, None, "United Kingdom", ["designer", "artist"], ["speculative"],
   "British designer whose hyperreal sculptures of modified babies and organs ask how far medicine may reshape the body.",
   "英国设计师，以经改造的婴儿与器官的超写实雕塑，追问医学可以把身体重塑到何种程度。",
   url="https://www.agihaines.com/", portrait=False),
 # src: Wayback design-interactions.rca.ac.uk/zoe-papadopoulou (cohort 2007/9). zoepapadopoulou.com now hosts an unrelated wellness site, so not used.
 P("Zoe Papadopoulou", None, None, "Greece / United Kingdom", ["designer"], ["speculative"],
   "Design Interactions graduate who, with Cathrine Kramer, made The Cloud Project and an ice-cream van for public talks on science.",
   "Design Interactions 毕业生，与 Cathrine Kramer 合作 The Cloud Project 和一辆用于科学对话的冰淇淋车。",
   url="https://web.archive.org/web/20131030135930/http://www.design-interactions.rca.ac.uk/zoe-papadopoulou", portrait=False),
 # src: https://genomicgastronomy.com/about/ ("Zack Denfeld & Cathrine Kramer founded the Center for Genomic Gastronomy in 2010"; "They are artists").
 P("Cathrine Kramer", None, None, "Norway", ["artist"], ["speculative"],
   "Artist and co-founder, with Zack Denfeld, of the Center for Genomic Gastronomy, which studies the biotechnologies of food.",
   "艺术家，与 Zack Denfeld 共同创立 Center for Genomic Gastronomy，研究食物系统中的生物技术。",
   url="https://genomicgastronomy.com/about/", portrait=False),
 # src: https://www.julijonasurbonas.lt/ ; Wikipedia "Julijonas Urbonas" redirects to Euthanasia Coaster (Lithuanian; RCA DI PhD).
 P("Julijonas Urbonas", None, None, "Lithuania", ["artist", "designer"], ["speculative"],
   "Lithuanian artist and former amusement-park director who designs for gravity and the body, from the Euthanasia Coaster to the Lithuanian Space Agency.",
   "立陶宛艺术家、前游乐园负责人，围绕重力与身体创作，从 Euthanasia Coaster 到立陶宛太空署。",
   url="https://www.julijonasurbonas.lt/", portrait=False),
 # src: https://tobiasrevell.com/ (About: designer, Arup Foresight, PhD Goldsmiths, Haunted Machines, Strange Telemetry).
 P("Tobias Revell", None, None, "United Kingdom", ["designer", "futurist"], ["speculative"],
   "London designer and researcher, co-founder of Haunted Machines, whose RCA films imagined finance and synthetic biology in future cities.",
   "伦敦设计师与研究者，Haunted Machines 联合发起人，在皇家艺术学院以影片设想未来城市中的金融与合成生物学。",
   url="https://tobiasrevell.com/", portrait=False),
 # src: Wayback design-interactions.rca.ac.uk/jaemin-paik (profile and four projects). jaeminpaik.com squatted.
 P("Jaemin Paik", None, None, "South Korea", ["designer"], ["speculative"],
   "Korean designer whose RCA project When We All Live To 150 imagined family life as renewable contracts.",
   "韩国设计师，皇家艺术学院项目 When We All Live To 150 设想以可续签合同维系的家庭生活。",
   url="https://web.archive.org/web/20131010035424/http://www.design-interactions.rca.ac.uk/jaemin-paik", portrait=False),
 # ── from draft_rca2.py
 # src: Wikipedia "Nelly Ben Hayoun-Stépanian" (born 1985 [citation needed], France; MA Design Interactions, RCA)
 P("Nelly Ben Hayoun", 1985, None, "France / United Kingdom", ["designer", "filmmaker"], ["speculative"],
   "French designer of experiences who stages science as spectacle, from the Soyuz Chair to the International Space Orchestra.",
   "法国体验设计师，把科学变成奇观式体验，作品从联盟号座椅到国际太空乐团。", wiki="Nelly Ben Hayoun-Stépanian"),
 # src: https://davidbenque.com/ (no Wikipedia page; birth year not stated)
 P("David Benqué", None, None, "France / United Kingdom", ["designer"], ["speculative"],
   "Designer and researcher, a Design Interactions graduate, whose speculative work turned from synthetic biology to algorithms and prediction.",
   "设计师与研究者，毕业于 Design Interactions，思辨作品从合成生物学转向算法与预测。", url="https://davidbenque.com/", portrait=False),
 # src: Wikipedia "Sascha Pohflepp" (30 Jan 1978 Cologne – 17 Jun 2019 Berlin; MA Design Interactions RCA 2009)
 P("Sascha Pohflepp", 1978, 2019, "Germany", ["artist", "designer"], ["speculative"],
   "German artist and designer whose work on energy, synthetic biology and space asked how some imagined worlds come true and others are discarded.",
   "德国艺术家与设计师，围绕能源、合成生物学与太空创作，追问哪些想象的世界成真、哪些被舍弃。", wiki="Sascha Pohflepp"),
 # src: https://chriswoebken.com/ (no Wikipedia page; birth year not stated; RCA DI graduate 2007)
 P("Chris Woebken", None, None, "Germany / United States", ["designer"], ["speculative"],
   "Designer whose work, from Animal Superpowers to The Extrapolation Factory, uses play and participation to imagine other senses and futures.",
   "设计师，从“动物超能力”到 Extrapolation Factory，以游戏与参与想象别样的感官与未来。", url="https://chriswoebken.com/", portrait=False),
 # src: RCA DI page (Ilona Gaynor 2009–11); own site ilonagaynor.com (archived); no Wikipedia page, birth year not stated
 P("Ilona Gaynor", None, None, "United Kingdom", ["designer", "artist"], ["speculative"],
   "British designer who builds precise fictions about finance, crime and the law, from a designed black swan to reconstructed bank heists.",
   "英国设计师，以精确的虚构处理金融、犯罪与法律，从设计“黑天鹅”到重构银行劫案。",
   url="https://web.archive.org/web/20170211214812/http://www.ilonagaynor.co.uk:80/Everything_Ends_In_Chaos/", portrait=False),
 # src: RCA DI page (Kevin Grennan 2009–11); no Wikipedia page, birth year not stated
 P("Kevin Grennan", None, None, "Ireland / United Kingdom", ["designer"], ["speculative"],
   "Irish designer whose Design Interactions work questioned anthropomorphism in human–robot relations.",
   "爱尔兰设计师，在 Design Interactions 期间的作品质疑人机关系中的拟人化。",
   url="https://web.archive.org/web/20130513053424/http://www.kevingrennan.com/the-smell-of-control-fear-focus-trust/", portrait=False),
 # src: RCA DI page (Johanna Schmeer, first year in Feb 2014; UdK Berlin visual communication); no Wikipedia page
 P("Johanna Schmeer", None, None, "Germany", ["designer"], ["speculative"],
   "German designer working on speculative products from biotechnology and nanotechnology, trained in Berlin and at the RCA's Design Interactions.",
   "德国设计师，关注生物与纳米技术带来的思辨产品，曾在柏林艺术大学与皇家艺术学院 Design Interactions 学习。",
   url="https://web.archive.org/web/20170309102135/http://johannaschmeer.com:80/bioplasticfantastic", portrait=False),
 # ── from draft_precursors_m.py
 # src: Wikipedia Buckminster Fuller (1895–1983)
 P("Buckminster Fuller", 1895, 1983, "United States", ["architect", "designer", "futurist"], ["speculative", "utopia"],
   "American designer of geodesic domes and the Dymaxion house and car, who argued for a comprehensive design science for 'Spaceship Earth'.",
   "美国设计师，网格穹顶与 Dymaxion 住宅、汽车的设计者，倡导为“地球号太空船”建立综合设计科学。", zh="巴克敏斯特·富勒", wiki="Buckminster Fuller"),
 # src: Wikipedia Constant Nieuwenhuys (1920–2005)
 P("Constant Nieuwenhuys", 1920, 2005, "Netherlands", ["artist", "architect"], ["speculative", "utopia"],
   "Dutch painter of CoBrA and the Situationists who spent nearly twenty years drawing and modelling New Babylon, a city for homo ludens.",
   "荷兰画家，CoBrA 与情境主义国际成员，用近二十年绘制与建模为“游戏的人”设计的新巴比伦。", wiki="Constant Nieuwenhuys"),
 # src: Wikipedia Yona Friedman (1923–2020)
 P("Yona Friedman", 1923, 2020, "Hungary / France", ["architect", "theorist"], ["speculative", "utopia"],
   "Hungarian-born French architect whose mobile architecture and Spatial City gave inhabitants the right to design their own homes.",
   "匈牙利出生的法国建筑师，以“移动建筑”与“空间城市”主张居民有权设计自己的住所。", wiki="Yona Friedman"),
 # src: Wikipedia Cedric Price (1934–2003)
 P("Cedric Price", 1934, 2003, "United Kingdom", ["architect"], ["speculative"],
   "English architect of the Fun Palace and Potteries Thinkbelt, who treated buildings as temporary, changeable services rather than monuments.",
   "英国建筑师，设计“欢乐宫”与“陶瓷带思想带”，把建筑当作临时、可变的服务而非纪念碑。", wiki="Cedric Price"),
 # src: Wikipedia Peter Cook (architect) (born 1936)
 P("Peter Cook", 1936, None, "United Kingdom", ["architect"], ["speculative"],
   "Founding member of Archigram and author of Plug-in City, later a teacher at the AA and the Bartlett.",
   "Archigram 创始成员、Plug-in City 的作者，后任教于建筑联盟学院与巴特雷特建筑学院。", wiki="Peter Cook (architect)"),
 # src: Wikipedia Ron Herron (1930–1994)
 P("Ron Herron", 1930, 1994, "United Kingdom", ["architect"], ["speculative"],
   "Archigram member who drew the Walking City and Instant City.",
   "Archigram 成员，绘制了“行走城市”与“瞬间城市”。", wiki="Ron Herron"),
 # src: Wikipedia Adolfo Natalini (1941–2020)
 P("Adolfo Natalini", 1941, 2020, "Italy", ["architect"], ["speculative"],
   "Co-founder of Superstudio in Florence in 1966, later an architect of buildings in historic European cities.",
   "1966 年在佛罗伦萨共同创立 Superstudio，后在欧洲历史城市中设计建筑。", wiki="Adolfo Natalini"),
 # src: Wikipedia Andrea Branzi (1938–2023)
 P("Andrea Branzi", 1938, 2023, "Italy", ["architect", "designer", "theorist"], ["speculative"],
   "Co-founder of Archizoom and author of No-Stop City, later a historian and theorist of Italian radical design.",
   "Archizoom 创始成员、No-Stop City 的作者，后成为意大利激进设计的史家与理论家。", wiki="Andrea Branzi"),
 # src: Wikipedia Ettore Sottsass (1917–2007)
 P("Ettore Sottsass", 1917, 2007, "Italy", ["designer", "architect"], ["speculative"],
   "Italian designer of Olivetti machines who drew The Planet as Festival, joined Global Tools and founded Memphis in 1981.",
   "意大利设计师，设计 Olivetti 机器，绘制《作为节日的星球》，参与 Global Tools，并于 1981 年创立 Memphis。", wiki="Ettore Sottsass"),
 # src: Wikipedia Kenzō Tange (1913–2005)
 P("Kenzō Tange", 1913, 2005, "Japan", ["architect"], ["speculative"],
   "Japanese architect whose 1960 Plan for Tokyo stretched the city across Tokyo Bay, and mentor of the Metabolists.",
   "日本建筑师，1960 年的东京规划把城市延伸到东京湾上，也是新陈代谢派的导师。", zh="丹下健三", wiki="Kenzō Tange"),
 # src: Wikipedia Kisho Kurokawa (1934–2007)
 P("Kisho Kurokawa", 1934, 2007, "Japan", ["architect"], ["speculative"],
   "Metabolist architect of Helix City and the Nakagin Capsule Tower.",
   "新陈代谢派建筑师，设计了螺旋城市与中银胶囊塔。", zh="黑川纪章", wiki="Kisho Kurokawa"),
 # src: Wikipedia Kiyonori Kikutake (1928–2011, per Pompidou record); page lead image is a building (Edo-Tokyo Museum), so no portrait
 P("Kiyonori Kikutake", 1928, 2011, "Japan", ["architect"], ["speculative"],
   "Metabolist architect of Marine City and other floating and tower cities.",
   "新陈代谢派建筑师，设计了海上城市及其他漂浮城市与塔状城市。", zh="菊竹清训", wiki="Kiyonori Kikutake", portrait=False),
 # src: Wikipedia Arata Isozaki (1931–2022)
 P("Arata Isozaki", 1931, 2022, "Japan", ["architect"], ["speculative"],
   "Japanese architect, trained under Tange, whose Clusters in the Air and Re-ruined Hiroshima paired future cities with ruins.",
   "日本建筑师，师从丹下健三，其“空中城市”与“再度废墟化的广岛”把未来城市与废墟并置。", zh="矶崎新", wiki="Arata Isozaki"),
 # src: Wikipedia Paolo Soleri (1919–2013); lead image is a caricature, so no portrait
 P("Paolo Soleri", 1919, 2013, "Italy / United States", ["architect"], ["speculative", "utopia"],
   "Italian-American architect who coined arcology and began building Arcosanti in the Arizona desert in 1970.",
   "意大利裔美国建筑师，创造“建筑生态学”一词，1970 年起在亚利桑那沙漠建造 Arcosanti。", wiki="Paolo Soleri", portrait=False),
 # src: Wikipedia Victor Papanek (b. 22 Nov 1923 Vienna, though sources vary 1923–27; d. 1998)
 P("Victor Papanek", 1923, 1998, "Austria / United States", ["designer", "theorist"], ["speculative"],
   "Austrian-American designer whose Design for the Real World attacked consumer design and called for design responsible to people and planet.",
   "奥地利裔美国设计师，《为真实的世界设计》抨击消费主义设计，呼吁对人与地球负责。", zh="维克多·帕帕奈克", wiki="Victor Papanek"),
 # src: Wikipedia Norman Bel Geddes (1893–1958)
 P("Norman Bel Geddes", 1893, 1958, "United States", ["designer"], ["speculative", "experiential"],
   "American stage and industrial designer whose book Horizons and the Futurama at the 1939 World's Fair sold streamlined futures to the public.",
   "美国舞台与工业设计师，其著作《地平线》与 1939 年世博会的 Futurama 向公众推销了流线型的未来。", wiki="Norman Bel Geddes"),
 # src: https://en.wikipedia.org/wiki/Joe_Colombo_(designer) (1930–1971). NB plain "Joe Colombo" redirects to the mob boss.
 P("Joe Colombo", 1930, 1971, "Italy", ["designer"], ["speculative"],
   "Italian designer of total living machines, the Visiona 1969 living room of the future and the Total Furnishing Unit shown at MoMA in 1972.",
   "意大利设计师，设计“生活机器”、1969 年 Visiona 的未来起居室及 1972 年在 MoMA 展出的整体家具单元。", wiki="Joe Colombo (designer)"),
 # src: Wikipedia Lebbeus Woods (1940–2012)
 P("Lebbeus Woods", 1940, 2012, "United States", ["architect", "artist"], ["speculative"],
   "American architect who drew unbuilt, often unbuildable architectures of conflict and crisis, from Berlin to Sarajevo.",
   "美国建筑师，绘制未建成、常常无法建造的冲突与危机建筑，从柏林到萨拉热窝。", wiki="Lebbeus Woods"),
 # src: Wikipedia Rem Koolhaas (born 1944)
 P("Rem Koolhaas", 1944, None, "Netherlands", ["architect", "theorist"], ["speculative"],
   "Dutch architect, co-author of Exodus and author of Delirious New York, co-founder of the Office for Metropolitan Architecture.",
   "荷兰建筑师，《出走》的合作者、《癫狂的纽约》作者，大都会建筑事务所（OMA）联合创始人。", zh="雷姆·库哈斯", wiki="Rem Koolhaas"),
 # src: Wikipedia Madelon Vriesendorp (born 1945, Bilthoven)
 P("Madelon Vriesendorp", 1945, None, "Netherlands", ["artist"], ["speculative"],
   "Dutch artist, co-founder of OMA, whose paintings, including Flagrant Délit on the cover of Delirious New York, gave its ideas their images.",
   "荷兰艺术家，OMA 联合创始人，她的画作（包括《癫狂的纽约》封面 Flagrant Délit）为其理念赋予图像。", wiki="Madelon Vriesendorp"),
 # src: Wikipedia Hans Hollein (30 Mar 1934 – 24 Apr 2014, Vienna)
 P("Hans Hollein", 1934, 2014, "Austria", ["architect", "artist"], ["speculative"],
   "Austrian architect who declared 'everything is architecture' and made the Aircraft Carrier City photomontages and the inflatable Mobile Office.",
   "奥地利建筑师，宣称“一切都是建筑”，创作“航空母舰城市”照片拼贴与充气的“移动办公室”。", wiki="Hans Hollein"),
]

ORGS = [
 O("dunne-raby", "Dunne & Raby", "studio", ["speculative"], "London, then New York", "伦敦，后迁纽约", "https://dunneandraby.co.uk/",
   "Anthony Dunne and Fiona Raby's studio, which named critical design and shaped speculative design through projects, teaching at the RCA and The New School, and books.",
   "Anthony Dunne 与 Fiona Raby 的工作室，提出“批判设计”，并通过作品、在皇家艺术学院与新学院的教学及著作塑造了思辨设计。", people="Anthony Dunne, Fiona Raby", wiki="Dunne & Raby"),
 # ── from draft_critical.py
 # src: Wikipedia "Gillian Crampton Smith" (moved to RCA in 1989 and built CRD); wayback snapshot of crd.rca.ac.uk 2001. End date not verified (became Interaction Design / Design Interactions mid-2000s).
 O("rca-crd", "Computer Related Design, Royal College of Art", "lab", ["speculative"], "London (from 1989)", "伦敦（1989 年起）", "http://web.archive.org/web/20011129200104/http://www.crd.rca.ac.uk:80/",
   "The RCA department and research studio where interaction design, Cultural Probes and Dunne's critical design took shape in the 1990s.",
   "皇家艺术学院的系与研究工作室，1990 年代交互设计、文化探针与 Dunne 的批判性设计在此成形。",
   people="Gillian Crampton Smith, Anthony Dunne, Fiona Raby, Bill Gaver, Durrell Bishop", founded=1989),
 # src: Goldsmiths eprints 5526/5527 (Interaction Research Studio, Equator project); Wikipedia "Bill Gaver". The studio moved to Northumbria University (research.northumbria.ac.uk/irs "We've moved"). Founding year not verified.
 O("interaction-research-studio", "Interaction Research Studio", "studio", ["speculative"], "Goldsmiths, London; later Northumbria University", "伦敦金史密斯学院，后迁至诺森比亚大学", "https://research.northumbria.ac.uk/irs/",
   "Bill Gaver's studio, which makes finished, curious devices such as the Drift Table and lives with them in people's homes to study design.",
   "Bill Gaver 的工作室，制作“漂移桌”等成品级的奇特设备，放进人们家中长期使用，以此研究设计。",
   people="Bill Gaver, Andy Boucher, John Bowers, Sarah Pennington, Brendan Walker"),
 # src: https://en.wikipedia.org/wiki/Droog_(company) (founded 1993 in Amsterdam); droog.com
 O("droog", "Droog", "studio", ["speculative"], "Amsterdam (founded 1993)", "阿姆斯特丹（1993 年成立）", "https://www.droog.com/",
   "The Dutch design label whose witty conceptual objects, from its 1993 Milan debut, made ideas the content of products.",
   "荷兰设计品牌，自 1993 年米兰首展起以机智的观念物件让“想法”成为产品的内容。",
   people="Gijs Bakker, Renny Ramakers, Jurgen Bey, Hella Jongerius, Martí Guixé", founded=1993, wiki="Droog (company)"),
 # src: https://en.wikipedia.org/wiki/Critical_Art_Ensemble (formed 1986, Tallahassee); critical-art.net
 O("critical-art-ensemble", "Critical Art Ensemble", "community", ["speculative"], "United States (formed 1986, Tallahassee)", "美国（1986 年成立于塔拉哈西）", "http://critical-art.net/",
   "Tactical-media collective whose performances and fake labs put biotechnology and surveillance before public judgement.",
   "战术媒体团体，以表演和假实验室把生物技术与监控交给公众评判。",
   people="Steve Kurtz, Hope Kurtz, Beatriz da Costa", founded=1986, wiki="Critical Art Ensemble"),
 # src: https://en.wikipedia.org/wiki/SymbioticA (laboratory launched in 2000 by Catts, Zurr, Miranda Grounds, Stuart Bunt); symbiotica.uwa.edu.au
 O("symbiotica", "SymbioticA", "lab", ["speculative"], "University of Western Australia, Perth (2000)", "西澳大学，珀斯（2000 年）", "https://www.symbiotica.uwa.edu.au/",
   "An artistic research lab inside a biology school, where artists use the tools of life science hands-on.",
   "设在生物学院中的艺术研究实验室，艺术家在此亲手使用生命科学的工具。",
   people="Oron Catts, Ionat Zurr, Miranda Grounds, Stuart Bunt", founded=2000, wiki="SymbioticA"),
 # src: https://en.wikipedia.org/wiki/The_Yes_Men (formation 1996); theyesmen.org
 O("yes-men", "The Yes Men", "community", ["speculative"], "United States (1996)", "美国（1996 年）", "https://theyesmen.org/",
   "Culture-jamming duo who impersonate corporations and agencies to stage the futures those bodies should, but will not, announce.",
   "文化干扰二人组，冒充企业与机构，替它们宣布那些本该宣布却不肯宣布的未来。",
   people="Andy Bichlbaum, Mike Bonanno", founded=1996, wiki="The Yes Men"),
 # src: https://www.bureauit.org/ (BIT's own site, Suicide Box 1996); Wikipedia Natalie Jeremijenko. Founding year not verified.
 O("bureau-inverse-technology", "Bureau of Inverse Technology", "studio", ["speculative"], "San Francisco / London", "旧金山 / 伦敦", "https://www.bureauit.org/",
   "An anonymous 'information agency' that built sensing devices, such as the Suicide Box, to produce data institutions would not collect.",
   "一个匿名的“情报机构”，制作“自杀盒”等感测装置，生产机构不愿收集的数据。",
   people="Natalie Jeremijenko"),
 # src: https://en.wikipedia.org/wiki/Institute_for_Applied_Autonomy (founded 1998); wayback appliedautonomy.com
 O("institute-applied-autonomy", "Institute for Applied Autonomy", "community", ["speculative"], "United States (1998)", "美国（1998 年）", "http://web.archive.org/web/20020124091728/http://www.appliedautonomy.com:80/",
   "Anonymous collective of 'contestational robotics' that built tools such as iSee and TXTmob for activists.",
   "从事“抗争式机器人”的匿名团体，为行动者制作 iSee、TXTmob 等工具。",
   founded=1998, wiki="Institute for Applied Autonomy"),
 # src: https://en.wikipedia.org/wiki/Interaction_Design_Institute_Ivrea (established 2001, closed 2006 per infobox; founding director Gillian Crampton Smith). Seed said 2001–05.
 O("idii", "Interaction Design Institute Ivrea", "institute", ["speculative"], "Ivrea, Italy (2001–2006)", "意大利伊夫雷亚（2001–2006）", "https://interactionivrea.org/en/index.asp",
   "Telecom Italia's graduate school of interaction design, where Arduino began and critical interaction design was taught.",
   "Telecom Italia 创办的交互设计研究生院，Arduino 在此诞生，批判性交互设计也在此教授。",
   people="Gillian Crampton Smith", founded=2001, wiki="Interaction Design Institute Ivrea"),
 # src: https://en.wikipedia.org/wiki/Survival_Research_Laboratories (founded 1978 by Mark Pauline, San Francisco); srl.org
 O("srl", "Survival Research Laboratories", "studio", ["speculative"], "San Francisco (1978)", "旧金山（1978 年）", "https://srl.org/",
   "Mark Pauline's machine-performance group, whose violent robot spectacles staged technology's destructive side.",
   "Mark Pauline 的机器表演团体，以暴烈的机器人奇观演出技术的破坏面。",
   people="Mark Pauline", founded=1978, wiki="Survival Research Laboratories"),
 # ── from draft_beyond.py
 # src: https://nextnature.org/en/about (core team in Eindhoven); Wikipedia Koert van Mensvoort (founder and director). Founding year not verified.
 O("nextnature", "Next Nature Network", "community", ["speculative"], "Eindhoven", "埃因霍温", "https://nextnature.org/en/about",
   "Dutch network and museum founded by Koert van Mensvoort that stages speculative products such as the NANO Supermarket to debate technology as nature.",
   "Koert van Mensvoort 创办的荷兰网络与博物馆，以思辨产品讨论“技术即自然”。", people="Koert van Mensvoort, Hendrik-Jan Grievink"),
 # src: V&A Rare Earthenware record ("nomadic studio Unknown Fields Division, founded by Liam Young and Kate Davies and based at the Architectural Association (AA) in London"). Founding year not verified.
 O("unknownfields", "Unknown Fields Division", "studio", ["speculative"], "London (Architectural Association)", "伦敦（建筑联盟学院）", "https://www.unknownfieldsdivision.com/",
   "Nomadic design studio at the Architectural Association that travels to mines, dumps and factories at the ends of global supply chains.",
   "建筑联盟学院的游牧式设计工作室，前往全球供应链末端的矿山、垃圾场与工厂考察。", people="Liam Young, Kate Davies"),
 # src: Walker Art Center reader, Dec 2011 ("An Amsterdam-based studio for design and research, Metahaven was founded by Vinca Kruk and Daniel van der Velden"). Founding year not verified; no Wikipedia page found.
 O("metahaven", "Metahaven", "studio", ["speculative"], "Amsterdam", "阿姆斯特丹", "https://metahaven.net/",
   "Amsterdam design and research studio whose identities, books and films for imagined states probe the politics of networks and transparency.",
   "阿姆斯特丹的设计与研究工作室，以为想象中的国家所做的视觉识别、书籍和影像探讨网络与透明的政治。", people="Vinca Kruk, Daniel van der Velden"),
 # src: Wikipedia "Art Museum Z33" (Hasselt; art, design and architecture; founding dates conflict 1996/2002 -> not given). z33.be returns 403 to scripts.
 O("z33", "Z33", "museum", ["speculative"], "Hasselt, Belgium", "比利时哈瑟尔特", "https://www.z33.be/",
   "Hasselt house for contemporary art, design and architecture whose 2007 Designing Critical Design gave critical design its first institutional show.",
   "哈瑟尔特的艺术、设计与建筑中心，2007 年办了批判性设计的首个机构展。", wiki="Art Museum Z33"),
 # src: https://bcl.io/ (BCL: Biopresence since 2002, Common Flowers since 2008); Wayback bcl.io/project/biopresence (Shiho Fukuhara, Georg Tremmel). Base city not verified.
 O("bcl", "BCL", "studio", ["speculative"], "Japan / Europe", "日本 / 欧洲", "https://bcl.io/",
   "Artistic research group of Shiho Fukuhara and Georg Tremmel working with biotechnology, from DNA memorial trees to cloned GM carnations.",
   "福原志保与 Georg Tremmel 的艺术研究小组，以生物技术创作，从 DNA 纪念树到克隆转基因康乃馨。", people="Shiho Fukuhara, Georg Tremmel"),
 # src: https://www.takram.com/about (studios in Tokyo, London, New York, Shanghai). Founding year not verified; Wikipedia "Takram" is an Iranian village (do not link).
 O("takram", "Takram", "studio", ["speculative"], "Tokyo and London", "东京与伦敦", "https://www.takram.com/",
   "Tokyo design-engineering firm whose speculative pieces, such as the Shenu artificial organs, sit beside its commercial product and service work.",
   "东京的设计工程公司，Shenu 人工器官等思辨作品与其商业产品和服务设计并行。", people="Kinya Tagawa"),
 # ── from draft_rca1.py
 # src: Wayback of auger-loizeau.com (2019 capture, their own site) replaces the v1 nolink entry; the live domain is squatted.
 O("auger-loizeau", "Auger-Loizeau", "studio", ["speculative"], "London", "伦敦",
   "https://web.archive.org/web/20190720063251/http://www.auger-loizeau.com/projects",
   "James Auger and Jimmy Loizeau's speculative design partnership: Audio Tooth Implant, Afterlife, Carnivorous Domestic Entertainment Robots, Happylife.",
   "James Auger 与 Jimmy Loizeau 的思辨设计搭档：Audio Tooth Implant、Afterlife、Carnivorous Domestic Entertainment Robots、Happylife。",
   people="James Auger, Jimmy Loizeau",
   note=("Their old domain is no longer theirs; the link goes to an archived copy of their site.", "其旧域名已不归他们所有，链接指向其网站的存档。")),
 # src: https://www.cohenvanbalen.com/ (title "REVITAL COHEN & TUUR VAN BALEN"; work 2008-).
 O("cohen-van-balen", "Cohen Van Balen", "studio", ["speculative"], "London", "伦敦", "https://www.cohenvanbalen.com/",
   "Revital Cohen and Tuur Van Balen's practice, moving from RCA speculative design to art about bodies, animals and production: The Immortal, 75 Watt, Sterile.",
   "Revital Cohen 与 Tuur Van Balen 的工作室，从皇家艺术学院的思辨设计走向关于身体、动物与生产的艺术：The Immortal、75 Watt、Sterile。",
   people="Revital Cohen, Tuur Van Balen"),
 # src: http://www.burtonnitta.co.uk/ ("10 years of Burton Nitta", posted 3 Jan 2020; copyright 2010-2020).
 O("burton-nitta", "Burton Nitta", "studio", ["speculative"], "London", "伦敦", "http://www.burtonnitta.co.uk/",
   "Michael Burton and Michiko Nitta's studio for speculative work on food, the body and other species: Algaculture, Republic of Salivation, New Organs of Creation.",
   "Michael Burton 与 Michiko Nitta 的工作室，以食物、身体与其他物种为题：Algaculture、Republic of Salivation、New Organs of Creation。",
   people="Michael Burton, Michiko Nitta", founded=2010),
 # src: https://genomicgastronomy.com/about/ (founded 2010 by Zack Denfeld & Cathrine Kramer).
 O("genomic-gastronomy", "Center for Genomic Gastronomy", "lab", ["speculative"], "Dublin and elsewhere", "都柏林等地", "https://genomicgastronomy.com/",
   "Artist-led research group that studies the biotechnologies and biodiversity of human food systems through meals, exhibitions and publications.",
   "由艺术家主导的研究团体，以餐食、展览和出版研究人类食物系统中的生物技术与生物多样性。",
   people="Zack Denfeld, Cathrine Kramer", founded=2010),
 # src: https://research.gold.ac.uk/id/eprint/2316/ (EPSRC-funded two-year project at Goldsmiths Interaction Research Studio; book 2009). materialbeliefs.com returns 410, so the Goldsmiths record is the link.
 O("material-beliefs", "Material Beliefs", "lab", ["speculative"], "Goldsmiths, University of London", "伦敦大学金史密斯学院", "https://research.gold.ac.uk/id/eprint/2316/",
   "EPSRC-funded project at Goldsmiths that put designers in bioengineering labs to make prototypes for public debate, led by Tobie Kerridge.",
   "金史密斯学院由 EPSRC 资助的项目，由 Tobie Kerridge 主持，让设计师进入生物工程实验室，为公共讨论制作原型。",
   people="Tobie Kerridge, Jacob Beaver, Sarah Pennington, James Auger, Jimmy Loizeau"),
 # ── from draft_rca2.py
 # src: Wayback of design-interactions.rca.ac.uk (2012 capture: programme, staff Anthony Dunne, Fiona Raby, James Auger, Noam Toran, Nina Pope, Tobie Kerridge …;
 #      student pages 2007/9 to 2013). Programme ran 2005–2015 under Anthony Dunne (see speculative.py P Anthony Dunne).
 O("rca-di", "Royal College of Art Design Interactions", "institute", ["speculative"], "London (2005–2015)", "伦敦（2005–2015）",
   "https://web.archive.org/web/20121223121503/http://www.design-interactions.rca.ac.uk:80/",
   "The RCA master's programme led by Anthony Dunne from 2005 to 2015, where critical and speculative design was taught and a generation of its practitioners trained.",
   "Anthony Dunne 于 2005–2015 年主持的皇家艺术学院硕士专业，教授批判与思辨设计，培养了这一领域的一代实践者。",
   people="Anthony Dunne, Fiona Raby, James Auger, Noam Toran, Tobie Kerridge, Nina Pope", founded=2005),
 # ── from draft_precursors_m.py
 # src: Wikipedia Archigram (British architectural group, London, 1961); Pompidou holds the group's drawings
 O("archigram", "Archigram", "studio", ["speculative"], "London (1961–1974)", "伦敦（1961–1974）", "https://en.wikipedia.org/wiki/Archigram",
   "London group of six architects whose magazine and drawings (Plug-in City, Walking City, Instant City) imagined a technological, disposable architecture.",
   "伦敦的六人建筑团体，其杂志与图纸（插入城市、行走城市、瞬间城市）构想了一种技术化、可抛弃的建筑。",
   people="Peter Cook, Warren Chalk, Dennis Crompton, David Greene, Ron Herron, Michael Webb", founded=1961, wiki="Archigram"),
 # src: https://en.wikipedia.org/wiki/Superstudio (Florence, 1966, Adolfo Natalini and Cristiano Toraldo di Francia; later Frassinelli, A. and R. Magris, Poli)
 O("superstudio", "Superstudio", "studio", ["speculative"], "Florence (1966–1978)", "佛罗伦萨（1966–1978）", "https://en.wikipedia.org/wiki/Superstudio",
   "Florentine radical architecture group whose Continuous Monument, Twelve Ideal Cities and Supersurface used utopian images to criticise architecture.",
   "佛罗伦萨的激进建筑团体，以“连续纪念碑”“十二座理想城市”“超级表面”等乌托邦图像批判建筑本身。",
   people="Adolfo Natalini, Cristiano Toraldo di Francia, Gian Piero Frassinelli, Alessandro Magris, Roberto Magris, Alessandro Poli", founded=1966, wiki="Superstudio"),
 # src: https://en.wikipedia.org/wiki/Archizoom_Associati (Florence; founders Branzi, Corretti, Deganello, Morozzi; Dario and Lucia Bartolini joined 1968; dissolved 1974;
 #      first exhibition Dec 1966 (Superarchitettura, Pistoia))
 O("archizoom", "Archizoom Associati", "studio", ["speculative"], "Florence (1966–1974)", "佛罗伦萨（1966–1974）", "https://en.wikipedia.org/wiki/Archizoom_Associati",
   "Florentine radical design group behind No-Stop City and the Superonda sofa, which pushed consumer society's logic to absurdity.",
   "佛罗伦萨的激进设计团体，No-Stop City 与 Superonda 沙发的作者，把消费社会的逻辑推向荒诞。",
   people="Andrea Branzi, Gilberto Corretti, Paolo Deganello, Massimo Morozzi, Dario Bartolini, Lucia Bartolini", founded=1966, wiki="Archizoom Associati"),
 # src: https://en.wikipedia.org/wiki/Ant_Farm_(group) (San Francisco, 1968, Chip Lord and Doug Michels)
 O("ant-farm", "Ant Farm", "studio", ["speculative"], "San Francisco (1968–1978)", "旧金山（1968–1978）", "https://en.wikipedia.org/wiki/Ant_Farm_(group)",
   "San Francisco art and architecture collective of inflatables, Cadillac Ranch and Media Burn, mixing counterculture, media and design.",
   "旧金山的艺术与建筑团体，以充气结构、凯迪拉克牧场与 Media Burn 混合反文化、媒介与设计。",
   people="Chip Lord, Doug Michels, Curtis Schreier, Hudson Marquez", founded=1968, wiki="Ant Farm (group)"),
 # src: https://de.wikipedia.org/wiki/Haus-Rucker-Co (Vienna, 1967, Laurids Ortner, Günter Zamp Kelp, Klaus Pinter; Oase Nr. 7 at documenta 5, 1972). No en page.
 O("haus-rucker-co", "Haus-Rucker-Co", "studio", ["speculative"], "Vienna (founded 1967)", "维也纳（1967 年成立）", "https://de.wikipedia.org/wiki/Haus-Rucker-Co",
   "Viennese group of pneumatic environments and perception devices, from the Mind Expander (1967) to Oase Nr. 7 at documenta 5 (1972).",
   "维也纳团体，创作充气环境与改变知觉的装置，从 Mind Expander（1967）到 documenta 5 的 Oase Nr. 7（1972）。",
   people="Laurids Ortner, Günter Zamp Kelp, Klaus Pinter, Manfred Ortner", founded=1967, wiki="de:Haus-Rucker-Co"),
 # src: https://en.wikipedia.org/wiki/Metabolism_(architecture) (manifesto at the World Design Conference, Tokyo, May 1960)
 O("metabolism", "Metabolism (Metabolist group)", "community", ["speculative"], "Tokyo (1960)", "东京（1960）", "https://en.wikipedia.org/wiki/Metabolism_(architecture)",
   "Japanese architects who launched Metabolism at the 1960 World Design Conference: megastructures and replaceable capsules for cities that grow like organisms.",
   "在 1960 年世界设计大会上发起新陈代谢派的日本建筑师：以巨构与可替换舱体建造像有机体一样生长的城市。",
   people="Kiyonori Kikutake, Kisho Kurokawa, Fumihiko Maki, Masato Otaka, Noboru Kawazoe", founded=1960, wiki="Metabolism (architecture)"),
 # src: Wikipedia Studio Alchimia ('Italian post-radical design group'); founded Milan 1976 by Alessandro Guerriero
 O("studio-alchimia", "Studio Alchimia", "studio", ["speculative"], "Milan (founded 1976)", "米兰（1976 年成立）", "https://en.wikipedia.org/wiki/Studio_Alchimia",
   "Milan post-radical design group around Alessandro Mendini whose 'banal' and redesigned objects mocked good taste.",
   "米兰的后激进设计团体，围绕 Alessandro Mendini，以“平庸”与“再设计”的物件嘲讽好品味。",
   people="Alessandro Guerriero, Alessandro Mendini, Ettore Sottsass, Andrea Branzi, Michele De Lucchi", founded=1976, wiki="Studio Alchimia"),
 # src: Wikipedia Memphis Group (Italian design collective, Milan; founded by Ettore Sottsass, Dec 1980; first collection Milan, 1981)
 O("memphis", "Memphis Group", "studio", ["speculative"], "Milan (1981–1987)", "米兰（1981–1987）", "https://en.wikipedia.org/wiki/Memphis_Group",
   "Ettore Sottsass's Milan collective whose 1981 collection of laminated, patterned furniture broke with modernist good form.",
   "Ettore Sottsass 在米兰创立的团体，1981 年的层压板图案家具系列与现代主义的“好形式”决裂。",
   people="Ettore Sottsass, Michele De Lucchi, Nathalie Du Pasquier, George Sowden, Martine Bedin, Matteo Thun, Shiro Kuramata", founded=1981, wiki="Memphis Group"),
]

EVENTS = [
 E(1960, "Metabolism manifesto launched at the World Design Conference, Tokyo", "新陈代谢派宣言在东京世界设计会议上发表",
   "Kikutake, Kurokawa, Maki, Otaka and Kawazoe present Metabolism 1960, proposing cities that grow and change like organisms.",
   "菊竹清训、黑川纪章、槙文彦、大高正人与川添登发表《新陈代谢 1960》，提出像生物一样生长与更替的城市。", kind="publication", fields=["speculative"], wiki="Metabolism (architecture)"),
 E(1961, "First issue of Archigram", "《Archigram》第一期出版",
   "Peter Cook, David Greene and friends publish the broadsheet that gives the London group its name and its pop, technological futures.",
   "Peter Cook、David Greene 等人出版这份单页刊物，伦敦这一团体由此得名，并开始其波普式的技术未来图景。", kind="publication", fields=["speculative"], wiki="Archigram"),
 E(1966, "Superstudio and Archizoom founded in Florence", "Superstudio 与 Archizoom 在佛罗伦萨成立",
   "Two groups of young Florentine architects start Italian radical design with the Superarchitettura exhibition in Pistoia.",
   "两组佛罗伦萨青年建筑师以皮斯托亚的“超级建筑”展开启意大利激进设计。", kind="founding", fields=["speculative"], wiki="Superstudio"),
 E(1972, "Italy: The New Domestic Landscape opens at MoMA", "“意大利：新的家居景观”在 MoMA 开幕",
   "Emilio Ambasz's exhibition sets Italian design products beside commissioned environments and counter-design proposals.",
   "Emilio Ambasz 策划的展览把意大利设计产品与委托制作的“环境”和反设计方案并置。", kind="event", fields=["speculative"], work="ambasz-1972-italy-new-domestic-landscape"),
 E(1999, "Hertzian Tales names 'critical design'", "《赫兹故事》提出“批判设计”",
   "Anthony Dunne's book, from his RCA doctorate, calls for electronic objects that provoke reflection instead of affirming the status quo.",
   "Anthony Dunne 由其皇家艺术学院博士论文写成的书，呼吁电子物件引发反思，而不是肯定现状。", kind="coinage", fields=["speculative"], work="dunne-1999-hertzian-tales-electronic-products"),
 E(2005, "Design Interactions programme opens at the Royal College of Art", "皇家艺术学院 Design Interactions 专业开设",
   "Anthony Dunne becomes head of the RCA's Design Interactions programme, which trains a decade of speculative designers.",
   "Anthony Dunne 出任该专业负责人，此后十年培养了一代思辨设计师。", kind="founding", fields=["speculative"], url="https://web.archive.org/web/20121223121503/http://www.design-interactions.rca.ac.uk:80/"),
 E(2008, "Design and the Elastic Mind at MoMA", "MoMA“设计与弹性思维”展",
   "Paola Antonelli's exhibition brings RCA speculative projects into a major museum beside science and engineering.",
   "Paola Antonelli 策划的展览把皇家艺术学院的思辨设计项目与科学、工程一起带进大型博物馆。", kind="event", fields=["speculative", "experiential"], work="antonelli-2008-design-elastic-mind"),
 E(2009, "What If... at Science Gallery Dublin", "都柏林科学画廊“如果……”展",
   "Dunne & Raby gather hypothetical products by Design Interactions graduates for a public science venue.",
   "Dunne 与 Raby 在面向公众的科学场馆展出 Design Interactions 毕业生的假想产品。", kind="event", fields=["speculative"], work="dunne-2009-what-if"),
 E(2013, "Speculative Everything published", "《思辨一切》出版",
   "Dunne and Raby's MIT Press book becomes the standard account of speculative design and its A/B manifesto.",
   "Dunne 与 Raby 在 MIT 出版社出版的这本书成为思辨设计及其 A/B 宣言的标准论述。", kind="publication", fields=["speculative"], work="dunne-2013-speculative-everything-design-fiction"),
]

LEADS = [
 # ── from draft_critical.py
 {"title": "Feral Robotic Dogs (Natalie Jeremijenko)", "why": "Start year inconsistent: SIGGRAPH archive 2001–05, seed 2002; archived xdesign.ucsd.edu/feralrobots page gives no project date. Needs Jeremijenko's own dating."},
 {"title": "GraffitiWriter (Institute for Applied Autonomy)", "why": "Only dated source is Ars Electronica 2000 (Award of Distinction); first showing/making year (1998?) not confirmed on the IAA's archived gw.html."},
 {"title": "Utility Pets (Elio Caccavale)", "why": "Caccavale's RADAR record says it began as his RCA Design Products MA thesis but gives no year; first dated show is Israel Museum 2005 (WMMNA post Jan 2005). 2003 unconfirmed."},
 {"title": "Accessories for Lonely Men (Noam Toran)", "why": "2001 per archived noamtoran.com, MoMA acquisition 2008 per Core77; no live project page or image found. Drafted the companion film Object for Lonely Men instead."},
 {"title": "Edge Town (Ben Hooker, Shona Kitchen)", "why": "No source found for the title, year or authors."},
 {"title": "Human Beans (Mickael Charbonnel, Chris Vanstone)", "why": "Not searched to a source in time; unverified."},
 {"title": "Stelarc, Ping Body (1996) or Third Hand (1980)", "why": "stelarc.org returned HTTP 500; Third Hand (1980) would be precursors anyway. Not drafted."},
 {"title": "Heath Bunting (work)", "why": "No single work chosen and verified; Heath Bunting has a Wikipedia page if a person/work record is wanted."},
 {"title": "Hella Jongerius / Martí Guixé Droog pieces", "why": "Kept Droog to two entries (Do Create, Tree-Trunk Bench) per the brief's cap."},
 {"title": "Krzysztof Wodiczko, Homeless Vehicle Project (1988–89)", "why": "Dated in Critical Vehicles contents; belongs to precursors (before 1990), not this sub."},
 # ── from draft_beyond.py
 {"title": "Under Tomorrow's Sky (Liam Young, 2012, MU Eindhoven)", "why": "liamyoung.org timed out; only a Blend Bureaux blog post confirms MU Eindhoven, Sept-Oct 2012. Needs the project page (liamyoung.org/projects/under-tomorrows-sky) or MU's page. Also check speculative2.py, which already has two Liam Young works."},
 {"title": "Blood Lamp (Mike Thompson, 2007)", "why": "Only 2009 press (LiveScience, Gizmodo) says 'built in 2007' at Design Academy Eindhoven. mike-thompson.com now belongs to a different Mike Thompson (a UI designer). No primary source found."},
 {"title": "HUMAN+: The Future of Our Species (Science Gallery Dublin, 15 Apr - 24 Jun 2011)", "why": "Dates confirmed by a search summary of the Science Gallery listing and the Nature review (doi 10.1038/473451a), but sciencegallery.com/human now 404s and Wayback has no snapshot. Needs a working source page (CCCB 2015 page is the later tour)."},
 {"title": "Biennale Internationale Design Saint-Étienne 2010", "why": "The theme was 'Téléportation' (curator Constance Rubini), not 'Prediction'. 'Prédiction' was the largest exhibition inside it (we-make-money-not-art, 18 Dec 2010). Only blog and press sources; needs the biennale's own archive page."},
 {"title": "Wellcome Collection shows of 2005–2015", "why": "Not researched: the web search budget ran out."},
 {"title": "The Yes Men, SurvivaBall (2006)", "why": "Skipped as instructed (the 'critical' worker drafts it)."},
 {"title": "Asian speculative design 2005–2015 (Chinese exhibitions/teaching, Japanese/Korean/Taiwanese works)", "why": "Only What If... (Beijing 2011), Takram's Shenu and BCL could be sourced. The web search budget ran out before others could be found."},
 {"title": "Biopresence: image", "why": "Drafted with sub 'critical', 2002 (BCL's own 'Since 2002'; the seed said 2004), but no image was found."},
 # ── from draft_rca1.py
 {"title": "Nanotopia (Michael Burton)", "why": "Year (seed 2006) not confirmed: his old site (michael-burton.co.uk, Wayback) is image-only; Burton Nitta history page omits it."},
 {"title": "The Race (Michael Burton, 2007)", "why": "Year confirmed on burtonnitta.co.uk news/history, but no project page with text or image found (old site image-only); could be drafted with url=burtonnitta newsandhistory and no image."},
 {"title": "Circumventive Organs (Agi Haines)", "why": "Project page https://www.agihaines.com/circumventive-organs loads (og image is a sitewide Wix image) but gives no year; seed 2013 unconfirmed."},
 {"title": "Attenborough Design Group (James Chambers, 2010)", "why": "Core77 (20 July 2010) and MoMA Talk to Me confirm it, but the MoMA object page is 403 to scripts and jameschambers.co.uk is now his chair workshop; no designer page."},
 {"title": "All That I Am (Koby Barhad, 2012)", "why": "kobybarhad.com is a JS app with no project route; no DI Wayback page; web search budget ran out before another source was found."},
 {"title": "The Superstitious Fund (Shing Tat Chung, 2012)", "why": "DI Wayback lists shing-tat-chung/superstitious-fund-project but the page itself is not archived."},
 {"title": "Biophilia: Organ Crafting (Veronica Ranner, 2011)", "why": "DI Wayback lists veronica-ranner/b-i-o-p-h-i-l-i but the page is not archived."},
 {"title": "Sixth Sense Propagator / Commoditised Warfare (Yosuke Ushigome)", "why": "DI Wayback page for Sixth Sense Propagator exists (first-year work, no year); Commoditised Warfare not found."},
 {"title": "The Minutine Space (Mikael Metthey)", "why": "No DI Wayback page for mikael-metthey; Metthey drafted only as co-author of Pathogen Hunter (2010)."},
 {"title": "The Monopoly of Legitimate Use (Tobias Revell, 2014)", "why": "Confirmed at https://tobiasrevell.com/The-Monopoly-of-Legitimate-Use-2014-05, but og:image is a 480px gif; left out to keep two per designer. Easy add with img=Bumper5web_o.jpg."},
 {"title": "Hacking Yoghurt (Tuur Van Balen)", "why": "No page on cohenvanbalen.com (404); not found elsewhere."},
 {"title": "Near Future Algae Symbiosis Suit (Burton Nitta)", "why": "Part of Algaculture, which is already in speculative.py."},
 {"title": "Uninvited Guests (Superflux, 2015)", "why": "Elsewhere: designfiction.py."},
 {"title": "E. chromi Wikipedia page", "why": "Not checked (Wikipedia API rate-limited during this run); add wiki= if 'E. chromi' exists."},
 # ── from draft_rca2.py
 {"title": "Swallowable Parfum (Lucy McRae, with Sheref Mansy)", "why": "Own page https://www.lucymcrae.net/swallowable-parfum confirms title and collaborator but gives no year; Wikipedia gives none; the cited Live Lab is 2013 and her Vimeo 'Swallowable Parfum – The Lab.' (83456125) is from Jan 2014. 2011 (seed) unconfirmed. Page og:image is a generic site image; use img https://images.squarespace-cdn.com/content/v1/59070617ebbd1a679b87f1de/1497503053218-QSZ7WC4WL9132SE0YG4J/LucyMcRae_Swallowable+Parfum_1900x1200px_07.jpg once the year is confirmed."},
 {"title": "LucyandBart (Lucy McRae, Bart Hess)", "why": "Own page https://www.lucymcrae.net/lucyandbart: a photographic collaboration with no dated single work; Wikipedia cites a Yatzer piece of 4 May 2008 only. No title+year for one work."},
 {"title": "Walden Note-Money / Electric Money / Crime Pays / 2 Million and 1AD (Austin Houldsworth)", "why": "Archived austinhouldsworth.co.uk pages confirm titles and content (Electric Money from an Intel brief at DI; Walden Note-Money part of a 3-year 'counter-fictional design' research project) but state no years. Born 1983 (his site)."},
 {"title": "Under Black Carpets (Ilona Gaynor)", "why": "Archived ilonagaynor.co.uk page says 'the project is currently ongoing' (LA bank heists around One Wilshire, with FBI/LAPD archives); no year stated."},
 {"title": "OpenSurgery (Frank Kolkman, 2015)", "why": "frankkolkman.com is an unconnected Cargo domain and no archived project page exists; web search budget exhausted before another source was found."},
 {"title": "The One-Way Ticket (Joseph Popper, 2012)", "why": "RCA DI page (Popper 2010–12) names it his thesis project, but the project page was not archived and josephpopper.com is parked; no image or film found."},
 {"title": "Belief Systems / Hello World (Bernd Hopfengärtner)", "why": "No RCA DI page under the usual slugs; hopfengaertner.com archive is empty. Not verified."},
 {"title": "The Energy Pilots (Elliott P. Montgomery)", "why": "RCA DI page (Montgomery 2009–11) lists The Energy Pilots, Symbiotic Households, Vehicular Acoustics Monitoring, Voices of Keystrokes; no project page or year archived (epmid.com is JS-only)."},
 {"title": "Human Hyena (Paul Gong)", "why": "No designer site or archived DI page found; not verified."},
 {"title": "Biomaids (Raphael Kim)", "why": "Archived DI page confirms the film (synthetic biology, 2nd year c. 2011–12) but no exact year; lower standing."},
 {"title": "A New Scottish Enlightenment (Mohammed J. Ali)", "why": "DI page (first year 2013) lists only 'Part 1: Energy'; title not found."},
 {"title": "LED Eyelash (Soomi Park); Hwang Kim; Dash MacDonald; Nitipak Samsen", "why": "Not in the archived DI project lists checked (Soomi Park: Vauxhall Through Teeth!, The Soul Catcher, Striving for 100% Privacy); not verified."},
 {"title": "Prospectus for a Future Body (Sascha Pohflepp?)", "why": "Not among the works listed on pohflepp.com/pohflepp.net archives; probably misremembered."},
 {"title": "New Survivalism (Jessica Charlesworth & Tim Parsons)", "why": "Not checked: web search budget exhausted."},
 # ── from draft_precursors_m.py
 {"title": "Coop Himmelb(l)au, Villa Rosa", "why": "Studio page (coop-himmelblau.at/projects/villa-rosa, has images) gives no year; Wikipedia lists 1966–1970, the seed says 1968. Not drafted until the year is settled."},
 {"title": "Archigram / David Greene, Living Pod (1966)", "why": "Pompidou record confirms 1966, project by David Greene, but no image online (MoMA bot wall); dropped to keep images."},
 {"title": "Archigram magazine (1961–1974)", "why": "Covered by the Archigram group record; no page with issue dates and image reachable (Archigram Archival Project redirects to a repository stub)."},
 {"title": "El Lissitzky, Wolkenbügel (1924–25)", "why": "No en Wikipedia page under that title; Commons search was rate-limited; not verified."},
 {"title": "Georgy Krutikov, Flying City (1928)", "why": "Only the person page found (lead image is his portrait); no source page with an image of the work."},
 {"title": "Guy Debord / Asger Jorn, The Naked City (1957)", "why": "No Wikipedia page and no museum page reached (web search budget exhausted)."},
 {"title": "Kenzo Tange, A Plan for Tokyo 1960", "why": "No museum page found (Pompidou has no record; MoMA blocked); the Wikipedia image is a local non-free file. Facts are in Wikipedia Metabolism (Tokyo Bay plan, presented on NHK Jan 1961)."},
 {"title": "Buckminster Fuller, Dymaxion House (1929)", "why": "Wikipedia gives no first-showing year (says completed 1930 after two years' work); MoMA pages blocked. Dymaxion car drafted instead."},
 {"title": "Haus-Rucker-Co, Oase Nr. 7 (1972, documenta 5)", "why": "Facts confirmed on de.wikipedia, but no page with an image reached; Mind Expander 1 drafted instead."},
 {"title": "Ant Farm, Inflatocookbook / House of the Century / Dolphin Embassy", "why": "Inflatocookbook year conflicts (Wikipedia 1971, Open Library 1970); Dolphin Embassy not in Wikipedia; Media Burn drafted instead."},
 {"title": "Lebbeus Woods, Centricity (1987)", "why": "Not found on his blog search; no other source reached."},
 {"title": "Reyner Banham and François Dallegret, 'A Home Is Not a House' (Art in America, 1965)", "why": "No DOI or publisher/repository page reached to confirm issue and date."},
 {"title": "Banham, NER group, The Ideal Communist City (1968 It. / 1971 Eng.)", "why": "Not in Open Library; no Wikipedia page for the NER group; unverified."},
 {"title": "Alexander Brodsky and Ilya Utkin, paper architecture", "why": "Pompidou has 'Tortue errante dans le labyrinthe d'une grande ville' (1984), but no reproduction online; dropped for lack of image."},
 {"title": "Krzysztof Wodiczko, Homeless Vehicle (1988)", "why": "Wikipedia gives 1987–89 / 1988–89; no project or museum page with an image reached."},
 {"title": "Joe Colombo, Total Furnishing Unit (1972) / Verner Panton, Visiona 2 (1970)", "why": "Wikipedia (Joe Colombo (designer)) confirms the MoMA 1972 showing but gives no own page or image; not drafted."},
 {"title": "Global Tools (1973)", "why": "No Wikipedia page; no source page reached for founding date and members, so no O record drafted."},
 {"title": "Studio Alchimia / Memphis first collection (1981) as works", "why": "Drafted only as group records."},
 {"title": "Gruppo 9999, UFO, Gianni Pettena", "why": "Pompidou records exist (9999 'Los Angeles Megastructtura' 1966; UFO 'Villaggio ANAS' 1970; Pettena 'Grass Architecture' 1971) with images; left for a later pass."},
]
