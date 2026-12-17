/* Future Reality Inspire — gallery app. Data: data/entries.js (window.NRI), details fetched after first paint. Strings: assets/i18n.js.
   Structure follows the Reality Design "Inspire" family (augmented / generative / neural …); adds field histories, key concepts,
   a timeline view and two facets: Amber Hu's four modes of futuring and critical lenses. */
(() => {
  "use strict";

  const DATA = window.NRI || { works: [], orgs: [], taxonomy: { fields: [] }, generated: "" };
  const I18N = window.NRI_I18N;
  const TAX = DATA.taxonomy;
  const FIELDS = TAX.fields;
  const GROUPS = TAX.field_groups || [{ id: "all", en: "", zh: "", fields: FIELDS.map((f) => f.id) }];
  const COLS = TAX.collections || [];
  const UPDATES = DATA.updates || [];
  let ORGS = DATA.orgs || [];
  const VIEWS = ["atlas", ...(UPDATES.length > 1 ? ["new"] : []), ...FIELDS.map((f) => f.id), "timeline", "orgs", "works", "papers", "starred"];
  const FILTERED = ["works", "papers"];
  const ERAS = [["1900", 0, 1944, "≤1944"], ["1945", 1945, 1969, "1945–69"], ["1970", 1970, 1989, "1970–89"], ["1990", 1990, 2009, "1990–2009"], ["2010", 2010, 2019, "2010s"], ["2020", 2020, 2030, "2020s"]];

  const worksById = Object.fromEntries(DATA.works.map((w) => [w.id, w]));
  const fieldById = Object.fromEntries(FIELDS.map((f) => [f.id, f]));
  const $ = (s, el = document) => el.querySelector(s);
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  const store = {
    get(k, d) { try { const v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch { return d; } },
    set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* storage unavailable */ } },
  };
  const qs = new URLSearchParams(location.search);
  let lang = ["en", "zh"].includes(qs.get("lang")) ? qs.get("lang") : store.get("fri-lang", (navigator.language || "").startsWith("zh") ? "zh" : "en");
  let stars = new Set(store.get("fri-stars", []).filter((id) => worksById[id]));
  const S = () => I18N[lang];
  const zh = () => lang === "zh";
  const nm = (o) => (o ? (zh() ? o.zh : o.en) : "");
  const pair = (list, k) => { const r = (list || []).find((x) => x[0] === k); return r ? (zh() ? r[2] : r[1]) : k; };
  const modeName = (k) => pair(TAX.modes, k);
  const lensName = (k) => pair(TAX.lenses, k);
  const kindName = (k) => pair(TAX.kinds, k);
  const statName = (k) => pair(TAX.status, k);
  const subOf = (w) => (fieldById[w.field]?.subs || []).find((s) => s.id === w.sub);
  const src = (p) => S().sources[p] || p;
  const T = (w, k) => (zh() ? w[k + "_zh"] || w[k] : w[k]) || "";
  const idea = (w) => (zh() ? w.idea_zh || w.idea_en : w.idea_en) || "";
  const orgById = () => Object.fromEntries(ORGS.map((o) => [o.id, o]));

  const blank = () => ({ q: "", fields: new Set(), modes: new Set(), lenses: new Set(), kinds: new Set(), status: new Set(), cols: new Set(), era: "", group: "", video: false, paper: false });
  const state = { view: "atlas", sub: "", sort: "new", oq: "", otype: "", ofield: "", ...blank() };
  let currentList = [];
  let openIndex = -1;
  let mediaIndex = 0;

  /* ---------- state <-> URL hash ---------- */
  const setOf = (p, k) => new Set((p.get(k) || "").split(",").filter(Boolean));
  const FACETS = [["fields", "f"], ["modes", "m"], ["lenses", "l"], ["kinds", "k"], ["status", "st"], ["cols", "col"]];
  function readHash() {
    const p = new URLSearchParams(location.hash.slice(1));
    state.view = VIEWS.includes(p.get("view")) ? p.get("view") : "atlas";
    FACETS.forEach(([k, q]) => (state[k] = setOf(p, q)));
    Object.assign(state, { q: p.get("q") || "", era: p.get("era") || "", sort: p.get("sort") || "new", group: p.get("grp") || "",
      video: p.get("v") === "1", paper: p.get("p") === "1", sub: p.get("sub") || "", otype: p.get("ot") || "", ofield: p.get("of") || "", oq: p.get("oq") || "" });
    return { work: p.get("w") };
  }
  function writeHash(workId) {
    const p = new URLSearchParams();
    if (state.view !== "atlas") p.set("view", state.view);
    if ((fieldById[state.view] || state.view === "new" || state.view === "timeline") && state.sub) p.set("sub", state.sub);
    if (FILTERED.includes(state.view)) {
      if (state.q) p.set("q", state.q);
      FACETS.forEach(([k, q]) => { if (state[k].size) p.set(q, [...state[k]].join(",")); });
      if (state.era) p.set("era", state.era);
      if (state.sort !== "new") p.set("sort", state.sort);
      if (state.group) p.set("grp", state.group);
      if (state.video) p.set("v", "1");
      if (state.paper) p.set("p", "1");
    }
    if (state.view === "orgs") {
      if (state.otype) p.set("ot", state.otype);
      if (state.ofield) p.set("of", state.ofield);
      if (state.oq) p.set("oq", state.oq);
    }
    if (workId) p.set("w", workId);
    history.replaceState(null, "", "#" + p.toString());
  }

  /* ---------- filtering ---------- */
  const inField = (w, f) => w.field === f || (w.also || []).includes(f);
  function haystack(w) {
    if (w._h) return w._h;
    return (w._h = [w.title, w.authors, w.venue, w.concept, w.concept_zh, w.description, w.description_zh, w.idea_en, w.idea_zh, w.note, w.paper?.venue, ...(w.keywords || []),
      ...(w.modes || []).map(modeName), ...(w.lenses || []).map(lensName), w.year].join(" ").toLowerCase());
  }
  let qLower = "";
  function matches(w, skip = "") {
    if (state.group && !(w.groups || []).includes(state.group)) return false;
    if (state.video && !w.video?.url) return false;
    if (state.paper && !w.paper?.url) return false;
    if (skip !== "fields" && state.fields.size && ![...state.fields].some((f) => inField(w, f))) return false;
    if (skip !== "modes" && state.modes.size && !(w.modes || []).some((x) => state.modes.has(x))) return false;
    if (skip !== "lenses" && state.lenses.size && !(w.lenses || []).some((x) => state.lenses.has(x))) return false;
    if (skip !== "kinds" && state.kinds.size && !state.kinds.has(w.kind)) return false;
    if (skip !== "status" && state.status.size && !state.status.has(w.status)) return false;
    if (skip !== "cols" && state.cols.size && !(w.collections || []).some((c) => state.cols.has(c))) return false;
    if (state.era) {
      const e = ERAS.find((x) => x[0] === state.era);
      if (!w.year || w.year < e[1] || w.year > e[2]) return false;
    }
    if (state.q && !haystack(w).includes(qLower)) return false;
    return true;
  }
  function sorted(list) {
    const arr = [...list];
    if (state.sort === "old") arr.sort((a, b) => (a.year || 9999) - (b.year || 9999));
    else if (state.sort === "title") arr.sort((a, b) => a.title.localeCompare(b.title));
    else arr.sort((a, b) => (b.featured ? 1 : 0) - (a.featured ? 1 : 0) || (b.year || 0) - (a.year || 0) || (b.date || "").localeCompare(a.date || ""));
    return arr;
  }

  /* ---------- cards ---------- */
  const poster = (w) => w.video?.poster || (w.images || [])[0]?.src || "";
  const img = (u, alt = "", ph = "", eager = false) => `<img loading="${eager ? "eager" : "lazy"}" decoding="async" src="${esc(u)}" alt="${esc(alt)}" onerror="this.outerHTML=this.dataset.ph||''" data-ph="${esc(ph)}">`;
  const venueOf = (w) => (w.venue && w.venue !== w.authors ? w.venue : "");
  const paperPh = (w) => `<div class="ph ph--paper"><span class="ph__venue mono">${esc(w.paper?.venue || kindName(w.kind))}</span><span class="ph__title">${esc(w.title)}</span></div>`;
  const thumb = (w, eager = false) => (poster(w) ? img(poster(w), "", paperPh(w), eager) : paperPh(w));
  const starBtn = (id, cls = "star") => `<button class="${cls}" type="button" data-star="${esc(id)}" aria-pressed="${stars.has(id)}" aria-label="${esc(S().star_aria)}">${stars.has(id) ? "★" : "☆"}</button>`;
  const badges = (w) => [
    w.featured ? `<span class="tag tag--hot">${esc(S().featured)}</span>` : "",
    w.status === "preprint" ? `<span class="tag tag--pre">${esc(statName("preprint"))}</span>` : "",
    (w.collections || []).includes("amber") ? `<span class="tag tag--amber">${esc(S().amber_badge)}</span>` : "",
    w.concept ? `<span class="tag tag--concept">${esc(T(w, "concept"))}</span>` : "",
    ...(w.modes || []).slice(0, 2).map((m) => `<span class="tag tag--mode tag--m-${esc(m)}">${esc(modeName(m))}</span>`),
    ...(w.lenses || []).slice(0, 1).map((l) => `<span class="tag">${esc(lensName(l))}</span>`)].join("");
  function card(w) {
    const marks = `${w.video?.url ? "▶" : ""}${w.paper?.url ? " ¶" : ""}`.trim();
    return `<div class="cardwrap">
      <button class="card" data-id="${esc(w.id)}" aria-label="${esc(w.title)}">
        <div class="card__media">${thumb(w)}
          <span class="br br--tl"></span><span class="br br--tr"></span><span class="br br--bl"></span><span class="br br--br"></span>
          <span class="card__src">${esc(kindName(w.kind))}${marks ? ` · ${marks}` : ""}</span>
          ${w.year ? `<span class="card__year">${w.year}</span>` : ""}
        </div>
        <div class="card__field mono">${esc(nm(fieldById[w.field]))}${subOf(w) ? ` / ${esc(nm(subOf(w)))}` : ""}</div>
        <div class="card__title">${esc(w.title)}</div>
        ${w.authors ? `<div class="card__meta">${esc(w.authors)}</div>` : ""}${venueOf(w) ? `<div class="card__venue mono">${esc(venueOf(w))}</div>` : ""}
        <div class="card__idea">${esc(idea(w))}</div>
        <div class="tags">${badges(w)}</div>
      </button>${starBtn(w.id)}
    </div>`;
  }

  /* ---------- progressive rendering ---------- */
  const lazyLists = new Map();
  let lazySeq = 0;
  const lazyIO = "IntersectionObserver" in window ? new IntersectionObserver((entries) => entries.forEach((e) => { if (e.isIntersecting) more(e.target); }), { rootMargin: "1200px 0px" }) : null;
  function fill(el, list, fn, first = 24, step = 36) {
    if (!el) return;
    if (!lazyIO || list.length <= first) { el.innerHTML = list.map(fn).join(""); return; }
    const id = String(++lazySeq);
    el.innerHTML = list.slice(0, first).map(fn).join("");
    lazyLists.set(id, { list, fn, i: first, step });
    const sentinel = document.createElement(el.tagName === "TBODY" ? "tr" : "div");
    sentinel.className = "lazy-sentinel";
    sentinel.dataset.lazy = id;
    if (el.tagName === "TBODY") sentinel.innerHTML = "<td colspan='9'></td>";
    el.append(sentinel);
    lazyIO.observe(sentinel);
  }
  function more(sentinel) {
    const job = lazyLists.get(sentinel.dataset.lazy);
    if (!job) { lazyIO.unobserve(sentinel); sentinel.remove(); return; }
    const next = job.list.slice(job.i, job.i + job.step);
    job.i += next.length;
    sentinel.insertAdjacentHTML("beforebegin", next.map(job.fn).join(""));
    if (job.i >= job.list.length) { lazyIO.unobserve(sentinel); sentinel.remove(); lazyLists.delete(sentinel.dataset.lazy); }
    requestAnimationFrame(() => { if (sentinel.isConnected && near(sentinel)) more(sentinel); });
  }
  const near = (el) => el.getBoundingClientRect().top < innerHeight + 1200;
  let scrollTick = false;
  addEventListener("scroll", () => {
    if (scrollTick) return;
    scrollTick = true;
    requestAnimationFrame(() => { scrollTick = false; document.querySelectorAll(".lazy-sentinel").forEach((el) => { if (near(el)) more(el); }); });
  }, { passive: true });
  function resetLazy() { if (lazyIO) lazyIO.disconnect(); lazyLists.clear(); }

  /* ---------- static text, tabs, chips ---------- */
  function applyStatic() {
    document.documentElement.lang = zh() ? "zh-CN" : "en";
    document.querySelectorAll("[data-i18n]").forEach((el) => { el.textContent = S()[el.dataset.i18n]; });
    document.querySelectorAll("[data-i18n-html]").forEach((el) => { el.innerHTML = S()[el.dataset.i18nHtml]; });
    $("#q").placeholder = S().search_ph;
    $("#langToggle").textContent = S().lang_toggle;
    const years = DATA.works.map((w) => w.year).filter(Boolean);
    const vis = DATA.works.filter(poster).length;
    $("#stats").innerHTML = [
      [S().stat_works, DATA.works.length], [S().stat_fields, `${FIELDS.length} · ${FIELDS.reduce((n, f) => n + f.subs.length, 0)}`],
      [S().stat_groups, ORGS.length], [S().stat_papers, DATA.works.filter((w) => w.paper?.url).length],
      [S().stat_visual, `${Math.round((100 * vis) / Math.max(1, DATA.works.length))}%`],
      [S().stat_span, years.length ? `${Math.min(...years)}–${Math.max(...years)}` : "—"],
    ].map(([k, v]) => `<div><dt>${k}</dt><dd>${v}</dd></div>`).join("");
    $("#tabs").innerHTML = VIEWS.map((v) => `<button role="tab" class="tab" data-view="${v}">${esc(fieldById[v] ? nm(fieldById[v]) : S()["tab_" + v])}${v === "starred" ? ` <span class="tab__count mono" id="starCount"></span>` : ""}</button>`).join("");
    $("#generated").textContent = DATA.generated ? S().updated(DATA.generated) : "";
    $("#empty").textContent = S().empty;
  }
  function chipRow(label, key, items) {
    const base = DATA.works.filter((w) => matches(w, key));
    const cur = state[key];
    return `<div class="chiprow"><span class="chiprow__label mono">${esc(label)}</span><div class="chips">${items.map(([k, text, test]) => {
      const n = base.filter(test).length;
      return n || cur.has(k) ? `<button class="chip" data-facet="${key}" data-val="${esc(k)}" aria-pressed="${cur.has(k)}">${esc(text)}<small>${n}</small></button>` : "";
    }).join("")}</div></div>`;
  }
  function renderChips() {
    $("#facetChips").innerHTML =
      chipRow(S().f_field, "fields", FIELDS.map((f) => [f.id, nm(f), (w) => inField(w, f.id)])) +
      chipRow(S().f_mode, "modes", TAX.modes.map(([k]) => [k, modeName(k), (w) => (w.modes || []).includes(k)])) +
      chipRow(S().f_lens, "lenses", TAX.lenses.map(([k]) => [k, lensName(k), (w) => (w.lenses || []).includes(k)])) +
      chipRow(S().f_kind, "kinds", TAX.kinds.map(([k]) => [k, kindName(k), (w) => w.kind === k])) +
      chipRow(S().f_status, "status", TAX.status.map(([k]) => [k, statName(k), (w) => w.status === k])) +
      chipRow(S().f_collection, "cols", COLS.map((c) => [c.id, nm(c), (w) => (w.collections || []).includes(c.id)]));
    $("#eraChips").innerHTML = ERAS.map(([k, , , label]) => `<button class="chip" data-era="${k}" aria-pressed="${state.era === k}">${label}</button>`).join("");
    const ac = $("#activeCreator");
    ac.hidden = !state.group;
    if (state.group) ac.innerHTML = `${esc(S().showing_by)} <strong>${esc(orgById()[state.group]?.name || state.group)}</strong> <button data-clear-group>${esc(S().clear_creator)}</button>`;
  }

  /* ---------- atlas (home) ---------- */
  const colCount = (c) => DATA.works.filter((w) => (w.collections || []).includes(c.id)).length;
  function featureBlock() {
    const fw = sorted(DATA.works.filter((w) => w.featured));
    if (!fw.length) return "";
    const w = fw[0];
    return `<section class="feature">
      <button class="feature__media" data-open="${esc(w.id)}" aria-label="${esc(w.title)}">${thumb(w)}
        <span class="br br--tl"></span><span class="br br--tr"></span><span class="br br--bl"></span><span class="br br--br"></span></button>
      <div class="feature__body">
        <span class="feature__kicker mono">${esc(S().featured_kicker)}</span>
        <h2 class="feature__title"><button data-open="${esc(w.id)}">${esc(w.title)}</button></h2>
        <p class="feature__who mono">${esc(w.authors || "")}${w.year ? ` · ${w.year}` : ""}${venueOf(w) || w.paper?.venue ? ` · ${esc(venueOf(w) || w.paper.venue)}` : ""}</p>
        <p class="feature__idea">${esc(idea(w))}</p>
        <p class="feature__why">${esc(T(w, "description") || S().featured_why)}</p>
        <div class="feature__actions"><button class="tour__start mono" data-open="${esc(w.id)}">${esc(S().featured_open)}</button>
          <button class="btn mono" data-go="${esc(w.field)}">${esc(nm(fieldById[w.field]))} →</button></div>
      </div></section>`;
  }
  function pathBlock() {
    const ws = DATA.works.filter((w) => (w.collections || []).includes("start") && !w.featured);
    if (!ws.length) return "";
    const order = FIELDS.map((f) => f.id);
    ws.sort((a, b) => order.indexOf(a.field) - order.indexOf(b.field));
    return `<section class="path"><div class="path__head"><h2 class="scat__title">${esc(S().path_title)}</h2><span class="scat__n mono">${ws.length}</span></div>
      <p class="scat__desc">${esc(S().path_lede)}</p><div class="strip">${ws.map(card).join("")}</div></section>`;
  }
  function modesBlock() {
    const ms = TAX.modes || [];
    if (!ms.length) return "";
    return `<section class="modes"><div class="path__head"><h2 class="scat__title">${esc(S().modes_title)}</h2></div>
      <p class="scat__desc">${S().modes_lede}</p>
      <div class="modes__grid">${ms.map(([k, en, zhn, den, dzh], i) => { const n = DATA.works.filter((w) => (w.modes || []).includes(k)).length;
        return `<button class="mode mode--${esc(k)}" data-mode-go="${esc(k)}"><span class="mode__num mono">${String(i + 1).padStart(2, "0")}</span>
          <span class="mode__name">${esc(zh() ? zhn : en)}</span><span class="mode__desc">${esc(zh() ? dzh : den)}</span><span class="mode__n mono">${esc(S().atlas_open(n))}</span></button>`; }).join("")}</div></section>`;
  }
  function groupsTeaser() {
    const picks = ORGS.filter((o) => o.image?.src).sort((a, b) => (b.n_works || 0) - (a.n_works || 0)).slice(0, 8);
    if (!picks.length) return "";
    return `<section class="teaser"><div class="path__head"><h2 class="scat__title">${esc(S().teaser_title)}</h2>
        <button class="module__all mono" data-go="orgs">${esc(S().teaser_all(ORGS.length))}</button></div>
      <p class="scat__desc">${esc(S().teaser_lede)}</p>
      <div class="faces">${picks.map((o) => `<button class="face" data-go="orgs" data-oq="${esc(o.name)}"><span class="face__img">${img(o.image.src, o.name)}</span>
        <span class="face__name">${esc(o.name)}</span><span class="face__meta mono">${esc((o.fields || []).map((f) => nm(fieldById[f])).slice(0, 2).join(" · "))}</span></button>`).join("")}</div></section>`;
  }
  function renderAtlas() {
    currentList = [];
    let num = 0;
    const fcard = (f) => {
      const i = ++num;
      const ws = DATA.works.filter((w) => w.field === f.id);
      const rank = (w) => (w.featured ? -2 : 0) + (w.video?.poster ? -1 : 0) + ((w.images || [])[0]?.w >= 600 ? -0.5 : 0);
      const shots = sorted(ws.filter(poster)).sort((a, b) => rank(a) - rank(b)).slice(0, 3);
      const subs = f.subs.map((s) => { const n = ws.filter((w) => w.sub === s.id).length; return n ? `<li><button data-go="${f.id}" data-go-sub="${s.id}">${esc(nm(s))}<small class="mono">${n}</small></button></li>` : ""; }).join("");
      return `<section class="fieldcard">
        <button class="fieldcard__media" data-go="${f.id}" aria-label="${esc(nm(f))}">${shots.map((w, j) => `<div class="kc__shot kc__shot--${"abc"[j]}">${thumb(w, true)}</div>`).join("")}
          <span class="br br--tl"></span><span class="br br--tr"></span><span class="br br--bl"></span><span class="br br--br"></span></button>
        <div class="fieldcard__body"><span class="fieldcard__num mono">${String(i).padStart(2, "0")}</span>
          <h2 class="fieldcard__title"><button data-go="${f.id}">${esc(nm(f))}</button></h2>
          <p class="fieldcard__desc">${esc(zh() ? f.desc_zh : f.desc_en)}</p>
          <ul class="sublist">${subs}</ul>
          <button class="tour__start mono" data-go="${f.id}">${esc(S().atlas_open(ws.length))}</button></div></section>`;
    };
    $("#atlas").innerHTML = featureBlock() + pathBlock() + modesBlock() + `<p class="keys__lede atlas__lede">${esc(S().atlas_lede)}</p>` +
      GROUPS.map((g) => `<h2 class="atlas__group mono">${esc(nm(g))}</h2><div class="atlas">${g.fields.map((id) => fieldById[id]).filter(Boolean).map(fcard).join("")}</div>`).join("") +
      groupsTeaser() +
      `<section class="cols"><h2 class="scat__title">${esc(S().collections)}</h2><p class="scat__desc">${esc(S().collections_lede)}</p>
        <div class="cols__grid">${COLS.map((c) => { const n = colCount(c); return n ? `<button class="colcard" data-col-go="${esc(c.id)}">
          <span class="colcard__n mono">${n}</span><span class="colcard__title">${esc(nm(c))}</span><span class="colcard__desc">${esc(zh() ? c.desc_zh : c.desc_en)}</span></button>` : ""; }).join("")}</div></section>`;
    return FIELDS.length;
  }

  /* ---------- field view ---------- */
  function renderField(f) {
    const primary = sorted(DATA.works.filter((w) => w.field === f.id));
    const also = sorted(DATA.works.filter((w) => w.field !== f.id && (w.also || []).includes(f.id)));
    const known = new Set(f.subs.map((s) => s.id));
    const other = primary.filter((w) => !known.has(w.sub));
    const cats = [...f.subs, ...(other.length ? [{ id: "_other", en: S().other_cat, zh: S().other_cat }] : []),
      ...(also.length ? [{ id: "_also", en: S().also_title, zh: S().also_title, desc_en: S().also_desc, desc_zh: S().also_desc }] : [])];
    const listOf = (id) => (id === "_other" ? other : id === "_also" ? also : primary.filter((w) => w.sub === id));
    const chip = (id, label, n) => `<button class="chip" data-sub="${esc(id)}" aria-pressed="${state.sub === id}">${esc(label)}<small>${n}</small></button>`;
    const people = ORGS.filter((o) => (o.fields || []).includes(f.id) && o.type !== "venue").slice(0, 14);
    const concepts = [...primary, ...also].filter((w) => w.concept).sort((a, b) => (a.year || 0) - (b.year || 0));
    $("#fieldHead").innerHTML = `<div class="fhead"><div class="fhead__main"><div class="starred__head"><span class="fieldcard__num mono">${String(FIELDS.indexOf(f) + 1).padStart(2, "0")}</span><h2 class="starred__title">${esc(nm(f))}</h2>
        <p class="starred__lede">${esc(zh() ? f.desc_zh : f.desc_en)}</p><p class="count mono">${esc(S().field_count(primary.length, also.length))}</p></div>
        ${f.history_en ? `<div class="fhist"><span class="chiprow__label mono">${esc(S().field_history)}</span><p>${esc(zh() ? f.history_zh : f.history_en)}</p></div>` : ""}</div><div class="fhead__side">
        ${concepts.length ? `<div class="fhead__people"><span class="chiprow__label mono">${esc(S().field_concepts)}</span><div class="links">${concepts.map((w) => `<button class="pill pill--concept" data-open="${esc(w.id)}" title="${esc(w.title)}">${esc(T(w, "concept"))} <small class="mono">${w.year || ""}</small></button>`).join("")}</div></div>` : ""}
        ${people.length ? `<div class="fhead__people"><span class="chiprow__label mono">${esc(S().field_people)}</span><div class="links">${people.map((o) => `<button class="pill" data-go="orgs" data-oq="${esc(o.name)}">${esc(o.name)}</button>`).join("")}</div></div>` : ""}</div></div>
      <div class="chips scat-chips">${chip("", S().all_cats, primary.length + also.length)}${cats.map((c) => { const n = listOf(c.id).length; return n ? chip(c.id, nm(c), n) : ""; }).join("")}</div>`;
    const section = (c) => { const ws = listOf(c.id); return ws.length ? `<section class="scat"><div class="scat__head"><h3 class="scat__title">${esc(nm(c))}</h3><span class="scat__n mono">${ws.length}</span></div>
        <p class="scat__desc">${esc(zh() ? c.desc_zh : c.desc_en)}</p><div class="grid" data-sub-grid="${esc(c.id)}"></div></section>` : ""; };
    const shown = state.sub ? cats.filter((c) => c.id === state.sub) : cats;
    $("#fieldGrid").innerHTML = shown.map(section).join("");
    shown.forEach((c) => fill($(`[data-sub-grid="${c.id}"]`), listOf(c.id), card, state.sub ? 24 : 8, 24));
    currentList = shown.flatMap((c) => listOf(c.id));
    return currentList.length;
  }

  /* ---------- timeline ---------- */
  function renderTimeline() {
    const g = GROUPS.find((x) => x.id === state.sub);
    const inG = (w) => !g || g.fields.some((f) => inField(w, f));
    const all = DATA.works.filter((w) => w.year && inG(w)).sort((a, b) => a.year - b.year || (a.date || "").localeCompare(b.date || "") || a.title.localeCompare(b.title));
    const chip = (id, label, n) => `<button class="chip" data-sub="${esc(id)}" aria-pressed="${state.sub === id}">${esc(label)}<small>${n}</small></button>`;
    const dec = (y) => (y < 1900 ? Math.floor(y / 100) * 100 : Math.floor(y / 10) * 10);
    const decs = [...new Set(all.map((w) => dec(w.year)))];
    $("#timelineHead").innerHTML = `<div class="starred__head"><h2 class="starred__title">${esc(S().tab_timeline)}</h2><p class="starred__lede">${esc(S().timeline_lede)}</p>
        <p class="count mono">${esc(S().n_works(all.length))}${all.length ? ` · ${all[0].year}–${all[all.length - 1].year}` : ""}</p></div>
      <div class="chips scat-chips">${chip("", S().all_cats, DATA.works.filter((w) => w.year).length)}${GROUPS.map((x) => chip(x.id, nm(x), DATA.works.filter((w) => w.year && x.fields.some((f) => inField(w, f))).length)).join("")}</div>
      <nav class="tl__jump mono">${decs.map((d) => `<a href="#" data-tl-jump="${d}">${d < 1900 ? d + "s" : d + "s"}</a>`).join("")}</nav>`;
    const item = (w) => `<button class="tl__item" data-open="${esc(w.id)}"><span class="tl__year mono">${w.year}</span>
        <span class="tl__thumb">${poster(w) ? img(poster(w)) : ""}</span>
        <span class="tl__body"><span class="tl__title">${esc(w.title)}</span><span class="tl__who">${esc(w.authors || "")}</span>
        <span class="tl__field mono">${esc(nm(fieldById[w.field]))} · ${esc(kindName(w.kind))}</span></span></button>`;
    $("#timelineList").innerHTML = decs.map((d) => `<section class="tl__decade" id="tl-${d}"><h3 class="tl__dec mono">${d < 1900 ? `${d}s` : `${d}s`}</h3><div class="tl__items" data-tl="${d}"></div></section>`).join("");
    decs.forEach((d) => fill($(`[data-tl="${d}"]`), all.filter((w) => dec(w.year) === d), item, 40, 60));
    currentList = all;
    return all.length;
  }

  /* ---------- What's New ---------- */
  function renderNew() {
    const u = UPDATES[0];
    const all = sorted(DATA.works.filter((w) => w.added === u.date));
    if (state.sub && !all.some((w) => w.field === state.sub)) state.sub = "";
    const chip = (id, label, n) => `<button class="chip" data-sub="${esc(id)}" aria-pressed="${state.sub === id}">${esc(label)}<small>${n}</small></button>`;
    const note = zh() ? u.note_zh : u.note_en;
    $("#newHead").innerHTML = `<div class="starred__head"><h2 class="starred__title">${esc(S().tab_new)}</h2>
        <p class="starred__lede">${esc(nm(u) || S().update_untitled)}${note ? " — " + esc(note) : ""}</p>
        <p class="count mono">${esc(u.date)} · ${esc(S().update_added(all.length))}</p></div>
      <div class="chips scat-chips">${chip("", S().all_cats, all.length)}${FIELDS.map((f) => { const n = all.filter((w) => w.field === f.id).length; return n ? chip(f.id, nm(f), n) : ""; }).join("")}</div>`;
    currentList = state.sub ? all.filter((w) => w.field === state.sub) : all;
    fill($("#newGrid"), currentList, card, 24, 36);
    $("#newFoot").innerHTML = UPDATES.length > 1 ? `<div class="updates">${UPDATES.slice(1).map((x) => `<p class="mono count">${esc(x.date)} · ${esc(nm(x) || S().update_untitled)} · ${esc(S().update_added(x.n))}</p>`).join("")}</div>` : "";
    return currentList.length;
  }

  /* ---------- groups & people ---------- */
  function renderOrgs() {
    currentList = [];
    if (!detailsReady) { $("#orgHead").innerHTML = `<p class="count mono">${esc(S().loading)}</p>`; $("#orgList").innerHTML = ""; return 1; }
    const q = state.oq.toLowerCase();
    const hit = (o, skip) => (skip === "t" || !state.otype || (state.otype === "_amber" ? o.amber : o.type === state.otype)) &&
      (skip === "f" || !state.ofield || (o.fields || []).includes(state.ofield)) &&
      (!q || [o.name, o.description, o.description_zh, o.note, o.based, ...(o.people || []), ...(o.known_for || [])].join(" ").toLowerCase().includes(q));
    const tchips = [["_amber", S().amber_picks], ...TAX.org_types.map((t) => [t[0], zh() ? t[2] : t[1]])].map(([k, label]) => {
      const n = ORGS.filter((o) => hit(o, "t") && (k === "_amber" ? o.amber : o.type === k)).length;
      return n || state.otype === k ? `<button class="chip" data-otype="${esc(k)}" aria-pressed="${state.otype === k}">${esc(label)}<small>${n}</small></button>` : ""; }).join("");
    const fchips = FIELDS.map((f) => { const n = ORGS.filter((o) => hit(o, "f") && (o.fields || []).includes(f.id)).length;
      return n || state.ofield === f.id ? `<button class="chip" data-ofield="${esc(f.id)}" aria-pressed="${state.ofield === f.id}">${esc(nm(f))}<small>${n}</small></button>` : ""; }).join("");
    const shown = ORGS.filter((o) => hit(o));
    $("#orgHead").innerHTML = `<div class="starred__head"><h2 class="starred__title">${esc(S().tab_orgs)}</h2><p class="starred__lede">${esc(S().orgs_lede)}</p>
        <p class="count mono">${esc(S().orgs_n(shown.length))}</p></div>
      <label class="search orgsearch"><span class="visually-hidden">${esc(S().search_label)}</span><input id="oq" type="search" autocomplete="off" placeholder="${esc(S().orgs_search)}" value="${esc(state.oq)}"></label>
      <div class="facets"><div class="chiprow"><span class="chiprow__label mono">${esc(S().f_org_type)}</span><div class="chips">${tchips}</div></div>
      <div class="chiprow"><span class="chiprow__label mono">${esc(S().f_field)}</span><div class="chips">${fchips}</div></div></div>`;
    const ocard = (o) => {
      const meta = [pair(TAX.org_types, o.type), zh() ? o.based_zh || o.based : o.based].filter(Boolean).join(" · ");
      const note = T(o, "note");
      return `<article class="org${o.amber ? " org--amber" : ""}">
        <a class="org__media" href="${esc(o.url)}" target="_blank" rel="noopener">${o.image?.src ? img(o.image.src, o.name) : ""}<span class="org__mono">${esc((o.name || "?").replace(/^(the)\s+/i, "").slice(0, 1))}</span></a>
        ${o.image?.credit ? `<span class="credit mono">${esc(o.image.credit)}${o.image.licence ? " · " + esc(o.image.licence) : ""}</span>` : ""}
        <div class="org__body"><h3 class="org__name"><a href="${esc(o.url)}" target="_blank" rel="noopener">${esc(o.name)} ↗</a></h3>
          <div class="org__meta mono">${esc(meta)}${o.amber ? ` · <span class="amber">${esc(S().amber_badge)}</span>` : ""}</div>
          ${o.people?.length ? `<div class="org__people mono">${esc(o.people.join(", "))}</div>` : ""}
          <p class="org__desc">${esc(T(o, "description"))}</p>
          ${note ? `<p class="org__note"><b class="mono">${esc(S().curator_note)}</b> ${esc(note)}</p>` : ""}
          ${o.known_for?.length ? `<p class="org__known mono">${esc(S().known_for)} ${esc(o.known_for.join(" · "))}</p>` : ""}
          <div class="tags">${(o.fields || []).map((f) => `<button class="tag tag--field" data-go="${esc(f)}">${esc(nm(fieldById[f]))}</button>`).join("")}</div>
          ${o.n_works ? `<button class="org__works mono" data-group="${esc(o.id)}">${esc(S().org_works(o.n_works))}</button>` : ""}</div></article>`;
    };
    const types = state.otype === "_amber" ? [["_amber", S().amber_picks, S().amber_picks, S().amber_lede, S().amber_lede]] : TAX.org_types;
    const groups = types.map((t) => [t, shown.filter((o) => (t[0] === "_amber" ? o.amber : o.type === t[0]))]).filter(([, g]) => g.length);
    $("#orgList").innerHTML = groups.map(([t, g]) => `<section class="scat"><div class="scat__head"><h3 class="scat__title">${esc(zh() ? t[2] : t[1])}</h3><span class="scat__n mono">${g.length}</span></div>
      <p class="scat__desc">${esc(zh() ? t[4] : t[3])}</p><div class="orgs" data-og="${esc(t[0])}"></div></section>`).join("");
    groups.forEach(([t, g]) => fill($(`.orgs[data-og="${t[0]}"]`), g, ocard, 9, 24));
    $("#oq").addEventListener("input", (e) => { clearTimeout(renderOrgs.t); renderOrgs.t = setTimeout(() => { state.oq = e.target.value.trim(); render(); const i = $("#oq"); i.focus(); i.setSelectionRange(i.value.length, i.value.length); }, 200); });
    return ORGS.length;
  }

  function renderWorks() {
    currentList = sorted(DATA.works.filter((w) => matches(w)));
    fill($("#grid"), currentList, card, 24, 36);
    $("#worksCount").textContent = S().n_works(currentList.length);
    return currentList.length;
  }
  function renderPapers() {
    currentList = sorted(DATA.works.filter((w) => w.paper?.url && matches(w)));
    $("#papersHead").innerHTML = `<p class="count mono">${esc(S().papers_n(currentList.length))} · ${esc(S().papers_lede)}</p>`;
    $("#paperTable").innerHTML = currentList.length ? `<table class="papers"><thead><tr><th>${esc(S().col_year)}</th><th>${esc(S().col_title)}</th><th>${esc(S().col_venue)}</th><th>${esc(S().col_field)}</th></tr></thead><tbody id="paperRows"></tbody></table>` : "";
    const row = (w) => `
      <tr><td class="mono">${w.year || ""}</td>
        <td><button class="papers__title" data-open="${esc(w.id)}">${esc(w.title)}</button><div class="papers__who">${esc(w.authors || "")}</div></td>
        <td class="papers__venue"><a href="${esc(w.paper.url)}" target="_blank" rel="noopener">${esc(w.paper.venue || "Link")} ↗</a>${w.status === "preprint" ? ` <span class="tag tag--pre">${esc(statName("preprint"))}</span>` : ""}</td>
        <td><span class="tag">${esc(nm(fieldById[w.field]))}</span>${subOf(w) ? ` <span class="tag">${esc(nm(subOf(w)))}</span>` : ""}</td></tr>`;
    fill($("#paperRows"), currentList, row, 60, 80);
    return currentList.length;
  }
  function renderStarred() {
    const list = DATA.works.filter((w) => stars.has(w.id));
    currentList = list;
    $("#starredHead").innerHTML = `<div class="starred__head">
        <h2 class="starred__title">${esc(S().starred_title)}</h2><p class="starred__lede">${esc(S().starred_lede)}</p>
        ${list.length ? `<div class="starred__actions">
          <button class="btn btn--accent mono" data-export="skill">${esc(S().export_skill)}</button>
          <button class="btn mono" data-export="readme">${esc(S().export_readme)}</button>
          <button class="btn mono" data-export="list">${esc(S().export_bib)}</button>
          <button class="btn mono" data-export="copy">${esc(S().copy_md)}</button>
          <button class="btn btn--quiet mono" data-export="clear">${esc(S().clear_stars)}</button></div>` : `<p class="starred__empty">${esc(S().starred_empty)}</p>`}</div>`;
    fill($("#starGrid"), list, card, 24, 36);
    return 1;
  }

  function render() {
    resetLazy();
    qLower = state.q.toLowerCase();
    document.querySelectorAll(".tab").forEach((t) => t.setAttribute("aria-selected", t.dataset.view === state.view));
    const f = fieldById[state.view];
    const pane = f ? "field" : state.view;
    document.querySelectorAll(".view").forEach((v) => v.classList.toggle("is-on", v.id === "view-" + pane));
    document.body.classList.toggle("is-sub", state.view !== "atlas");
    $("#q").value = state.q;
    $("#sort").value = state.sort;
    $("#filters").hidden = !FILTERED.includes(state.view);
    $("#hasVideo").setAttribute("aria-pressed", state.video);
    $("#hasPaper").setAttribute("aria-pressed", state.paper);
    $("#starCount").textContent = stars.size ? stars.size : "";
    renderChips();
    const n = f ? renderField(f) : { atlas: renderAtlas, new: renderNew, timeline: renderTimeline, orgs: renderOrgs, works: renderWorks, papers: renderPapers, starred: renderStarred }[state.view]();
    $("#empty").hidden = n > 0;
    writeHash();
  }

  /* ---------- player ---------- */
  function embed(v) {
    if (v.embeddable === false) {
      return `<a class="offsite" href="${esc(v.url)}" target="_blank" rel="noopener">${v.poster ? `<img src="${esc(v.poster)}" alt="">` : ""}
        <span class="offsite__btn mono">${esc(S().play_on(src(v.platform)))}</span><span class="offsite__note mono">${esc(S().only_on(src(v.platform)))}</span></a>`;
    }
    switch (v.platform) {
      case "youtube": return `<iframe class="frame" src="https://www.youtube-nocookie.com/embed/${esc(v.id)}?autoplay=1&rel=0&playsinline=1" allow="autoplay; fullscreen; picture-in-picture; encrypted-media" allowfullscreen title="Video"></iframe>`;
      case "vimeo": return `<iframe class="frame" src="https://player.vimeo.com/video/${esc(v.id)}?autoplay=1&dnt=1" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen title="Video"></iframe>`;
      case "x": {
        const light = document.documentElement.dataset.theme === "light" || (!document.documentElement.dataset.theme && matchMedia("(prefers-color-scheme: light)").matches);
        return `<iframe class="frame frame--tweet" src="https://platform.twitter.com/embed/Tweet.html?id=${esc(v.id)}&theme=${light ? "light" : "dark"}&dnt=true&lang=${lang}" allowfullscreen title="Post"></iframe>`;
      }
      case "mp4": return `<video src="${esc(v.url)}" controls autoplay playsinline muted></video>`;
      default: return `<a class="watch" href="${esc(v.url)}" target="_blank" rel="noopener">${esc(S().watch_on(src(v.platform)))}</a>`;
    }
  }
  const mediaItems = (w) => [...(w.video?.url ? [{ type: "video" }] : []), ...(w.images || []).map((im) => ({ type: "image", im }))];
  function credit(w, m) {
    if (!m) return "";
    if (m.type === "video") return w.video.credit ? `<p class="credit mono">${esc(S().video_by)} ${esc(w.video.credit)} · ${esc(src(w.video.platform))}</p>` : "";
    const im = m.im;
    return `<p class="credit mono">${esc(im.credit || "")}${im.licence ? " · " + esc(im.licence) : ""}${im.source ? ` · <a href="${esc(im.source)}" target="_blank" rel="noopener">${esc(S().image_source)}</a>` : ""}</p>`;
  }
  function showMedia(w) {
    const items = mediaItems(w);
    const m = items[mediaIndex];
    let main;
    if (!m) main = `<div class="paperview">${w.paper?.venue ? `<span class="mono ph__venue">${esc(w.paper.venue)}</span>` : ""}<h3>${esc(w.title)}</h3>
      <p class="mono">${esc(w.authors || "")}${w.year ? ` · ${w.year}` : ""}</p>${w.paper?.url ? `<a class="btn btn--accent mono" href="${esc(w.paper.url)}" target="_blank" rel="noopener">${esc(S().read_paper)}</a>` : ""}</div>`;
    else if (m.type === "video") main = embed(w.video);
    else main = `<img class="player__img" src="${esc(m.im.src)}" alt="${esc(w.title)}">`;
    const strip = items.length > 1 ? `<div class="mstrip">${items.map((it, i) => `<button class="mstrip__item" data-media="${i}" aria-pressed="${i === mediaIndex}">
        ${it.type === "video" ? (w.video.poster ? `<img src="${esc(w.video.poster)}" alt="">` : "") + '<span class="mstrip__play">▶</span>' : `<img src="${esc(it.im.src)}" alt="">`}</button>`).join("")}</div>` : "";
    $("#playerMedia").innerHTML = `<div class="player__main">${main}</div>${credit(w, m)}${strip}`;
  }
  function openWork(id) {
    const list = currentList.length ? currentList : DATA.works;
    openIndex = list.findIndex((w) => w.id === id);
    const w = list[openIndex] || worksById[id];
    if (!w) return;
    mediaIndex = 0;
    $("#player").dataset.id = w.id;
    showMedia(w);
    fillInfo(w);
    if (!$("#player").open) $("#player").showModal();
    writeHash(w.id);
  }
  function fillInfo(w) {
    const note = (label, body, cls = "") => (body ? `<div class="note ${cls}"><b>${esc(label)}</b><p>${esc(body)}</p></div>` : "");
    const f = fieldById[w.field];
    const fieldTags = [`<button class="tag tag--field" data-go="${esc(w.field)}" data-go-sub="${esc(w.sub || "")}">${esc(nm(f))}${subOf(w) ? " / " + esc(nm(subOf(w))) : ""}</button>`,
      ...(w.also || []).map((a) => `<button class="tag tag--field" data-go="${esc(a)}">${esc(nm(fieldById[a]))}</button>`)].join("");
    const facts = [...(w.modes || []).map((m) => `<button class="tag tag--mode tag--m-${esc(m)}" data-mode-go="${esc(m)}">${esc(modeName(m))}</button>`),
      ...(w.lenses || []).map((l) => `<button class="tag tag--col" data-lens-go="${esc(l)}">${esc(lensName(l))}</button>`)].join("");
    const kws = (w.keywords || []).map((k) => `<span class="tag tag--kw">${esc(k)}</span>`).join("");
    const cols = (w.collections || []).map((id) => COLS.find((c) => c.id === id)).filter(Boolean).map((c) => `<button class="tag tag--col" data-col-go="${esc(c.id)}">◎ ${esc(nm(c))}</button>`).join("");
    const groups = (w.groups || []).map((g) => orgById()[g]).filter(Boolean).map((o) => `<button data-group="${esc(o.id)}">${esc(o.name)}</button>`).join("");
    const p = w.paper || {};
    $("#playerInfo").innerHTML = `
      <div class="meta">${w.year || ""}${w.date && w.date.length > 4 ? ` (${esc(w.date)})` : ""} · ${esc(kindName(w.kind))}${w.status && w.status !== "other" ? " · " + esc(statName(w.status)) : ""}</div>
      <h2>${esc(w.title)}</h2>
      ${w.authors ? `<p class="authors mono">${esc(w.authors)}</p>` : ""}${venueOf(w) ? `<p class="venue mono">${esc(venueOf(w))}</p>` : ""}
      ${groups ? `<div class="who">${groups}</div>` : ""}
      ${starBtn(w.id, "star-inline mono")}
      ${T(w, "description") ? `<p>${esc(T(w, "description"))}</p>` : ""}
      ${note(S().idea, idea(w))}${w.concept ? note(S().concept, T(w, "concept"), "note--concept") : ""}${note(S().caveat, T(w, "note"), "note--caveat")}
      <div class="tags">${fieldTags}</div>${cols ? `<div class="tags">${cols}</div>` : ""}<div class="tags">${facts}</div><div class="tags">${kws}</div>
      <div class="actions">
        ${p.url ? `<a class="watch watch--paper" href="${esc(p.url)}" target="_blank" rel="noopener">¶ ${esc(S().read_paper)}${p.title && p.title !== w.title ? `<span class="watch__sub watch__ptitle">${esc(p.title)}</span>` : ""}${p.venue || p.doi ? `<span class="watch__sub">${esc(p.venue || "")}${p.venue && p.doi ? " · " : ""}${p.doi ? "doi:" + esc(p.doi) : ""}${p.arxiv ? " · arXiv:" + esc(p.arxiv) : ""}</span>` : ""}</a>` : ""}
        ${w.demo_url ? `<a class="watch" href="${esc(w.demo_url)}" target="_blank" rel="noopener">${esc(S().demo)}</a>` : ""}
        ${w.video?.url ? `<a class="watch" href="${esc(w.video.url)}" target="_blank" rel="noopener">${esc(S().watch_on(src(w.video.platform)))}</a>` : ""}
        ${w.source_url ? `<a class="watch" href="${esc(w.source_url)}" target="_blank" rel="noopener">${esc(S().project_page)}</a>` : ""}
        ${w.code_url ? `<a class="watch" href="${esc(w.code_url)}" target="_blank" rel="noopener">${esc(S().source_code)}</a>` : ""}
        ${w.data_url ? `<a class="watch" href="${esc(w.data_url)}" target="_blank" rel="noopener">${esc(S().data_link)}</a>` : ""}
      </div>${w.verified ? `<p class="verified mono">${esc(S().verified_on(w.verified))}</p>` : ""}`;
    document.querySelectorAll(".star-inline").forEach((b) => { b.textContent = stars.has(w.id) ? S().starred : S().star; });
  }
  function closeWork() { $("#playerMedia").innerHTML = ""; if ($("#player").open) $("#player").close(); writeHash(); }
  function step(d) {
    const list = currentList.length ? currentList : DATA.works;
    if (openIndex < 0) return;
    openWork(list[(openIndex + d + list.length) % list.length].id);
  }

  /* ---------- stars + export ---------- */
  function toggleStar(id) {
    stars.has(id) ? stars.delete(id) : stars.add(id);
    store.set("fri-stars", [...stars]);
    document.querySelectorAll(`[data-star="${CSS.escape(id)}"]`).forEach((b) => {
      b.setAttribute("aria-pressed", stars.has(id));
      b.textContent = b.classList.contains("star-inline") ? (stars.has(id) ? S().starred : S().star) : (stars.has(id) ? "★" : "☆");
    });
    $("#starCount").textContent = stars.size ? stars.size : "";
    if (state.view === "starred" && !$("#player").open) render();
  }
  function toast(msg) {
    const t = $("#toast");
    t.textContent = msg; t.hidden = false;
    clearTimeout(toast.timer); toast.timer = setTimeout(() => { t.hidden = true; }, 2200);
  }
  function download(name, body) {
    const a = Object.assign(document.createElement("a"), { href: URL.createObjectURL(new Blob([body], { type: "text/markdown;charset=utf-8" })), download: name });
    document.body.append(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 1000);
    toast(S().downloaded(name));
  }
  let clearArmed = false;
  async function doExport(kind) {
    await detailsLoaded;
    const list = DATA.works.filter((w) => stars.has(w.id));
    const X = window.NriExport;
    if (kind === "skill") download("SKILL.md", X.skillMd(list, DATA, lang));
    if (kind === "readme") download("README.md", X.readmeMd(list, DATA, lang));
    if (kind === "list") download("reading-list.md", X.readingList(list, DATA, lang));
    if (kind === "copy") { const md = X.skillMd(list, DATA, lang); navigator.clipboard?.writeText(md).then(() => toast(S().copied), () => download("SKILL.md", md)); }
    if (kind === "clear") {
      if (!clearArmed) { clearArmed = true; toast(S().confirm_clear); setTimeout(() => { clearArmed = false; }, 3000); return; }
      stars = new Set(); store.set("fri-stars", []); clearArmed = false; toast(S().cleared); render();
    }
  }

  /* ---------- events ---------- */
  const toggle = (s, k) => (s.has(k) ? s.delete(k) : s.add(k));
  function go(view, sub = "") { state.view = view; state.sub = sub; closeWork(); render(); window.scrollTo({ top: $("#tabs").offsetTop, behavior: "smooth" }); }
  document.addEventListener("click", (e) => {
    const j = e.target.closest("[data-tl-jump]");
    if (j) { e.preventDefault(); return document.getElementById("tl-" + j.dataset.tlJump)?.scrollIntoView({ behavior: "smooth" }); }
    const t = e.target.closest("button");
    if (!t) return;
    const d = t.dataset;
    if (d.star) return toggleStar(d.star);
    if (d.export) return doExport(d.export);
    if (t.classList.contains("tab")) { state.view = d.view; state.sub = ""; return render(); }
    if (d.oq !== undefined && d.go === "orgs") { Object.assign(state, { oq: d.oq, otype: "", ofield: "" }); return go("orgs"); }
    if (d.go) return go(d.go, d.goSub || "");
    if (d.sub !== undefined) { state.sub = d.sub; return render(); }
    if (d.facet) { toggle(state[d.facet], d.val); return render(); }
    if (d.otype !== undefined) { state.otype = state.otype === d.otype ? "" : d.otype; return render(); }
    if (d.ofield !== undefined) { state.ofield = state.ofield === d.ofield ? "" : d.ofield; return render(); }
    if (d.colGo) { Object.assign(state, blank(), { cols: new Set([d.colGo]) }); return go("works"); }
    if (d.modeGo) { Object.assign(state, blank(), { modes: new Set([d.modeGo]) }); return go("works"); }
    if (d.lensGo) { Object.assign(state, blank(), { lenses: new Set([d.lensGo]) }); return go("works"); }
    if (d.group) { Object.assign(state, blank(), { group: d.group }); return go("works"); }
    if (d.era) { state.era = state.era === d.era ? "" : d.era; return render(); }
    if (d.media !== undefined) { mediaIndex = +d.media; return showMedia(worksById[$("#player").dataset.id]); }
    if (d.open) return openWork(d.open);
    if ("clearGroup" in d) { state.group = ""; return render(); }
    if (t.classList.contains("card")) return openWork(d.id);
  });
  $("#clear").addEventListener("click", () => { Object.assign(state, blank()); render(); });
  $("#hasVideo").addEventListener("click", () => { state.video = !state.video; render(); });
  $("#hasPaper").addEventListener("click", () => { state.paper = !state.paper; render(); });
  let qTimer;
  $("#q").addEventListener("input", (e) => { clearTimeout(qTimer); qTimer = setTimeout(() => { state.q = e.target.value.trim(); render(); }, 160); });
  $("#sort").addEventListener("change", (e) => { state.sort = e.target.value; render(); });
  $("#playerClose").addEventListener("click", closeWork);
  $("#prev").addEventListener("click", () => step(-1));
  $("#next").addEventListener("click", () => step(1));
  $("#player").addEventListener("close", () => { $("#playerMedia").innerHTML = ""; writeHash(); });
  $("#player").addEventListener("click", (e) => { if (e.target.id === "player") closeWork(); });
  document.addEventListener("keydown", (e) => {
    if (!$("#player").open) return;
    if (e.key === "ArrowRight") step(1);
    if (e.key === "ArrowLeft") step(-1);
  });
  $("#langToggle").addEventListener("click", () => {
    lang = zh() ? "en" : "zh";
    store.set("fri-lang", lang);
    applyStatic();
    render();
    if ($("#player").open) { const w = worksById[$("#player").dataset.id]; if (w) fillInfo(w); }
  });
  const savedTheme = ["light", "dark"].includes(qs.get("theme")) ? qs.get("theme") : store.get("fri-theme", null);
  if (savedTheme) document.documentElement.dataset.theme = savedTheme;
  $("#themeToggle").addEventListener("click", () => {
    const cur = document.documentElement.dataset.theme || (matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark");
    const next = cur === "light" ? "dark" : "light";
    document.documentElement.dataset.theme = next;
    store.set("fri-theme", next);
  });

  /* ---------- details load after the first screen ---------- */
  let detailsReady = !DATA.details;
  const detailsLoaded = !DATA.details ? Promise.resolve() : fetch(DATA.details).then((r) => r.json()).then((d) => {
    DATA.works.forEach((w) => { const x = d.works[w.id]; if (x) Object.assign(w, x); w._h = null; });
    ORGS = DATA.orgs = d.orgs || ORGS;
    detailsReady = true;
    if (["orgs", "atlas"].includes(state.view) || state.q || fieldById[state.view]) render();
    if ($("#player").open) { const w = worksById[$("#player").dataset.id]; if (w) { showMedia(w); fillInfo(w); } }
  }).catch((e) => { detailsReady = true; console.error(e); });

  /* ---------- init ---------- */
  applyStatic();
  const start = readHash();
  render();
  if (start.work) detailsLoaded.then(() => openWork(start.work));
})();
