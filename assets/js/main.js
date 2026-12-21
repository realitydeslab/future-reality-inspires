/* main.js: navigation, the router (hash routes, back/forward, v1 links), events, boot. */
(() => {
  "use strict";
  const F = window.FRI;
  const { esc, D, TAX, $, $$ } = F;

  /* ---------- navigation ---------- */
  const NAV = [["atlas", "#/"], ["highlights", "#/highlights"], ["history", "#/history"], ["concepts", "#/concepts"], ["models", "#/models"], ["methods", "#/methods"], ["meta", "#/meta"], ["quality", "#/quality"], ["fields", ""], ["people", "#/people"], ["groups", "#/groups"], ["works", "#/works"], ["papers", "#/papers"], ["starred", "#/starred"]];
  const navOf = { "": "atlas", concept: "concepts", distinction: "concepts", model: "models", method: "methods", qualities: "quality", lineage: "methods", school: "methods", verb: "meta", field: "fields", person: "people", group: "groups", new: "atlas" };
  function renderNav() {
    const S = F.S();
    $("#nav").innerHTML = `<ul class="nav__list" role="list">${NAV.map(([k, href]) => k === "fields"
      ? `<li><button class="nav__a nav__fields" id="fieldsBtn" type="button" aria-expanded="false" aria-controls="fieldsMenu">${esc(S.nav_fields)}<span class="nav__caret" aria-hidden="true">▾</span></button></li>`
      : `<li><a class="nav__a${k === "starred" ? " nav__star" : ""}" href="${href}" data-nav="${k}"${k === "starred" ? ` aria-label="${esc(S.nav_starred)}"` : ""}>${k === "starred" ? `☆<span class="nav__count mono" id="starCount"></span>` : esc(S["nav_" + k])}</a></li>`).join("")}</ul>`;
    $("#fieldsMenu").innerHTML = `<div class="fmenu__inner"><div class="fmenu__head"><span class="mono">${esc(S.fmenu_head)}</span><button class="fmenu__close mono" type="button" data-fmenu-close aria-label="${esc(S.close)}">✕</button></div>
      <div class="fmenu__parts">${TAX.field_groups.map((g) => `<section class="fmenu__part" style="--h:var(--p-${esc(g.id)})"><h2 class="fmenu__pname"><span class="card__dot" aria-hidden="true"></span>${esc(F.nm(g))}</h2>
        <ul role="list">${g.fields.map((id) => F.fieldById[id]).filter(Boolean).map((f) => `<li><a href="${F.href("field", f.id)}" data-fid="${esc(f.id)}"><span class="fmenu__no mono">${String(F.fieldNo[f.id]).padStart(2, "0")}</span>${esc(F.nm(f))}<small class="mono">${(F.worksOfField[f.id] || []).length}</small></a></li>`).join("")}</ul></section>`).join("")}</div>
      <a class="fmenu__all mono" href="#/works">${esc(S.all_works_link(D.works.length))}</a></div>`;
    updateStarCount();
  }
  const updateStarCount = () => { const c = $("#starCount"); if (c) c.textContent = F.stars.size ? F.stars.size : ""; };
  function setNavCurrent(key, fid) {
    $$(".nav__a[data-nav]").forEach((a) => (a.dataset.nav === key ? a.setAttribute("aria-current", "page") : a.removeAttribute("aria-current")));
    const fb = $("#fieldsBtn"); if (fb) fb.classList.toggle("is-current", key === "fields");
    $$("#fieldsMenu a[data-fid]").forEach((a) => (a.dataset.fid === fid ? a.setAttribute("aria-current", "page") : a.removeAttribute("aria-current")));
  }
  function menu(open) {
    const btn = $("#fieldsBtn"), m = $("#fieldsMenu");
    if (!btn) return;
    const on = open === undefined ? m.hidden : open;
    m.hidden = !on; btn.setAttribute("aria-expanded", on);
    document.body.classList.toggle("has-sheet", on);
    if (on) { const r = btn.getBoundingClientRect(); m.style.setProperty("--top", `${Math.round(r.bottom + 6)}px`); (m.querySelector('a[aria-current]') || m.querySelector("a")).focus(); }
  }

  /* ---------- masthead ---------- */
  function applyStatic() {
    const S = F.S();
    document.documentElement.lang = F.zh() ? "zh-CN" : "en";
    $$("[data-i18n]").forEach((el) => { el.textContent = S[el.dataset.i18n]; });
    $$("[data-i18n-html]").forEach((el) => { el.innerHTML = S[el.dataset.i18nHtml]; });
    $$("[data-i18n-aria]").forEach((el) => el.setAttribute("aria-label", S[el.dataset.i18nAria]));
    $("#langToggle").textContent = S.lang_toggle;
    $("#langToggle").setAttribute("lang", F.zh() ? "en" : "zh-CN");
    const G = F.G, c = D.counts || {};
    const nSubs = TAX.fields.reduce((n, f) => n + f.subs.length, 0);
    $("#stats").innerHTML = [[S.stat_works, D.works.length, "#/works"], [S.stat_fields, `${TAX.fields.length} · ${nSubs}`, ""], [S.stat_people, D.people.length, "#/people"], [S.stat_groups, D.orgs.length, "#/groups"],
      [S.stat_concepts, G ? G.concepts.length : c.concepts || 0, "#/concepts"], [S.stat_models, G ? G.models.length : c.models || 0, "#/models"], [S.stat_methods, G ? G.methods.length : c.methods || 0, "#/methods"]]
      .map(([k, v, h]) => `<div>${h ? `<a href="${h}">` : ""}<dt>${esc(k)}</dt><dd>${v === 0 ? "—" : esc(v)}</dd>${h ? "</a>" : ""}</div>`).join("");
    $("#generated").textContent = D.generated ? S.updated(D.generated) : "";
    renderNav();
  }

  /* ---------- router ---------- */
  const HOME_TITLE = document.title; // index.html's own <title>
  let cur = null; // the rendered route (never a work route)
  let curHash = "";
  let workPushed = false;
  F.currentList = [];

  function legacy(h) {
    // v1 links: #view=<view>&sub=…&q=…&f=…&w=<work id>
    const p = new URLSearchParams(h.replace(/^#/, ""));
    if (![...p.keys()].length) return null;
    const v = p.get("view") || "atlas", w = p.get("w");
    let base = "#/";
    if (F.fieldById[v]) base = F.href("field", v, F.subById[v + "/" + p.get("sub")] ? p.get("sub") : "");
    else if (v === "timeline") base = "#/history?list=years";
    else if (v === "orgs") base = p.get("oq") ? F.withQ("#/groups", { q: p.get("oq") }) : "#/groups";
    else if (["works", "papers"].includes(v)) base = F.withQ("#/" + v, { q: p.get("q"), f: (p.get("f") || "").split(",").filter((x) => F.fieldById[x])[0] || "", sort: p.get("sort") && p.get("sort") !== "new" ? p.get("sort") : "", v: p.get("v") === "1", p: p.get("p") === "1" });
    else if (["new", "starred"].includes(v)) base = "#/" + v;
    return { base, work: w && F.workById[w] ? w : "" };
  }

  F.views.notfound = () => ({ title: F.S().not_found, html: F.head(esc(F.S().not_found), esc(F.S().not_found_lede)) + `<p><a class="btn mono" href="#/">${esc(F.S().nav_atlas)} →</a></p>` });

  function render(r, { keep = false, hash = location.hash } = {}) {
    F.resetLazy();
    const same = cur && cur.name === r.name && cur.args.join("/") === r.args.join("/");
    r.same = !!(cur && cur.name === r.name);
    const view = F.views[r.name || "atlas"] || F.views.notfound;
    let out;
    try { out = view(r); } catch (e) { console.error(e); out = { html: `<p class="empty">${esc(F.S().error)}</p>` }; }
    const y = scrollY;
    const ae = document.activeElement;
    const focusId = ae && ae.id && ae.matches("input, select") ? ae.id : "";
    const caret = focusId && ae.selectionStart;
    $("#main").innerHTML = out.html;
    F.currentList = out.list || [];
    document.body.classList.toggle("is-home", !r.name);
    setNavCurrent(out.nav || navOf[r.name] || r.name || "atlas", r.name === "field" ? r.args[0] : "");
    document.title = out.title ? `${out.title} · Future Reality Inspire` : HOME_TITLE;
    if (out.after) { try { out.after(); } catch (e) { console.error(e); } }
    if (keep || (same && out.keepScroll) || (cur && r.name === cur.name && out.keepScroll && r.name !== "method")) window.scrollTo(0, y);
    else if (cur) window.scrollTo(0, 0);
    if (focusId && $("#" + CSS.escape(focusId))) { const el = $("#" + CSS.escape(focusId)); el.focus({ preventScroll: true }); if (el.setSelectionRange && caret != null) try { el.setSelectionRange(caret, caret); } catch { /* not a text field */ } }
    else if (cur && !keep && !same) { const t = (out.focus && $(out.focus)) || $("#main h1"); if (t) t.focus({ preventScroll: true }); }
    cur = r; curHash = hash;
  }
  F.rerender = () => { if (cur) render(cur, { keep: true, hash: curHash }); };

  function route() {
    let h = location.hash;
    if (h && !h.startsWith("#/")) {
      const L = legacy(h);
      if (!L) return; // an in-page anchor
      h = L.work ? "#/work/" + encodeURIComponent(L.work) : L.base;
      history.replaceState(null, "", h);
      if (L.work && !cur) { render(F.parse(L.base), { hash: L.base }); history.replaceState(null, "", h); }
    }
    menu(false);
    const r = F.parse(h);
    if (r.name === "work") {
      const w = F.workById[r.args[0]];
      if (!w) { F.closeWorkUI(); render(r); return; }
      if (!cur) { const bg = F.href("field", w.field, w.sub); render(F.parse(bg), { hash: bg }); workPushed = false; }
      else workPushed = workPushed || $("#player").open || true;
      F.openWork(w.id);
      return;
    }
    if ($("#player").open) { workPushed = false; F.closeWorkUI(); if (h === curHash) { document.title = document.title; return; } }
    if (cur && h === curHash) return;
    render(r, { hash: h });
  }
  F.go = (hash, replace = false) => { if (replace) { history.replaceState(null, "", hash); route(); } else location.hash = hash; };

  /** change one query parameter of the current route (search boxes, selects): replaces the history entry */
  function setParam(k, v) {
    const r = F.parse(curHash || location.hash);
    if (v) r.q.set(k, v); else r.q.delete(k);
    const base = "#/" + [r.name, ...r.args].filter(Boolean).map(encodeURIComponent).join("/");
    const s = r.q.toString();
    const h = base + (s ? "?" + s : "");
    history.replaceState(null, "", h);
    render(F.parse(h), { keep: true, hash: h });
  }

  /* ---------- events ---------- */
  document.addEventListener("click", (e) => {
    const t = e.target.closest("button, a");
    if (!t) { if (!$("#fieldsMenu").hidden && !e.target.closest("#fieldsMenu")) menu(false); return; }
    const d = t.dataset;
    if (t.id === "fieldsBtn") { e.preventDefault(); return menu(); }
    if ("fmenuClose" in d) return menu(false);
    if (!$("#fieldsMenu").hidden && !t.closest("#fieldsMenu")) menu(false);
    if (d.star) { e.preventDefault(); return toggleStar(d.star); }
    if (d.export) return F.doExport(d.export);
    if (d.media !== undefined) return F.setMedia(+d.media);
    if (d.jump) { e.preventDefault(); const el = document.getElementById(d.jump); if (el) { el.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" }); el.setAttribute("tabindex", "-1"); el.focus({ preventScroll: true }); } return; }
    // a link to the route already shown (e.g. a breadcrumb behind the dialog) just closes the dialog
    if (t.tagName === "A" && $("#player").open && t.getAttribute("href") === curHash) { e.preventDefault(); closeDialog(); }
  });
  function toggleStar(id) {
    F.stars.has(id) ? F.stars.delete(id) : F.stars.add(id);
    F.saveStars();
    const S = F.S();
    $$(`[data-star="${CSS.escape(id)}"]`).forEach((b) => { b.setAttribute("aria-pressed", F.stars.has(id)); b.textContent = b.classList.contains("star-inline") ? (F.stars.has(id) ? S.starred : S.star) : F.stars.has(id) ? "★" : "☆"; });
    updateStarCount();
    if (cur && cur.name === "starred" && !$("#player").open) F.rerender();
  }
  let qTimer;
  document.addEventListener("input", (e) => {
    const el = e.target;
    if (!el.matches("input[data-q]")) return;
    clearTimeout(qTimer);
    qTimer = setTimeout(() => setParam(el.dataset.q, el.value.trim()), 220);
  });
  document.addEventListener("change", (e) => { const el = e.target; if (el.matches("select[data-q]")) setParam(el.dataset.q, el.value); });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && !$("#fieldsMenu").hidden) { menu(false); $("#fieldsBtn").focus(); return; }
    if (!$("#player").open) return;
    if (e.target.matches("input, textarea, select")) return;
    if (e.key === "ArrowRight") F.stepWork(1);
    if (e.key === "ArrowLeft") F.stepWork(-1);
  });
  function closeDialog() {
    if (workPushed && history.length > 1) { workPushed = false; history.back(); return; }
    F.closeWorkUI();
    history.replaceState(null, "", curHash || "#/");
    if (cur) render(cur, { keep: true, hash: curHash });
  }
  $("#playerClose").addEventListener("click", closeDialog);
  $("#prev").addEventListener("click", () => F.stepWork(-1));
  $("#next").addEventListener("click", () => F.stepWork(1));
  $("#player").addEventListener("cancel", (e) => { e.preventDefault(); closeDialog(); });
  $("#player").addEventListener("click", (e) => { if (e.target.id === "player") closeDialog(); });
  $("#langToggle").addEventListener("click", () => {
    F.lang = F.zh() ? "en" : "zh";
    F.store.set("fri-lang", F.lang);
    applyStatic();
    F.rerender();
    F.refreshWork();
  });
  $("#themeToggle").addEventListener("click", () => {
    const root = document.documentElement;
    const now = root.dataset.theme || (matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark");
    root.dataset.theme = now === "light" ? "dark" : "light";
    F.store.set("fri-theme", root.dataset.theme);
  });
  addEventListener("hashchange", route);

  /* the lazy files arrive: refresh what depends on them */
  const NEEDS = new Set(["", "concepts", "concept", "distinction", "models", "model", "methods", "method", "qualities", "lineage", "school", "meta", "verb", "quality", "field", "person", "group", "history"]);
  F.onData.push(() => {
    applyStatic();
    if (cur && (NEEDS.has(cur.name) || cur.q.get("q"))) F.rerender();
    F.refreshWork();
  });

  /* ---------- boot ---------- */
  applyStatic();
  route();
  if (!cur) render(F.parse(location.hash), { hash: location.hash });
})();
