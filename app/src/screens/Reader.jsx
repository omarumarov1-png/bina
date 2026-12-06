import { useEffect, useState } from "react";
import Heb from "../components/Heb";
import Ayah from "../components/Ayah";
import { SurahBanner, Star8, toHeb, Divider } from "../components/Ornaments";
import { loadChapter, loadChapterStats } from "../data";
import { useStore } from "../store";
import { t } from "../i18n";
const pct = (stat, known) => { let n = 0; for (const id in stat.c) if (known[id]) n += stat.c[id]; return n / stat.t; };

// Five books → chapter grid + weekly portions
export function SurahList({ data, go }) {
  const st = useStore(); const [stats, setStats] = useState(null); const { books, chapters, parashot } = data.books;
  const [open, setOpen] = useState(() => { try { return +sessionStorage.getItem("bina-book") || 1; } catch { return 1; } });
  const [tab, setTab] = useState("par");
  useEffect(() => { loadChapterStats().then(setStats); }, []);
  const pick = (b) => { setOpen(b); try { sessionStorage.setItem("bina-book", b); } catch { /* ignore */ } };
  const en = st.settings.lang === "en"; const bk = books[open - 1];
  return (
    <div className="page">
      <h1 className="title">{t("books")}</h1><Divider />
      <div className="book-tabs">{books.map((b) => <button key={b.b} aria-pressed={open === b.b} onClick={() => pick(b.b)}><Heb size={1.05}>{b.he}</Heb><small>{en ? b.en : b.ru}</small></button>)}</div>
      <div className="seg center-seg"><button aria-pressed={tab === "par"} onClick={() => setTab("par")}>{t("parashot")}</button><button aria-pressed={tab === "ch"} onClick={() => setTab("ch")}>{t("chapters")}</button></div>
      {tab === "ch" ? (
        <div className="ch-grid">{bk.chapters.map((s) => { const c = chapters[s - 1]; const p = stats ? pct(stats[s - 1], st.known) : 0;
          return <button key={s} className="ch" onClick={() => go(`read/${s}`)}><b>{c.c}</b><Heb size={.85}>{toHeb(c.c)}</Heb><span className="mini"><i style={{ width: `${p * 100}%` }} /></span></button>; })}</div>
      ) : (
        <div className="slist">{parashot.filter((p) => p.b === open).map((p) => { const a = chapters[p.from[0] - 1], z = chapters[p.to[0] - 1];
          return (
            <button key={p.n} className="srow" onClick={() => go(`read/${p.from[0]}/${p.from[1]}`)}>
              <Star8 size={44} className="snum">{p.n}</Star8>
              <span className="sname"><b>{en ? p.en : p.ru}</b><small>{a.c}:{p.from[1]} – {z.c}:{p.to[1]}</small></span>
              <span className="sright"><Heb size={1.3}>{p.he}</Heb></span>
            </button>); })}</div>
      )}
    </div>
  );
}

export function Surah({ data, s, v, go }) {
  const [d, setD] = useState(null); const st = useStore();
  const { books, chapters, parashot } = data.books; const c = chapters[s - 1]; const b = books[c.b - 1]; const en = st.settings.lang === "en";
  useEffect(() => { setD(null); loadChapter(s).then(setD); }, [s]);
  useEffect(() => { if (!d) return; if (v > 1) { const el = document.getElementById(`ay-${v}`); el && el.scrollIntoView({ block: "center" }); } else window.scrollTo(0, 0); }, [d, v]);
  if (!d) return <div className="page center"><div className="spinner" /></div>;
  let tot = 0, kn = 0; d.v.forEach((x) => x.w.forEach((w) => { tot++; if (w[3] && st.known[w[3]]) kn++; }));
  const starts = Object.fromEntries(parashot.filter((p) => p.from[0] === s).map((p) => [p.from[1], p]));
  return (
    <div className="page reader">
      <div className="reader-head"><button className="x" onClick={() => go("read")}>←</button><span className="muted">{en ? b.en : b.ru} {c.c} · {Math.round((kn / tot) * 100)}% {t("understood")}</span></div>
      <SurahBanner ar={`${b.he} ${toHeb(c.c)}`} sub={`${en ? b.en : `${b.ru} · ${b.tr}`} · ${t("chapter")} ${c.c} · ${c.verses} ${t("verses")}`} num={c.c} />
      <p className="hint">{t("tapWord")}</p>
      <div className="mushaf">{d.v.map((x) => (
        <div key={x.a} id={`ay-${x.a}`} className={v === x.a ? "playing" : ""}>
          {starts[x.a] && <div className="par-start"><Heb size={1.25}>פָּרָשַׁת {starts[x.a].he}</Heb><small>{t("parasha")} · {en ? starts[x.a].en : starts[x.a].ru}</small></div>}
          <Ayah k={`${s}:${x.a}`} ayah={x} lemmasById={data.byId} size={1.5} plain />
        </div>))}</div>
      <Divider />
      <div className="reader-nav">
        {s > 1 && <button className="btn ghost" onClick={() => go(`read/${s - 1}`)}>← {t("chapter")} {chapters[s - 2].c}</button>}
        {s < chapters.length && <button className="btn ghost" onClick={() => go(`read/${s + 1}`)}>{chapters[s].b !== c.b ? (en ? books[chapters[s].b - 1].en : books[chapters[s].b - 1].ru) : `${t("chapter")} ${chapters[s].c}`} →</button>}
      </div>
    </div>
  );
}
