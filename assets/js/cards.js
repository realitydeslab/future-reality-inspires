/* cards.js: the thumbnail rules and the cards built on them.
   Media box: one fixed ratio per grid (CSS). Landscape (w/h >= 1.25) fills the box (cover). Portrait or square (covers, posters,
   album art) is shown whole at no more than its natural size, centred on a backdrop tinted with its dominant colour, with a
   slight shadow. Video: poster frame and a play mark. No picture: a typographic card in the part's hue. */
(() => {
  "use strict";
  const F = window.FRI;
  const { esc } = F;

  const tint = (c) => (c ? `--c:${esc(c)};` : "");
  /** YouTube "hqdefault" posters are 4:3 frames with black bands above and below a 16:9 picture: crop the bands */
  const isBanded = (v) => v && v.platform === "youtube" && v.pw && Math.abs(v.pw / v.ph - 4 / 3) < 0.02;

  /** the best picture for a work: { src, w, h, c, kind, banded } or null */
  F.pic = (w) => {
    const v = w.video && w.video.poster ? { src: w.video.poster, w: w.video.pw, h: w.video.ph, banded: isBanded(w.video), kind: "poster" } : null;
    const im = (w.images || []).find((i) => i.src);
    const imp = im ? { src: im.src, w: im.w, h: im.h, c: im.c, kind: im.kind } : null;
    if (v && !v.banded) return v;
    if (imp && imp.w / imp.h >= 1.25) return imp;
    return v || imp;
  };

  /** typographic card: intended, not a placeholder */
  F.typo = (w, small = false) => {
    const t = w.title || "";
    const size = t.length > 70 ? "xs" : t.length > 42 ? "s" : t.length > 22 ? "m" : "l";
    const who = [(w.authors || "").split(/[;,]| and | & /)[0].trim(), w.year ? F.yr(w.year) : ""].filter(Boolean).join(" · ");
    return `<div class="m m--typo${small ? " m--small" : ""}" style="--h:${F.hue(w.field)}">
      <span class="m__kind mono">${esc(F.kindName(w.kind))}</span>
      <span class="m__title m__title--${size}">${esc(t)}</span>
      ${who ? `<span class="m__by">${esc(who)}</span>` : ""}</div>`;
  };

  /** an image in a media box following the rules above */
  F.imgBox = (p, { alt = "", eager = false, play = false, id = "", face = false } = {}) => {
    const land = p.w / p.h >= 1.25;
    const mode = face ? "face" : land || p.banded ? "cover" : "whole";
    const sizes = mode === "whole" ? ` style="max-width:min(100% - 24px, ${p.w}px);max-height:min(100% - 24px, ${p.h}px)"` : "";
    return `<div class="m m--${mode}${p.banded ? " m--banded" : ""}" style="${tint(p.c)}"${id ? ` data-w="${esc(id)}"` : ""}>
      <img class="m__img" src="${esc(p.src)}" width="${p.w || ""}" height="${p.h || ""}" alt="${esc(alt)}" loading="${eager ? "eager" : "lazy"}" decoding="async"${sizes}${p.c ? "" : ' data-tint="1"'}>
      ${play ? `<span class="m__play" aria-hidden="true"></span>` : ""}</div>`;
  };

  F.workMedia = (w, opts = {}) => {
    const p = F.pic(w);
    if (!p) return F.typo(w, opts.small);
    return F.imgBox(p, { ...opts, id: w.id, alt: "", play: !!(w.video && w.video.url) });
  };

  /* a broken image becomes the typographic card; an image without a stored colour gets its dominant colour measured */
  document.addEventListener("error", (e) => {
    const im = e.target;
    if (!(im instanceof HTMLImageElement) || !im.classList.contains("m__img")) return;
    const box = im.closest(".m");
    const w = box && F.workById[box.dataset.w];
    if (w) box.outerHTML = F.typo(w);
    else if (box) { box.classList.add("m--broken"); im.remove(); }
  }, true);
  const cv = document.createElement("canvas");
  cv.width = cv.height = 1;
  const ctx = cv.getContext("2d", { willReadFrequently: true });
  document.addEventListener("load", (e) => {
    const im = e.target;
    if (!(im instanceof HTMLImageElement) || !im.dataset.tint) return;
    delete im.dataset.tint;
    try {
      ctx.drawImage(im, 0, 0, 1, 1);
      const [r, g, b] = ctx.getImageData(0, 0, 1, 1).data;
      im.closest(".m").style.setProperty("--c", `rgb(${r},${g},${b})`);
    } catch { /* cross-origin or not decoded: keep the neutral backdrop */ }
  }, true);

  /* ---------- star button ---------- */
  F.starBtn = (id, cls = "star") => `<button class="${cls}" type="button" data-star="${esc(id)}" aria-pressed="${F.stars.has(id)}" aria-label="${esc(F.S().star_aria)}">${cls === "star" ? (F.stars.has(id) ? "★" : "☆") : F.stars.has(id) ? esc(F.S().starred) : esc(F.S().star)}</button>`;

  /* ---------- work card ---------- */
  F.pathOf = (w) => [F.nm(F.fieldById[w.field]), F.nm(F.sub(w))].filter(Boolean).join(" › ");
  F.card = (w) => {
    const who = [w.authors, w.year ? F.yr(w.year) : ""].filter(Boolean).join(" · ");
    const marks = [w.video && w.video.url ? "▶" : "", w.paper && w.paper.url ? "¶" : ""].filter(Boolean).join(" ");
    return `<article class="card" style="--h:${F.hue(w.field)}">
      <a class="card__link" href="#/work/${esc(w.id)}" data-open="${esc(w.id)}">
        <div class="card__media">${F.workMedia(w)}</div>
        <div class="card__path mono"><span class="card__dot" aria-hidden="true"></span>${esc(F.kindName(w.kind))} · ${esc(F.pathOf(w))}${marks ? ` <span class="card__marks">${marks}</span>` : ""}</div>
        <h3 class="card__title">${esc(w.title)}</h3>
        ${who ? `<p class="card__by">${esc(who)}</p>` : ""}
        <p class="card__idea">${esc(F.idea(w))}</p>
      </a>${F.starBtn(w.id)}
    </article>`;
  };
  /** a compact line for lists (year, title, who) */
  F.workLine = (w) => `<a class="wline" href="#/work/${esc(w.id)}" data-open="${esc(w.id)}" style="--h:${F.hue(w.field)}">
      <span class="wline__year mono">${esc(F.yr(w.year))}</span>
      <span class="wline__thumb">${F.pic(w) ? `<img src="${esc(F.pic(w).src)}" alt="" loading="lazy" decoding="async" width="56" height="42">` : `<span class="wline__dot"></span>`}</span>
      <span class="wline__body"><span class="wline__title">${esc(w.title)}</span><span class="wline__who">${esc(w.authors || "")}</span>
      <span class="wline__path mono">${esc(F.kindName(w.kind))} · ${esc(F.pathOf(w))}</span></span></a>`;
  F.grid = (list, cls = "") => `<div class="grid ${cls}">${list.map(F.card).join("")}</div>`;
  F.strip = (list) => `<div class="strip">${list.map(F.card).join("")}</div>`;

  /* ---------- people ---------- */
  F.initials = (name) => {
    const s = String(name || "?").replace(/\(.*?\)/g, "").trim();
    if (/[぀-鿿]/.test(s)) return s.replace(/\s/g, "").slice(0, 2);
    const w = s.split(/\s+/).filter((x) => /^[A-Za-zÀ-ÿ]/.test(x));
    return ((w[0] || "?")[0] + (w.length > 1 ? w[w.length - 1][0] : "")).toUpperCase();
  };
  F.personName = (p) => (F.zh() && p.zh ? p.zh : p.name);
  F.avatar = (p, size = "m") => {
    const hue = F.hue((p.fields || [])[0]);
    if (p.image && p.image.src) return `<span class="ava ava--${size}" style="--h:${hue}"><img src="${esc(p.image.src)}" alt="" loading="lazy" decoding="async" width="${p.image.w || ""}" height="${p.image.h || ""}"></span>`;
    return `<span class="ava ava--${size} ava--ini" style="--h:${hue}" aria-hidden="true">${esc(F.initials(p.name))}</span>`;
  };
  F.personCard = (p) => {
    const meta = [F.years(p.born, p.died), p.country].filter(Boolean).join(" · ");
    return `<a class="pcard" href="#/person/${esc(p.id)}" style="--h:${F.hue((p.fields || [])[0])}">
      ${F.avatar(p)}
      <span class="pcard__body"><span class="pcard__name">${esc(F.personName(p))}</span>${F.zh() && p.zh && p.zh !== p.name ? `<span class="pcard__alt">${esc(p.name)}</span>` : ""}
      <span class="pcard__meta mono">${esc(meta)}</span>
      <span class="pcard__roles">${esc((p.roles || []).map((r) => F.roleSingular(r)).join(" · "))}</span>
      ${p.n_works ? `<span class="pcard__n mono">${esc(F.S().n_works(p.n_works))}</span>` : ""}</span></a>`;
  };
  F.roleSingular = (r) => (F.S().role1 || {})[r] || F.roleName(r);
  F.personChip = (p) => `<a class="chip chip--person" href="#/person/${esc(p.id)}">${F.avatar(p, "xs")}${esc(F.personName(p))}</a>`;

  /* ---------- groups: a typographic tile (a group's image only if it is a photograph) ---------- */
  F.groupTile = (o) => {
    const photo = o.image && o.image.src && o.image.kind === "photo";
    const meta = [F.zh() ? o.based_zh || o.based : o.based, o.founded ? (o.closed ? `${o.founded}–${o.closed}` : F.S().founded(o.founded)) : ""].filter(Boolean);
    const uniq = meta.filter((x, i) => !(i && String(meta[0]).includes(String(o.founded))));
    return `<a class="gtile${photo ? " gtile--photo" : ""}" href="#/group/${esc(o.id)}" style="--h:${F.hue((o.fields || [])[0])}">
      ${photo ? `<span class="gtile__img"><img src="${esc(o.image.src)}" alt="" loading="lazy" width="${o.image.w}" height="${o.image.h}"></span>` : ""}
      <span class="gtile__type mono">${esc(F.typeName(o.type))}</span>
      <span class="gtile__name">${esc(o.name)}</span>
      <span class="gtile__meta">${esc(uniq.join(" · "))}</span>
      ${o.n_works ? `<span class="gtile__n mono">${esc(F.S().n_works(o.n_works))}</span>` : ""}</a>`;
  };
  F.groupChip = (o) => `<a class="chip" href="#/group/${esc(o.id)}">${esc(o.name)}</a>`;

  /* ---------- glossary chips ---------- */
  F.conceptChip = (c, cls = "") => (c ? `<a class="chip chip--term ${cls}" href="#/concept/${esc(c.id)}" title="${esc(F.nm2(c))}">${esc(F.nm(c))}</a>` : "");
  F.methodChip = (m) => (m ? `<a class="chip chip--method" href="#/method/${esc(m.id)}" style="--lh:${F.laneHue(m.lane)}">${esc(F.nm(m))}<small class="mono">${esc(F.yr(m.year))}</small></a>` : "");
  F.modelChip = (m) => (m ? `<a class="chip chip--model" href="#/model/${esc(m.id)}">◭ ${esc(F.nm(m))}</a>` : "");
  F.fieldChip = (fid, sub) => { const f = F.fieldById[fid]; if (!f) return ""; const s = sub && F.subById[fid + "/" + sub];
    return `<a class="chip chip--field" href="${F.href("field", fid, s ? sub : "")}" style="--h:${F.hue(fid)}"><span class="card__dot" aria-hidden="true"></span>${esc(F.nm(f))}${s ? ` › ${esc(F.nm(s))}` : ""}</a>`; };

  /* lane hues for the method tree: 11 tints spread round the colour wheel (oklch hue angles) */
  const LANE_HUES = [255, 220, 185, 150, 115, 80, 45, 15, 345, 315, 285, 30, 200, 100, 330, 165, 60, 240, 0, 130];
  F.laneHue = (lane) => { const i = F.G ? F.G.lanes.findIndex((l) => l.id === lane) : -1; return LANE_HUES[(i < 0 ? 0 : i) % LANE_HUES.length]; };

  /* ---------- page furniture ---------- */
  F.crumbs = (items) => `<nav class="crumbs mono" aria-label="${esc(F.S().breadcrumb)}">${items.map(([label, href]) => (href ? `<a href="${href}">${esc(label)}</a>` : `<span aria-current="page">${esc(label)}</span>`)).join('<span class="crumbs__sep" aria-hidden="true">›</span>')}</nav>`;
  F.head = (title, lede = "", extra = "") => `<header class="vhead"><h1 class="vhead__title" tabindex="-1">${title}</h1>${lede ? `<p class="vhead__lede">${lede}</p>` : ""}${extra}</header>`;
  F.writing = (what) => `<div class="writing"><span class="writing__mark" aria-hidden="true">✎</span><p>${esc(F.S().being_written(what))}</p></div>`;
  F.loading = () => `<p class="loading mono">${esc(F.S().loading)}</p>`;
  F.section = (title, body, { n = "", id = "", more = "", cls = "" } = {}) => (body ? `<section class="sec ${cls}"${id ? ` id="${esc(id)}"` : ""}>
      <div class="sec__head"><h2 class="sec__title">${title}</h2>${n !== "" ? `<span class="sec__n mono">${esc(n)}</span>` : ""}${more ? `<span class="sec__more">${more}</span>` : ""}</div>${body}</section>` : "");
  /** select with option groups by part, for fields */
  F.fieldSelect = (name, cur, label, counts) => `<label class="sel"><span class="sel__label mono">${esc(label)}</span><select data-q="${esc(name)}">
      <option value="">${esc(F.S().all)}</option>${F.TAX.field_groups.map((g) => `<optgroup label="${esc(F.nm(g))}">${g.fields.map((fid) => { const f = F.fieldById[fid]; const c = counts ? counts[fid] || 0 : null;
        return f && (c === null || c || cur === fid) ? `<option value="${esc(fid)}"${cur === fid ? " selected" : ""}>${esc(F.nm(f))}${c !== null ? ` (${c})` : ""}</option>` : ""; }).join("")}</optgroup>`).join("")}</select></label>`;
  F.search = (name, val, ph) => `<label class="search"><span class="visually-hidden">${esc(F.S().search_label)}</span><input type="search" id="q-${esc(name)}" data-q="${esc(name)}" value="${esc(val || "")}" placeholder="${esc(ph)}" autocomplete="off" enterkeyhint="search"></label>`;
  F.chipLink = (href, label, on, n) => `<a class="chip" href="${href}"${on ? ' aria-current="true"' : ""}>${label}${n !== undefined ? `<small>${esc(n)}</small>` : ""}</a>`;

  /** prepare a model's inline SVG: unique ids per instance, labels in the current language */
  F.svgFix = (svg, key) => (svg || "")
    .replace(/\bid="([^"]+)"/g, (m, id) => `id="${id}-${key}"`)
    .replace(/url\(#([^)]+)\)/g, (m, id) => `url(#${id}-${key})`)
    .replace(/aria-labelledby="([^"]+)"/g, (m, id) => `aria-labelledby="${id.split(/\s+/).map((x) => x + "-" + key).join(" ")}"`)
    .replace(/<text([^>]*?)data-en="([^"]*)"([^>]*?)data-zh="([^"]*)"([^>]*)>[^<]*<\/text>/g, (m, a, en, b, zh, c) => `<text${a}data-en="${en}"${b}data-zh="${zh}"${c}>${F.zh() ? zh : en}</text>`)
    .replace(/<text([^>]*?)data-zh="([^"]*)"([^>]*?)data-en="([^"]*)"([^>]*)>[^<]*<\/text>/g, (m, a, zh, b, en, c) => `<text${a}data-zh="${zh}"${b}data-en="${en}"${c}>${F.zh() ? zh : en}</text>`);
})();
