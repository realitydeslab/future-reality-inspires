/* dialog.js: the work dialog. Media (video in place; images with credit, licence and source), title, authors linked to their
   person pages, year, venue, part › field › sub-field, idea, description, note, the glossary term, links, verification, star,
   previous / next within the current list. Its route is #/work/<id>; the view behind it stays as it was. */
(() => {
  "use strict";
  const F = window.FRI;
  const { esc } = F;
  let mediaIndex = 0;

  const srcName = (p) => (F.S().sources_names || {})[p] || p;
  function embed(v) {
    const S = F.S();
    if (v.embeddable === false) {
      return `<a class="offsite" href="${esc(v.url)}" target="_blank" rel="noopener">${v.poster ? `<img src="${esc(v.poster)}" alt="">` : ""}
        <span class="offsite__btn mono">${esc(S.play_on(srcName(v.platform)))}</span><span class="offsite__note mono">${esc(S.only_on(srcName(v.platform)))}</span></a>`;
    }
    switch (v.platform) {
      case "youtube": return `<iframe class="frame" src="https://www.youtube-nocookie.com/embed/${esc(v.id)}?autoplay=1&rel=0&playsinline=1" allow="autoplay; fullscreen; picture-in-picture; encrypted-media" allowfullscreen title="${esc(S.video)}"></iframe>`;
      case "vimeo": return `<iframe class="frame" src="https://player.vimeo.com/video/${esc(v.id)}?autoplay=1&dnt=1" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen title="${esc(S.video)}"></iframe>`;
      case "mp4": return `<video src="${esc(v.url)}" controls autoplay playsinline muted></video>`;
      default: return `<a class="watch" href="${esc(v.url)}" target="_blank" rel="noopener">${esc(S.watch_on(srcName(v.platform)))}</a>`;
    }
  }
  const items = (w) => [...(w.video && w.video.url ? [{ type: "video" }] : []), ...(w.images || []).filter((i) => i.src).map((im) => ({ type: "image", im }))];

  function showMedia(w) {
    const S = F.S();
    const its = items(w);
    const m = its[mediaIndex];
    let main, credit = "", tintC = "";
    if (!m) main = `<div class="paperview" style="--h:${F.hue(w.field)}"><span class="mono paperview__kind">${esc((w.paper && w.paper.venue) || F.kindName(w.kind))}</span><h3>${esc(w.title)}</h3>
      <p class="mono">${esc(w.authors || "")}${w.year ? ` · ${esc(F.yr(w.year))}` : ""}</p></div>`;
    else if (m.type === "video") {
      main = embed(w.video);
      if (w.video.credit) credit = `${esc(S.video_by)} ${esc(w.video.credit)} · ${esc(srcName(w.video.platform))}`;
    } else {
      const im = m.im;
      tintC = im.c || "";
      main = `<img class="player__img${im.w / im.h < 1.25 ? " player__img--whole" : ""}" src="${esc(im.src)}" alt="${esc(w.title)}" width="${im.w || ""}" height="${im.h || ""}">`;
      credit = [im.credit, im.licence].filter(Boolean).map(esc).join(" · ") + (im.source ? ` · <a href="${esc(im.source)}" target="_blank" rel="noopener">${esc(S.image_source)}</a>` : "");
    }
    const strip = its.length > 1 ? `<div class="mstrip" role="group" aria-label="${esc(S.media)}">${its.map((it, i) => `<button class="mstrip__item" type="button" data-media="${i}" aria-pressed="${i === mediaIndex}" aria-label="${esc(it.type === "video" ? S.video : S.image_n(i + 1))}">
        ${it.type === "video" ? (w.video.poster ? `<img src="${esc(w.video.poster)}" alt="">` : "") + '<span class="mstrip__play">▶</span>' : `<img src="${esc(it.im.src)}" alt="">`}</button>`).join("")}</div>` : "";
    F.$("#playerMedia").innerHTML = `<div class="player__main${m && m.type === "image" ? " player__main--img" : ""}" style="${tintC ? `--c:${esc(tintC)}` : ""}">${main}</div>${credit ? `<p class="credit mono">${credit}</p>` : ""}${strip}`;
  }

  /** authors with the names of people on this site linked to their pages */
  function authorsHtml(w) {
    let html = esc(w.authors || "");
    const extra = [];
    (w.people || []).map((id) => F.peopleById[id]).filter(Boolean).forEach((p) => {
      const names = [p.name, p.zh].filter(Boolean).map(esc);
      const hit = names.find((n) => html.toLowerCase().includes(n.toLowerCase()) && !html.includes(`>${n}</a>`));
      if (hit) { const i = html.toLowerCase().indexOf(hit.toLowerCase()); html = `${html.slice(0, i)}<a href="#/person/${esc(p.id)}">${html.slice(i, i + hit.length)}</a>${html.slice(i + hit.length)}`; }
      else extra.push(p);
    });
    return { html, extra };
  }

  function fillInfo(w) {
    const S = F.S(), G = F.G;
    const f = F.fieldById[w.field], part = F.part(w.field), sub = F.sub(w);
    const { html: auth, extra } = authorsHtml(w);
    const groups = (w.groups || []).map((g) => F.orgById[g]).filter(Boolean);
    const c = G && w.cid ? G.concept[w.cid] : null;
    const note = (label, body, cls = "") => (body ? `<div class="note ${cls}"><b class="mono">${esc(label)}</b><p>${esc(body)}</p></div>` : "");
    const p = w.paper || {};
    const ver = w.verified || "";
    const cols = (w.collections || []).map((id) => F.TAX.collections.find((x) => x.id === id)).filter(Boolean);
    F.$("#playerInfo").innerHTML = `
      <nav class="crumbs mono" aria-label="${esc(S.breadcrumb)}" style="--h:${F.hue(w.field)}"><span class="card__dot" aria-hidden="true"></span>${part ? `<a href="${F.withQ("#/works", { part: part.id })}">${esc(F.nm(part))}</a><span class="crumbs__sep">›</span>` : ""}<a href="${F.href("field", w.field)}">${esc(F.nm(f))}</a>${sub ? `<span class="crumbs__sep">›</span><a href="${F.href("field", w.field, w.sub)}">${esc(F.nm(sub))}</a>` : ""}</nav>
      <p class="meta mono">${esc([F.yr(w.year) + (w.date && String(w.date).length > 4 ? ` (${w.date})` : ""), F.kindName(w.kind), w.status && w.status !== "other" ? F.pair(F.TAX.status, w.status) : ""].filter(Boolean).join(" · "))}</p>
      <h2 id="playerTitle" tabindex="-1">${esc(w.title)}</h2>
      ${w.authors ? `<p class="authors">${auth}</p>` : ""}
      ${w.venue && w.venue !== w.authors ? `<p class="venue mono">${esc(w.venue)}</p>` : ""}
      ${extra.length || groups.length ? `<div class="chips">${extra.map(F.personChip).join("")}${groups.map(F.groupChip).join("")}</div>` : ""}
      ${F.starBtn(w.id, "star-inline mono")}
      ${note(S.idea, F.idea(w), "note--idea")}
      ${F.L(w, "description") ? `<p class="player__desc">${esc(F.L(w, "description"))}</p>` : F.details ? "" : F.loading()}
      ${F.L(w, "method") ? note(S.method, F.L(w, "method")) : ""}
      ${c ? `<div class="note note--concept"><b class="mono">${esc(S.introduced_term)}</b><p><a href="#/concept/${esc(c.id)}">${esc(F.nm(c))}</a>${F.nm2(c) ? ` <small>${esc(F.nm2(c))}</small>` : ""} — ${esc(F.trim(F.L(c, "def"), 160))}</p></div>`
        : w.concept ? note(S.concept, F.zh() ? w.concept_zh || w.concept : w.concept, "note--concept") : ""}
      ${note(S.caveat, F.L(w, "note"), "note--caveat")}
      ${(w.also || []).length ? `<div class="term__rel"><span class="term__lab mono">${esc(S.also_in)}</span><span class="chips">${w.also.map((a) => F.fieldChip(a)).join("")}</span></div>` : ""}
      ${cols.length ? `<div class="chips">${cols.map((x) => `<a class="chip" href="${F.withQ("#/works", { col: x.id })}">◎ ${esc(F.nm(x))}</a>`).join("")}</div>` : ""}
      <div class="actions">
        ${p.url ? `<a class="watch watch--paper" href="${esc(p.url)}" target="_blank" rel="noopener">¶ ${esc(S.read_paper)}${p.venue || p.doi ? `<span class="watch__sub">${esc(p.venue || "")}${p.venue && p.doi ? " · " : ""}${p.doi ? "doi:" + esc(p.doi) : ""}${p.arxiv ? " · arXiv:" + esc(p.arxiv) : ""}</span>` : ""}</a>` : ""}
        ${w.video && w.video.url ? `<a class="watch" href="${esc(w.video.url)}" target="_blank" rel="noopener">${esc(S.watch_on(srcName(w.video.platform)))}</a>` : ""}
        ${w.source_url ? `<a class="watch" href="${esc(w.source_url)}" target="_blank" rel="noopener">${esc(S.project_page)}</a>` : ""}
        ${w.demo_url ? `<a class="watch" href="${esc(w.demo_url)}" target="_blank" rel="noopener">${esc(S.demo)}</a>` : ""}
        ${w.code_url ? `<a class="watch" href="${esc(w.code_url)}" target="_blank" rel="noopener">${esc(S.source_code)}</a>` : ""}
        ${w.data_url ? `<a class="watch" href="${esc(w.data_url)}" target="_blank" rel="noopener">${esc(S.data_link)}</a>` : ""}
      </div>
      ${ver ? `<p class="verified mono${ver.startsWith("curator") ? " verified--no" : ""}">${esc(S.verified_on(ver))}</p>` : ""}`;
  }

  F.openWork = (id) => {
    const w = F.workById[id];
    if (!w) return false;
    const dlg = F.$("#player");
    const list = F.currentList && F.currentList.length ? F.currentList : F.D.works;
    F.openIndex = list.findIndex((x) => x.id === id);
    F.openList = F.openIndex >= 0 ? list : [w];
    if (F.openIndex < 0) F.openIndex = 0;
    if (dlg.dataset.id !== id || !dlg.open) mediaIndex = 0;
    dlg.dataset.id = id;
    showMedia(w); fillInfo(w);
    F.$("#prev").hidden = F.$("#next").hidden = F.openList.length < 2;
    if (!dlg.open) { F.lastFocus = document.activeElement; dlg.showModal(); }
    F.$("#playerInfo").scrollTop = 0;
    F.$("#playerTitle").focus({ preventScroll: true });
    document.title = `${w.title} · Future Reality Inspire`;
    return true;
  };
  F.refreshWork = () => { const dlg = F.$("#player"); const w = F.workById[dlg.dataset.id]; if (dlg.open && w) { showMedia(w); fillInfo(w); } };
  F.closeWorkUI = () => {
    const dlg = F.$("#player");
    F.$("#playerMedia").innerHTML = "";
    if (dlg.open) dlg.close();
    if (F.lastFocus && F.lastFocus.isConnected) F.lastFocus.focus({ preventScroll: true });
  };
  F.stepWork = (d) => {
    const L = F.openList || [];
    if (L.length < 2) return;
    const nx = L[(F.openIndex + d + L.length) % L.length];
    history.replaceState(null, "", "#/work/" + encodeURIComponent(nx.id));
    F.openWork(nx.id);
  };
  F.setMedia = (i) => { mediaIndex = i; const w = F.workById[F.$("#player").dataset.id]; if (w) showMedia(w); };
})();
