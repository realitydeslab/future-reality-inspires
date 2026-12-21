/* core.js: data, language, theme, helpers, lazy lists, lazy data. Everything hangs on window.FRI (F). */
(() => {
  "use strict";
  const F = (window.FRI = window.FRI || {});
  const D = (F.D = window.NRI || { works: [], orgs: [], people: [], events: [], taxonomy: { fields: [], field_groups: [], eras: [], families: [] }, counts: {}, eras: {}, meta: {} });
  const TAX = (F.TAX = D.taxonomy);
  D.works = D.works || []; D.orgs = D.orgs || []; D.people = D.people || []; D.events = D.events || [];
  D.eras = D.eras || {}; D.meta = D.meta || {}; D.counts = D.counts || {}; D.updates = D.updates || [];
  TAX.fields = TAX.fields || []; TAX.field_groups = TAX.field_groups || []; TAX.eras = TAX.eras || []; TAX.families = TAX.families || [];
  ["modes", "lenses", "kinds", "status", "org_types", "roles", "collections"].forEach((k) => { TAX[k] = TAX[k] || []; });

  /* ---------- indexes ---------- */
  const by = (list, k = "id") => Object.fromEntries(list.map((x) => [x[k], x]));
  F.workById = by(D.works);
  Object.entries(D.aliases || {}).forEach(([old, cur]) => { if (!F.workById[old] && F.workById[cur]) F.workById[old] = F.workById[cur]; });  // old ids keep working
  F.fieldById = by(TAX.fields);
  F.partById = by(TAX.field_groups);
  F.eraById = by(TAX.eras);
  F.peopleById = by(D.people);
  F.orgById = by(D.orgs);
  F.partOf = {};
  TAX.field_groups.forEach((g) => g.fields.forEach((f) => { F.partOf[f] = g.id; }));
  F.subById = {};
  TAX.fields.forEach((f) => f.subs.forEach((s) => { F.subById[f.id + "/" + s.id] = s; }));
  F.fieldNo = {};
  let n = 0;
  TAX.field_groups.forEach((g) => g.fields.forEach((f) => { F.fieldNo[f] = ++n; }));
  F.fieldsInOrder = TAX.field_groups.flatMap((g) => g.fields).map((id) => F.fieldById[id]).filter(Boolean);
  TAX.fields.forEach((f) => { if (!F.partOf[f.id]) { F.fieldsInOrder.push(f); F.fieldNo[f.id] = ++n; } });
  F.worksOfField = {};
  D.works.forEach((w) => { (F.worksOfField[w.field] = F.worksOfField[w.field] || []).push(w); });
  F.eraOfYear = (y) => (typeof y === "number" ? (TAX.eras.find((e) => e.from <= y && y <= e.to) || (y > 0 ? TAX.eras[TAX.eras.length - 1] : TAX.eras[0])) : null);

  /* ---------- storage, language, theme ---------- */
  const store = (F.store = {
    get(k, d) { try { const v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch { return d; } },
    set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* storage unavailable */ } },
  });
  const qs = new URLSearchParams(location.search);
  F.lang = ["en", "zh"].includes(qs.get("lang")) ? qs.get("lang") : store.get("fri-lang", (navigator.language || "").startsWith("zh") ? "zh" : "en");
  if (qs.get("lang")) store.set("fri-lang", F.lang);
  const theme = ["light", "dark"].includes(qs.get("theme")) ? qs.get("theme") : store.get("fri-theme", null);
  if (theme) { document.documentElement.dataset.theme = theme; if (qs.get("theme")) store.set("fri-theme", theme); }
  F.S = () => window.NRI_I18N[F.lang];
  F.zh = () => F.lang === "zh";

  /* ---------- text helpers ---------- */
  F.esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  F.$ = (s, el = document) => el.querySelector(s);
  F.$$ = (s, el = document) => [...el.querySelectorAll(s)];
  /** a record's name in the current language (en / zh, or name / zh for people) */
  F.nm = (o) => (!o ? "" : F.zh() ? o.zh || o.en || o.name || "" : o.en || o.name || o.zh || "");
  /** the other language's name, when it differs */
  F.nm2 = (o) => { if (!o) return ""; const a = F.nm(o); const b = F.zh() ? o.en || o.name || "" : o.zh || ""; return b && b !== a ? b : ""; };
  /** record text in the current language: tries base_zh / base_en / base */
  F.L = (o, base) => { if (!o) return ""; if (F.zh()) return o[base + "_zh"] || o[base + "_en"] || o[base] || ""; return o[base + "_en"] || o[base] || ""; };
  F.pair = (list, k) => { const r = (list || []).find((x) => x[0] === k); return r ? (F.zh() ? r[2] : r[1]) : k || ""; };
  F.kindName = (k) => F.pair(TAX.kinds, k);
  F.roleName = (k) => F.pair(TAX.roles, k);
  F.typeName = (k) => F.pair(TAX.org_types, k);
  F.famName = (k) => F.pair(TAX.families, k);
  F.idea = (w) => (F.zh() ? w.idea_zh || w.idea_en : w.idea_en) || "";
  F.sub = (w) => F.subById[w.field + "/" + w.sub];
  F.part = (fieldId) => F.partById[F.partOf[fieldId]];
  F.hue = (fieldId) => `var(--p-${F.partOf[fieldId] || "none"})`;
  F.eraLabel = (e) => (!e ? "" : e.from <= -1000 ? F.S().before(e.to + 1) : e.to >= 2090 ? F.S().since(e.from) : `${e.from}–${e.to}`);
  F.years = (a, b) => (a && b ? `${a}–${b}` : a ? F.S().born(a) : b ? `–${b}` : "");
  F.yr = (y) => (typeof y !== "number" ? "" : y < 0 ? F.S().bce(-y) : String(y));
  F.trim = (s, n) => (s && s.length > n ? s.slice(0, n - 1).replace(/\s+\S*$/, "") + "…" : s || "");
  F.firstSentences = (s, k = 2) => { const m = (s || "").match(F.zh() ? /[^。！？]+[。！？]/g : /[^.!?]+[.!?]+(\s|$)/g); return m ? m.slice(0, k).join("").trim() : s || ""; };

  /* ---------- hash routes ---------- */
  /** "#/field/futures/schools?q=x" -> { name: "field", args: ["futures","schools"], q: URLSearchParams } */
  F.parse = (hash) => {
    const h = (hash || "").replace(/^#/, "");
    const [path, query] = h.split("?");
    const parts = path.replace(/^\/+/, "").split("/").filter(Boolean).map(decodeURIComponent);
    return { name: parts[0] || "", args: parts.slice(1), q: new URLSearchParams(query || "") };
  };
  F.href = (...parts) => "#/" + parts.filter((x) => x !== undefined && x !== null && x !== "").map(encodeURIComponent).join("/");
  F.withQ = (base, params) => { const p = new URLSearchParams(); Object.entries(params).forEach(([k, v]) => { if (v !== undefined && v !== null && v !== "" && v !== false && !(Array.isArray(v) && !v.length)) p.set(k, Array.isArray(v) ? v.join(",") : v === true ? "1" : v); }); const s = p.toString(); return base + (s ? "?" + s : ""); };

  /* ---------- lazy lists: render the first items, the rest as the reader scrolls ---------- */
  const jobs = new Map();
  let seq = 0;
  const near = (el) => el.getBoundingClientRect().top < innerHeight + 1400;
  const io = "IntersectionObserver" in window ? new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) more(e.target); }), { rootMargin: "1400px 0px" }) : null;
  F.fill = (el, list, fn, first = 24, step = 36) => {
    if (!el) return;
    if (!io || list.length <= first) { el.innerHTML = list.map(fn).join(""); return; }
    const id = String(++seq);
    el.innerHTML = list.slice(0, first).map(fn).join("");
    jobs.set(id, { list, fn, i: first, step });
    const s = document.createElement(el.tagName === "TBODY" ? "tr" : el.tagName === "OL" || el.tagName === "UL" ? "li" : "div");
    s.className = "lazy-sentinel"; s.dataset.lazy = id; s.setAttribute("aria-hidden", "true");
    if (el.tagName === "TBODY") s.innerHTML = "<td colspan='9'></td>";
    el.append(s);
    io.observe(s);
  };
  function more(s) {
    const job = jobs.get(s.dataset.lazy);
    if (!job) { io.unobserve(s); s.remove(); return; }
    const next = job.list.slice(job.i, job.i + job.step);
    job.i += next.length;
    s.insertAdjacentHTML("beforebegin", next.map(job.fn).join(""));
    if (job.i >= job.list.length) { io.unobserve(s); s.remove(); jobs.delete(s.dataset.lazy); return; }
    requestAnimationFrame(() => { if (s.isConnected && near(s)) more(s); });
  }
  F.resetLazy = () => { if (io) io.disconnect(); jobs.clear(); };
  let tick = false;
  addEventListener("scroll", () => {
    if (tick) return; tick = true;
    requestAnimationFrame(() => { tick = false; F.$$(".lazy-sentinel").forEach((el) => { if (near(el)) more(el); }); });
  }, { passive: true });

  /* ---------- the two lazy files: details (descriptions, images, people and group texts, milestone texts) and the glossary ---------- */
  F.details = null; // set when loaded
  F.G = null; // glossary when loaded
  F.onData = []; // callbacks run when either file arrives
  const loaded = () => F.onData.forEach((fn) => fn());
  F.detailsLoaded = (D.details ? fetch(D.details).then((r) => r.json()) : Promise.resolve({ works: {}, orgs: [], people: [], events: [] })).then((d) => {
    D.works.forEach((w) => { const x = d.works && d.works[w.id]; if (x) { Object.assign(w, x, { images: x.images && x.images.length ? x.images.map((im, i) => ({ ...(i === 0 && w.images ? w.images[0] : {}), ...im })) : w.images }); } w._h = null; });
    (d.people || []).forEach((p) => { const c = F.peopleById[p.id]; if (c) Object.assign(c, p, { image: c.image ? { ...p.image, ...c.image } : p.image }); });
    (d.orgs || []).forEach((o) => { const c = F.orgById[o.id]; if (c) Object.assign(c, o, { image: c.image ? { ...o.image, ...c.image } : o.image }); });
    const ev = by(d.events || []);
    D.events.forEach((e) => { if (ev[e.id]) Object.assign(e, ev[e.id], { era: e.era }); });
    F.details = d;
    loaded();
  }).catch((e) => { console.error(e); F.details = { works: {} }; loaded(); });
  F.glossaryLoaded = (D.glossary ? fetch(D.glossary).then((r) => r.json()) : Promise.resolve({})).then((g) => {
    F.G = indexGlossary(g || {});
    loaded();
  }).catch((e) => { console.error(e); F.G = indexGlossary({}); loaded(); });

  function indexGlossary(g) {
    const G = { concepts: g.concepts || [], distinctions: g.distinctions || [], models: g.models || [], lanes: g.lanes || [], methods: g.methods || [],
      all_methods: g.all_methods || 0, qualities: g.qualities || [], matrix: g.matrix || [], lineage: g.lineage || null, metafuture: g.metafuture || null, qdata: g.quality || null };
    // the futures cone goes first
    G.models.sort((a, b) => (b.id === "futures-cone") - (a.id === "futures-cone"));
    G.concept = by(G.concepts); G.dist = by(G.distinctions); G.model = by(G.models); G.method = by(G.methods); G.quality = by(G.qualities); G.lane = by(G.lanes);
    G.famOfDist = (x) => x.family || (G.concept[x.terms[0]] || {}).family;
    G.distOf = {}; G.distinctions.forEach((x) => x.terms.forEach((t) => (G.distOf[t] = G.distOf[t] || []).push(x)));
    G.worksOfConcept = {};
    D.works.forEach((w) => { if (w.cid) (G.worksOfConcept[w.cid] = G.worksOfConcept[w.cid] || []).push(w); });
    G.children = {}; G.weakChildren = {};
    G.methods.forEach((m) => { m.parents.forEach((p) => (G.children[p] = G.children[p] || []).push(m.id)); (m.weak || []).forEach((p) => (G.weakChildren[p] = G.weakChildren[p] || []).push(m.id)); });
    return G;
  }

  /* ---------- search helpers ---------- */
  F.norm = (s) => String(s || "").toLowerCase().normalize("NFKD").replace(/[̀-ͯ]/g, "");
  F.hay = (w) => w._h || (w._h = F.norm([w.title, w.authors, w.venue, w.concept, w.concept_zh, w.idea_en, w.idea_zh, w.description, w.description_zh, w.note, (w.paper || {}).venue, ...(w.keywords || []), w.year].join(" ")));

  /* ---------- sorting ---------- */
  F.sortWorks = (list, how = "new") => {
    const a = [...list];
    if (how === "old") a.sort((x, y) => (x.year ?? 9999) - (y.year ?? 9999) || x.title.localeCompare(y.title));
    else if (how === "title") a.sort((x, y) => x.title.localeCompare(y.title));
    else a.sort((x, y) => (y.featured ? 1 : 0) - (x.featured ? 1 : 0) || (y.year ?? -9999) - (x.year ?? -9999) || x.title.localeCompare(y.title));
    return a;
  };
  /** a visual rank: works that look good as a picture first (used for field thumbnails and strips) */
  F.looks = (w) => {
    const im = (w.images || [])[0]; const v = w.video;
    if (v && v.poster && v.pw / v.ph > 1.5) return 3;
    if (im && im.w / im.h >= 1.25 && im.w >= 500 && im.kind !== "og") return 3;
    if (im && im.w / im.h >= 1.25 && im.w >= 500) return 2;
    if (v && v.poster) return 2;
    if (im && im.kind === "cover" && im.h >= 300) return 1.5;
    return im ? 1 : 0;
  };

  /* ---------- stars ---------- */
  F.stars = new Set(store.get("fri-stars", []).filter((id) => F.workById[id]));
  F.saveStars = () => store.set("fri-stars", [...F.stars]);

  /* ---------- toast + download ---------- */
  F.toast = (msg) => {
    const t = F.$("#toast"); if (!t) return;
    t.textContent = msg; t.hidden = false;
    clearTimeout(F.toast.t); F.toast.t = setTimeout(() => { t.hidden = true; }, 2400);
  };
  F.download = (name, body) => {
    const a = Object.assign(document.createElement("a"), { href: URL.createObjectURL(new Blob([body], { type: "text/markdown;charset=utf-8" })), download: name });
    document.body.append(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 1000);
    F.toast(F.S().downloaded(name));
  };

  F.views = {}; // name -> render(route) => { html, after?, title?, nav? }
})();
