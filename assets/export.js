/* Future Reality Inspire — Markdown export (SKILL.md / README.md / reading list). */
(() => {
  "use strict";
  const SITE = "https://future.reality.design";

  const text = {
    work(w, lang) {
      const zh = lang === "zh";
      return { description: zh ? w.description_zh : w.description, idea: zh ? w.idea_zh : w.idea_en, method: zh ? w.method_zh : w.method, note: zh ? w.note_zh : w.note };
    },
  };

  const L = {
    en: {
      skillDesc: (n) => `${n} works I starred in Future Reality Inspire (${SITE}): designing futures — futures studies and foresight, speculative and critical design, design fiction, experiential futures, science fiction and its theory, futurisms, AI narratives and hyperstition. For each: what it is, its core idea, key concept, caveats, and links. Use when brainstorming speculative design or futures projects, writing related work, or planning a course or workshop.`,
      skillTitle: "Designing futures: my starred works",
      source: (d, n) => `Source: ${SITE} · exported ${d} · ${n} works.`,
      howTitle: "How to use this skill",
      how: [
        "Start from these works and name the work and creator you build on.",
        "Propose new directions by combining methods, concepts and modes of futuring from two or more works.",
        "Cite papers only with the DOI / URL listed here; do not invent references.",
        "Do not invent details that are not described here.",
      ],
      field: "Field", organisms: "Modes · lenses", concept: "Key concept", venue: "Published", idea: "Idea", what: "What it is", method: "How it works", note: "Note",
      paper: "Paper", video: "Video", page: "Project page",
      readmeTitle: "My picks from Future Reality Inspire",
      readmeIntro: (n) => `${n} works I starred on ${SITE}. For an AI assistant, load the companion SKILL.md.`,
      listTitle: "Reading list — Future Reality Inspire",
    },
    zh: {
      skillDesc: (n) => `我在 Future Reality Inspire（${SITE}）收藏的 ${n} 项，涵盖未来设计：未来学与前瞻、思辨与批判设计、设计虚构、经验性未来、科幻及其理论、各种未来主义、AI 叙事与超信。每项包括：内容、核心想法、关键概念、注意事项与链接。在构思思辨设计或未来项目、撰写相关研究综述、准备课程或工作坊时使用。`,
      skillTitle: "设计未来：我的收藏",
      source: (d, n) => `来源：${SITE} · 导出于 ${d} · 共 ${n} 件作品。`,
      howTitle: "如何使用这个 skill",
      how: [
        "从这些作品出发，并说明借鉴的是哪件作品、哪位创作者。",
        "把两项或更多条目的方法、概念与未来化模式组合起来，提出新的方向。",
        "引用论文时只使用这里列出的 DOI 或链接，不要编造参考文献。",
        "不要编造这里没有描述的细节。",
      ],
      field: "领域", organisms: "模式 · 视角", concept: "关键概念", venue: "出处", idea: "核心想法", what: "内容", method: "方法", note: "注",
      paper: "论文", video: "视频", page: "项目主页",
      readmeTitle: "我在 Future Reality Inspire 的收藏",
      readmeIntro: (n) => `我在 ${SITE} 收藏的 ${n} 件作品。给 AI 助手使用时，请加载配套的 SKILL.md。`,
      listTitle: "阅读清单 — Future Reality Inspire",
    },
  };

  const label = (pairs, k, zh) => { const r = pairs.find((p) => p[0] === k); return r ? (zh ? r[2] : r[1]) : k; };
  const fieldName = (data, id, zh) => { const f = data.taxonomy.fields.find((x) => x.id === id); return f ? (zh ? f.zh : f.en) : id; };
  const subName = (data, w, zh) => {
    const f = data.taxonomy.fields.find((x) => x.id === w.field);
    const s = f && f.subs.find((x) => x.id === w.sub);
    return s ? (zh ? s.zh : s.en) : "";
  };
  const names = (w) => w.authors || "";

  function block(w, data, lang) {
    const s = L[lang], zh = lang === "zh", t = text.work(w, lang);
    const p = w.paper || {};
    return [
      `### ${w.title} — ${names(w, data)}${w.year ? ` (${w.year})` : ""}`,
      `- ${s.field}: ${fieldName(data, w.field, zh)} / ${subName(data, w, zh)}`,
      w.venue ? `- ${s.venue}: ${w.venue}` : "",
      (w.modes || []).length + (w.lenses || []).length ? `- ${s.organisms}: ${[...(w.modes || []).map((o) => label(data.taxonomy.modes, o, zh)), ...(w.lenses || []).map((o) => label(data.taxonomy.lenses, o, zh))].join(", ")}` : "",
      w.concept ? `- ${s.concept}: ${zh ? w.concept_zh || w.concept : w.concept}` : "",
      t.idea ? `- ${s.idea}: ${t.idea}` : "",
      t.description ? `- ${s.what}: ${t.description}` : "",
      t.method ? `- ${s.method}: ${t.method}` : "",
      t.note ? `- ${s.note}: ${t.note}` : "",
      p.url ? `- ${s.paper}: ${p.url}${p.venue ? ` (${p.venue})` : ""}` : "",
      w.video && w.video.url ? `- ${s.video}: ${w.video.url}` : "",
      w.source_url ? `- ${s.page}: ${w.source_url}` : "",
    ].filter(Boolean).join("\n");
  }
  const today = () => new Date().toISOString().slice(0, 10);

  function skillMd(list, data, lang) {
    const s = L[lang];
    return [
      "---", "name: designing-futures-inspiration", `description: ${s.skillDesc(list.length)}`, "---", "",
      `# ${s.skillTitle}`, "", s.source(today(), list.length), "", `## ${s.howTitle}`, "",
      ...s.how.map((x) => `- ${x}`), "", ...list.map((w) => block(w, data, lang) + "\n"),
    ].join("\n");
  }
  function readmeMd(list, data, lang) {
    const s = L[lang];
    return [`# ${s.readmeTitle}`, "", s.readmeIntro(list.length), "", ...list.map((w) => block(w, data, lang) + "\n")].join("\n");
  }
  function readingList(list, data, lang) {
    const s = L[lang];
    const rows = [...list].sort((a, b) => (a.year || 0) - (b.year || 0))
      .map((w) => { const p = w.paper || {}; const v = w.venue || p.venue; const u = p.doi ? `https://doi.org/${p.doi}` : p.url || w.source_url || "";
        return `- ${names(w, data)} (${w.year || "n.d."}). *${w.title}*.${v ? ` ${v}.` : ""}${u ? " " + u : ""}`; });
    return [`# ${s.listTitle}`, "", s.source(today(), rows.length), "", ...rows, ""].join("\n");
  }

  window.NriText = text;
  window.NriExport = { skillMd, readmeMd, readingList };
})();
