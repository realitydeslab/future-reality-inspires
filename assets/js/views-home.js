/* views-home.js: the atlas (home), what's new, starred works and their export. */
(() => {
  "use strict";
  const F = window.FRI;
  const { esc, D, TAX } = F;

  /* ---------- field card thumbnails: up to four pictures that look good, else a shelf of covers, else type ---------- */
  function fieldThumbs(f) {
    const ws = (F.worksOfField[f.id] || []).filter((w) => F.pic(w));
    const land = ws.filter((w) => F.looks(w) >= 2).sort((a, b) => F.looks(b) - F.looks(a) || (b.featured ? 1 : 0) - (a.featured ? 1 : 0) || (b.year || 0) - (a.year || 0));
    const covers = ws.filter((w) => F.looks(w) < 2 && F.pic(w)).sort((a, b) => (b.collections || []).includes("classic") - (a.collections || []).includes("classic"));
    // one picture per sub-field first, so the strip shows the field's range
    const pick = (list, k) => { const seen = new Set(); const out = []; list.forEach((w) => { if (out.length < k && !seen.has(w.sub)) { seen.add(w.sub); out.push(w); } }); list.forEach((w) => { if (out.length < k && !out.includes(w)) out.push(w); }); return out; };
    if (land.length >= 3) return `<div class="fthumbs fthumbs--photo">${pick(land, 3).map((w) => `<span>${F.workMedia(w, { eager: true })}</span>`).join("")}</div>`;
    const mix = [...pick(land, 2), ...pick(covers, 5)].slice(0, 5);
    if (mix.length >= 3) return `<div class="fthumbs fthumbs--shelf">${mix.map((w) => { const p = F.pic(w); return `<span class="shelf__item${p.w / p.h >= 1.25 ? " shelf__item--wide" : ""}"><img src="${esc(p.src)}" alt="" loading="lazy" width="${p.w}" height="${p.h}"></span>`; }).join("")}</div>`;
    return `<div class="fthumbs fthumbs--type"><span class="fthumbs__word" aria-hidden="true">${esc(F.nm(f))}</span></div>`;
  }

  function fieldCard(f) {
    const n = (F.worksOfField[f.id] || []).length;
    return `<a class="fcard" href="${F.href("field", f.id)}" style="--h:${F.hue(f.id)}">
      ${fieldThumbs(f)}
      <span class="fcard__body"><span class="fcard__no mono">${String(F.fieldNo[f.id]).padStart(2, "0")}</span>
        <span class="fcard__name">${esc(F.nm(f))}</span>
        <span class="fcard__desc">${esc(F.L(f, "desc"))}</span>
        <span class="fcard__n mono">${esc(F.S().n_works(n))} · ${esc(F.S().n_subs(f.subs.length))}</span></span></a>`;
  }

  /* ---------- the four doors to the new sections, each with a live preview ---------- */
  function doorHistory() {
    const eras = TAX.eras;
    const cnt = (e) => D.events.filter((x) => x.era === e.id).length + D.works.filter((w) => w.year >= e.from && w.year <= e.to).length;
    const max = Math.max(1, ...eras.map(cnt));
    return `<span class="door__prev door__prev--eras" aria-hidden="true">${eras.map((e) => `<span class="eratick" style="--k:${(0.25 + (0.75 * cnt(e)) / max).toFixed(2)}"><i></i><small class="mono">${esc(e.from <= -1000 ? "…" : e.from)}</small></span>`).join("")}</span>`;
  }
  function doorConcepts() {
    const G = F.G;
    if (!G) return `<span class="door__prev">${F.loading()}</span>`;
    const x = G.dist["x-statements"] || G.dist["x-cone"] || G.distinctions[0];
    if (!x) return `<span class="door__prev door__prev--terms">${G.concepts.slice(0, 8).map((c) => `<span class="mini-term">${esc(F.nm(c))}</span>`).join("") || esc(F.S().soon)}</span>`;
    const terms = x.terms.slice(0, 4).map((t) => G.concept[t]);
    const rows = x.rows.slice(0, 3);
    return `<span class="door__prev door__prev--table" aria-hidden="true"><span class="minitab" style="--cols:${terms.length}">
      <span></span>${terms.map((c) => `<b>${esc(F.nm(c))}</b>`).join("")}
      ${rows.map((r) => `<em>${esc(F.nm(r))}</em>${r.cells.slice(0, 4).map((c) => `<span>${esc(F.trim(F.nm(c), 34))}</span>`).join("")}`).join("")}</span></span>`;
  }
  function doorModels() {
    const G = F.G;
    if (!G) return `<span class="door__prev">${F.loading()}</span>`;
    const m = G.model["futures-cone"] || G.models[0];
    if (!m || !m.svg) return `<span class="door__prev door__prev--cone" aria-hidden="true">${coneSketch()}</span>`;
    return `<span class="door__prev door__prev--svg" aria-hidden="true">${F.svgFix(m.svg, "door")}</span>`;
  }
  /* a plain sketch of the cone shown until the model diagram exists */
  const coneSketch = () => `<svg viewBox="0 0 320 160" class="sketch"><path d="M20 80 L300 12 L300 148 Z" class="sk-a"/><path d="M20 80 L300 36 L300 124 Z" class="sk-b"/><path d="M20 80 L300 60 L300 100 Z" class="sk-c"/><circle cx="20" cy="80" r="4" class="sk-dot"/></svg>`;
  function doorMethods() {
    const G = F.G;
    if (!G) return `<span class="door__prev">${F.loading()}</span>`;
    if (!G.methods.length) return `<span class="door__prev door__prev--tree" aria-hidden="true">${treeSketch()}</span>`;
    return `<span class="door__prev door__prev--tree" aria-hidden="true">${F.treeSlice ? F.treeSlice(["design", "fiction", "scenarios"]) : ""}</span>`;
  }
  const treeSketch = () => `<svg viewBox="0 0 320 160" class="sketch"><path d="M20 120 C80 120 80 60 140 60 S200 30 300 30" class="sk-l"/><path d="M140 60 C190 60 190 100 300 100" class="sk-l"/><path d="M20 120 C120 120 160 140 300 140" class="sk-l sk-dash"/>${[[20, 120], [140, 60], [300, 30], [300, 100], [300, 140], [220, 45]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="5" class="sk-dot"/>`).join("")}</svg>`;

  function doors() {
    const S = F.S(), G = F.G, c = D.counts || {};
    const d = (href, title, lede, n, prev) => `<a class="door" href="${href}"><span class="door__head"><span class="door__title">${esc(title)}</span><span class="door__n mono">${esc(n)}</span></span>${prev}<span class="door__lede">${esc(lede)}</span></a>`;
    return `<section class="doors" aria-label="${esc(S.doors_label)}">
      ${d("#/history", S.nav_history, S.door_history, S.n_eras(TAX.eras.length), doorHistory())}
      ${d("#/concepts", S.nav_concepts, S.door_concepts, G ? S.n_terms(G.concepts.length) : S.n_terms(c.concepts || 0), doorConcepts())}
      ${d("#/models", S.nav_models, S.door_models, G ? S.n_models(G.models.length) : S.n_models(c.models || 0), doorModels())}
      ${d("#/methods", S.nav_methods, S.door_methods, G ? S.n_methods(G.methods.length || 0) : S.n_methods(c.methods || 0), doorMethods())}
    </section>`;
  }

  F.views.atlas = () => {
    const S = F.S();
    const map = TAX.field_groups.map((g) => `<section class="part" style="--h:var(--p-${esc(g.id)})" aria-labelledby="part-${esc(g.id)}">
        <div class="part__label"><span class="part__mark" aria-hidden="true"></span><h2 class="part__name" id="part-${esc(g.id)}">${esc(F.nm(g))}</h2><p class="part__desc">${esc(F.L(g, "desc"))}</p></div>
        <div class="part__fields">${g.fields.map((id) => F.fieldById[id]).filter(Boolean).map(fieldCard).join("")}</div></section>`).join("");
    const start = F.sortWorks(D.works.filter((w) => (w.collections || []).includes("start")), "old")
      .sort((a, b) => F.fieldNo[a.field] - F.fieldNo[b.field]);
    const u = D.updates[0];
    const fresh = u ? D.works.filter((w) => w.added === u.date) : [];
    const freshPick = [...fresh].sort((a, b) => F.looks(b) - F.looks(a)).slice(0, 8);
    return {
      title: "",
      html: `<div class="atlas">
        <div class="atlas__intro"><h2 class="atlas__h">${esc(S.atlas_title)}</h2><p class="atlas__lede">${esc(S.atlas_lede)}</p></div>
        <div class="map">${map}</div>
        ${doors()}
        ${F.section(esc(S.start_title), start.length ? `<p class="sec__lede">${esc(S.start_lede)}</p>${F.strip(start)}` : "", { n: start.length })}
        ${u ? F.section(esc(S.nav_new), `<p class="sec__lede">${esc(S.new_lede(u.date, fresh.length))}</p>${F.strip(freshPick)}`, { more: `<a class="more mono" href="#/new">${esc(S.all_n(fresh.length))}</a>` }) : ""}
      </div>`,
    };
  };

  /* ---------- what's new ---------- */
  F.views.new = (r) => {
    const S = F.S();
    const ups = D.updates;
    if (!ups.length) return { html: F.head(esc(S.nav_new)) + `<p class="empty">${esc(S.empty)}</p>` };
    const date = ups.some((u) => u.date === r.q.get("d")) ? r.q.get("d") : ups[0].date;
    const u = ups.find((x) => x.date === date);
    const all = F.sortWorks(D.works.filter((w) => w.added === date));
    const fsel = r.q.get("f") || "";
    const list = fsel ? all.filter((w) => w.field === fsel) : all;
    const counts = {}; all.forEach((w) => { counts[w.field] = (counts[w.field] || 0) + 1; });
    const note = F.L(u, "note");
    return {
      title: S.nav_new, list,
      html: F.head(esc(S.nav_new), esc(S.new_page_lede)) +
        `<div class="toolbar"><div class="chips">${ups.map((x) => F.chipLink(F.withQ("#/new", { d: x.date }), esc(x.date), x.date === date, "+" + x.n)).join("")}</div>
          ${F.fieldSelect("f", fsel, S.field, counts)}</div>
        ${note ? `<p class="sec__lede">${esc(note)}</p>` : ""}
        <p class="count mono">${esc(S.n_works(list.length))}</p><div class="grid" id="newGrid"></div>`,
      after: () => F.fill(F.$("#newGrid"), list, F.card),
    };
  };

  /* ---------- starred ---------- */
  F.views.starred = () => {
    const S = F.S();
    const list = D.works.filter((w) => F.stars.has(w.id));
    return {
      title: S.nav_starred, list,
      html: F.head(esc(S.starred_title), esc(S.starred_lede),
        list.length ? `<div class="actions-row"><button class="btn btn--accent mono" data-export="skill">${esc(S.export_skill)}</button>
          <button class="btn mono" data-export="readme">${esc(S.export_readme)}</button><button class="btn mono" data-export="list">${esc(S.export_bib)}</button>
          <button class="btn mono" data-export="copy">${esc(S.copy_md)}</button><button class="btn btn--quiet mono" data-export="clear">${esc(S.clear_stars)}</button></div>` : "") +
        (list.length ? `<div class="grid" id="starGrid"></div>` : `<p class="empty">${esc(S.starred_empty)}</p>`),
      after: () => F.fill(F.$("#starGrid"), list, F.card),
    };
  };
  let armed = false;
  F.doExport = async (kind) => {
    await F.detailsLoaded;
    const S = F.S(), X = window.NriExport;
    const list = D.works.filter((w) => F.stars.has(w.id));
    if (kind === "skill") F.download("SKILL.md", X.skillMd(list, D, F.lang));
    if (kind === "readme") F.download("README.md", X.readmeMd(list, D, F.lang));
    if (kind === "list") F.download("reading-list.md", X.readingList(list, D, F.lang));
    if (kind === "copy") { const md = X.skillMd(list, D, F.lang); (navigator.clipboard ? navigator.clipboard.writeText(md) : Promise.reject()).then(() => F.toast(S.copied), () => F.download("SKILL.md", md)); }
    if (kind === "clear") {
      if (!armed) { armed = true; F.toast(S.confirm_clear); setTimeout(() => { armed = false; }, 3000); return; }
      F.stars = new Set(); F.saveStars(); armed = false; F.toast(S.cleared); F.rerender();
    }
  };
})();
