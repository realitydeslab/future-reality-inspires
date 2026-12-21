/* views-highlights.js: Highlights / 精选, the classics, picked by hand and grouped in sections (data/src/highlights.py →
   entries.js highlights). Without that file the page falls back to the works marked classic, by part of the map. */
(() => {
  "use strict";
  const F = window.FRI;
  const { esc } = F;
  const D = window.NRI;

  const sections = () => {
    if ((D.highlights || []).length) return D.highlights.map((s) => ({ ...s, list: s.works.map((id) => F.workById[id]).filter(Boolean) }));
    const TAX = D.taxonomy;
    return TAX.field_groups.map((g) => ({ id: g.id, en: g.en, zh: g.zh, desc_en: g.desc_en, desc_zh: g.desc_zh,
      list: F.sortWorks(D.works.filter((w) => g.fields.includes(w.field) && (w.collections || []).includes("classic")), "old") }));
  };

  F.views.highlights = (r) => {
    const S = F.S();
    const secs = sections().filter((s) => s.list.length);
    const sel = secs.find((s) => s.id === r.q.get("s")) ? r.q.get("s") : "";
    const shown = sel ? secs.filter((s) => s.id === sel) : secs;
    const n = secs.reduce((a, s) => a + s.list.length, 0);
    const chips = `<div class="chips lanechips">${F.chipLink("#/highlights", esc(S.all), !sel, n)}${secs.map((s) => F.chipLink(F.withQ("#/highlights", { s: s.id === sel ? "" : s.id }), esc(F.nm(s)), s.id === sel, s.list.length)).join("")}</div>`;
    return {
      title: S.nav_highlights, nav: "highlights", keepScroll: !!r.q.get("s"),
      html: F.head(esc(S.nav_highlights), esc(S.highlights_lede)) + `<p class="count mono">${esc(S.n_highlights(n, secs.length))}</p>` + chips +
        shown.map((s) => F.section(esc(F.nm(s)), `${F.L(s, "desc") ? `<p class="sec__lede">${esc(F.L(s, "desc"))}</p>` : ""}${F.grid(s.list)}`, { n: s.list.length, id: "h-" + s.id })).join(""),
    };
  };
})();
