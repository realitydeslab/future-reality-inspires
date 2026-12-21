"""Works that were on the published site (curated 17–18 Dec 2026) but whose source records were lost before the 21 Dec
rebuild. Restored 21 Dec 2026 from the published data/entries.json with their ids unchanged, so links keep working.
The Black Quantum Futurism entry (ayewa-2014-…) is not restored: it points to phillips-2016-black-quantum-futurism-theory."""
import _w
from _w import W

_w.FIELD = "sflit"

WORKS = [
 W("afro", "paper", 2016, "Afrofuturism 2.0 & the Black Speculative Arts Movement: Notes on a Manifesto", "Reynaldo Anderson", "Obsidian 42(1–2)",
   "https://www.jstor.org/stable/26383377",
   "The manifesto of the Black Speculative Arts Movement, founded in 2015 to join Afrofuturist art, design and scholarship.",
   "黑人推想艺术运动（BSAM，2015 年成立）的宣言，要把非洲未来主义的艺术、设计与学术连成一体。",
   id="anderson-2016-afrofuturism-2-0-black", field="futurisms", lenses=["black"]),
 W("after", "project", 2015, "Speculative Futures (community)", "Speculative Futures network", "Speculative Futures",
   "https://web.archive.org/web/20210416031503/http://speculativefutures.org/",
   "A global network of local meetup chapters for speculative design and futures practitioners, started in San Francisco by Phil Balagtas.",
   "面向思辨设计与未来实践者的全球地方聚会网络，由 Phil Balagtas 在旧金山发起。",
   id="speculative-futures-2014-speculative-futures-community", field="speculative", modes=["sharing"]),
 W("global", "book", 2009, "The Apex Book of World SF", "Lavie Tidhar (ed.)", "Apex Publications", "https://openlibrary.org/works/OL17494691W",
   "An anthology of SF from writers outside the Anglo-American centre that began a series and a movement.",
   "一部收录英美中心之外作者的科幻选集，开启了一个系列与一场运动。",
   id="tidhar-2009-apex-book-world-sf", field="sfstudies", also=["sflit"]),
 W("golden", "fiction", 1954, "Answer", "Fredric Brown", "Angels and Spaceships (Dutton), 1954", "",
   "All the computers of the universe are joined and asked whether there is a God; the answer is 'Yes, now there is.'",
   "全宇宙的计算机被连成一台，有人问它是否有上帝；它回答：“现在有了。”",
   id="brown-1954-answer", lenses=["ai"]),
 W("proto", "fiction", 1849, "Mellonta Tauta", "Edgar Allan Poe", "Godey's Lady's Book, February 1849", "",
   "A letter written from a balloon in the year 2848 that mocks the nineteenth century's certainties as quaint history.",
   "一封写于 2848 年气球上的信，把十九世纪的种种确信当作古怪的历史来嘲讽。",
   id="poe-1849-mellonta-tauta"),
]
