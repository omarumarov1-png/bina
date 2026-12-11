// «Учусь читать»: elementary reading of real Torah words and short verses, with English transliteration.
import { useEffect, useMemo, useRef, useState } from "react";
import Heb from "../components/Heb";
import AudioBtn from "../components/AudioBtn";
import TrText from "../components/TrText";
import { Divider, Rosette, Star8, toAr } from "../components/Ornaments";
import { loadReading, readVerseAudio, readWordAudio, refLabel } from "../data";
import { play, stop } from "../audio";
import { finishRead, getState, markVerse, useStore } from "../store";
import { t } from "../i18n";
const shuffle = (a) => [...a].sort(() => Math.random() - 0.5);
const en = () => getState().settings.lang === "en";
const wordMeaning = (w) => (en() || !w.ru ? w.en : w.ru.split(/[;(]/)[0].trim());

function useReading() {
  const [d, setD] = useState(null); const [err, setErr] = useState(false);
  useEffect(() => { loadReading().then(setD).catch(() => setErr(true)); }, []);
  return [d, err];
}
const Loading = ({ err }) => <div className="page center">{err ? <p>{t("loadFail")}</p> : <div className="spinner" />}</div>;

// ---------- hub ----------
export function AbcHub({ data, go }) {
  const st = useStore(); const [R, err] = useReading();
  if (!R) return <Loading err={err} />;
  const done = st.readDone || {}; const vr = st.versesRead || {};
  const next = R.lessons.findIndex((_, i) => !done[i]);
  const lvName = (lv) => t("abcLv" + lv);
  const vrow = (v) => { const [s, a] = v.k.split(":");
    return <button key={v.k} className={"abc-verse" + (vr[v.k] ? " done" : "")} onClick={() => go(`abc/v/${s}/${a}`)}>
      <span className="abc-vt"><b>{v.tru ? (en() ? v.ten : v.tru) : refLabel(data.books, v.k, st.settings.lang)}</b>
        <small>{v.tru ? refLabel(data.books, v.k, st.settings.lang) + " · " : ""}{v.w.length} {t("abcWords")}{vr[v.k] ? " · ✓" : ""}</small></span>
      <Heb size={1.15} className="abc-vh">{v.w.slice(0, 3).map((w) => w[0]).join(" ")}{v.w.length > 3 ? " …" : ""}</Heb></button>; };
  let lastLv = 0;
  return (
    <div className="page">
      <div className="quiz-top"><button className="x" onClick={() => go("")}>✕</button><h1 className="abc-h">{t("abc")}</h1></div>
      <p className="hint">{t("abcHint")}</p>
      <Divider /><h2 className="sec">{t("abcWordsSec")}</h2>
      <div className="path">{R.lessons.map((L, i) => {
        const head = L.lv !== lastLv ? <div key={"h" + i} className="part"><Star8 size={30} className="part-star">{toAr(L.lv)}</Star8><span>{lvName(L.lv)}</span></div> : null;
        lastLv = L.lv; const open = next === -1 || i <= next;
        return [head, <button key={i} className={"node" + (done[i] ? " done" : "") + (i === next ? " cur" : "") + (open ? "" : " locked")} onClick={() => open && go(`abc/w/${i}`)} title={open ? "" : t("locked")}>
          <Star8 size={52} className="num">{done[i] ? "✓" : toAr(i + 1)}</Star8>
          <span className="node-words"><Heb size={1.15}>{L.w.map((w) => w.h).join("  ·  ")}</Heb><small lang="en">{L.w.map((w) => w.tl).join(", ")}</small></span></button>];
      })}</div>
      <Divider /><h2 className="sec">{t("abcFamous")}</h2>
      <div className="abc-list">{R.famous.map(vrow)}</div>
      <Divider /><h2 className="sec">{t("abcShort")}</h2>
      <p className="hint">{t("abcShortHint")}</p>
      <div className="abc-list">{R.short.map(vrow)}</div>
    </div>
  );
}

// ---------- easy-words lesson: cards, then a reading quiz ----------
function buildQ(ws, silent) {
  const qs = [];
  ws.forEach((w) => {
    const o = shuffle([w, ...shuffle(ws.filter((x) => x !== w)).slice(0, 3)]);
    qs.push({ kind: "tl", w, opts: o });                                   // see Hebrew → pick the reading
    if (!silent) qs.push({ kind: "hear", w, opts: shuffle([w, ...shuffle(ws.filter((x) => x !== w)).slice(0, 3)]) });   // hear → pick the word
  });
  return shuffle(qs).slice(0, silent ? 8 : 12);
}
export function AbcWords({ idx, go }) {
  const st = useStore(); const [R, err] = useReading();
  const [step, setStep] = useState(0); const [shown, setShown] = useState(false);
  const [qi, setQi] = useState(0); const [pick, setPick] = useState(null); const [right, setRight] = useState(0); const [doneR, setDoneR] = useState(null);
  const L = R && R.lessons[idx];
  const qs = useMemo(() => (L ? buildQ(L.w, st.settings.silent) : []), [L]);
  useEffect(() => { if (L && step < L.w.length && shown) play(readWordAudio(L.w[step].a), null, { auto: true }); }, [shown, step, L]);
  useEffect(() => { const q = qs[qi]; if (q && q.kind === "hear" && step >= (L ? L.w.length : 0)) play(readWordAudio(q.w.a), null, { auto: true }); }, [qi, qs, step]);
  if (!R) return <Loading err={err} />;
  if (!L) { go("abc"); return null; }
  const n = L.w.length, total = n + qs.length;
  if (doneR) return (
    <div className="page done-page"><div className="burst"><Rosette size={150} /></div><h1>{t("done")}</h1><p className="score">{doneR.right} / {doneR.total}</p>
      <div className="hero-actions">{idx + 1 < R.lessons.length && <button className="btn big" onClick={() => go(`abc/w/${idx + 1}`)}>{t("lesson")} {idx + 2} →</button>}
        <button className="btn ghost" onClick={() => go("abc")}>{t("abc")}</button></div></div>);
  const top = (p) => <div className="quiz-top"><button className="x" onClick={() => { stop(); go("abc"); }}>✕</button><div className="bar"><i style={{ width: `${(p / total) * 100}%` }} /></div></div>;
  if (step < n) {
    const w = L.w[step];
    return (
      <div className="page card-page">{top(step)}
        <div className="word-card illum" key={step}>
          <p className="ask">{t("abcRead")} · {step + 1}/{n}</p>
          <div className="big-word"><Heb size={3.2}>{w.h}</Heb></div>
          {!shown ? <button className="btn alt" onClick={() => setShown(true)}>{t("abcCheck")}</button> : <>
            <p className="abc-tl" lang="en">{w.tl}</p>
            <AudioBtn url={readWordAudio(w.a)} big />
            <h2 className="meaning">{wordMeaning(w)}</h2>
            {w.b && <p className="muted">{t("headword")}: <Heb size={1.3}>{w.b}</Heb></p>}
            <p className="muted">{t("meets")} <b>{w.n}</b> {t("times")}</p></>}
        </div>
        <div className="sticky-actions"><button className="btn big" disabled={!shown} onClick={() => { stop(); setShown(false); setStep(step + 1); }}>{t("next")}</button></div>
      </div>);
  }
  const q = qs[qi];
  const answer = (o) => { if (pick) return; setPick(o); if (o === q.w) setRight(right + 1); play(readWordAudio(q.w.a), null, { auto: true }); };
  const nextQ = () => { stop(); setPick(null); if (qi + 1 < qs.length) setQi(qi + 1); else { const r = { right, total: qs.length }; finishRead(idx, 8 + right * 2); setDoneR(r); } };
  return (
    <div className="page quiz">{top(n + qi)}
      <p className="ask">{q.kind === "tl" ? t("abcHowRead") : t("abcHearPick")}</p>
      {q.kind === "tl" ? <div className="big-word"><Heb size={3}>{q.w.h}</Heb></div> : <div className="big-word"><AudioBtn url={readWordAudio(q.w.a)} big /></div>}
      <div className={"opts" + (q.kind === "hear" ? " ar-opts" : "")}>{q.opts.map((o, i) => {
        const cls = pick ? (o === q.w ? " right" : o === pick ? " wrongpick" : " dim") : "";
        return <button key={i} className={"opt" + cls} onClick={() => answer(o)}>{q.kind === "tl" ? <span lang="en" className="abc-opt-tl">{o.tl}</span> : <Heb size={1.7}>{o.h}</Heb>}</button>; })}</div>
      {pick && <div className={"abc-fb " + (pick === q.w ? "good" : "bad")}><b>{pick === q.w ? t("correct") : t("wrong")}</b> <Heb size={1.4}>{q.w.h}</Heb> <span lang="en">{q.w.tl}</span> — {wordMeaning(q.w)}</div>}
      {pick && <div className="sticky-actions"><button className="btn big" onClick={nextQ}>{t("next")}</button></div>}
    </div>);
}

// ---------- verse reader: every word with its transliteration, read-along ----------
export function AbcVerse({ data, s, a, go }) {
  const st = useStore(); const [R, err] = useReading();
  const [hide, setHide] = useState(false); const [open, setOpen] = useState({}); const [hi, setHi] = useState(-1); const run = useRef(0);
  useEffect(() => () => { run.current++; stop(); }, [s, a]);
  useEffect(() => { setOpen({}); setHi(-1); }, [s, a, hide]);
  if (!R) return <Loading err={err} />;
  const all = [...R.famous, ...R.short]; const k = `${s}:${a}`; const i = all.findIndex((v) => v.k === k);
  if (i < 0) { go("abc"); return null; }
  const v = all[i]; const prev = all[i - 1], next = all[i + 1];
  const say = (j) => { run.current++; setHi(j); play(readWordAudio(v.wa[j]), () => setHi(-1)); };
  const tapWord = (j) => { if (hide) setOpen({ ...open, [j]: true }); say(j); };
  const readAlong = () => { const my = ++run.current; let j = 0; markVerse(k);
    const stepW = () => { if (run.current !== my) return; if (j >= v.w.length) { setHi(-1); return; } setHi(j); if (hide) setOpen((o) => ({ ...o, [j]: true }));
      const cur = j++; play(readWordAudio(v.wa[cur]), () => setTimeout(stepW, 180)); };
    stepW(); };
  const goV = (x) => { const [S, A] = x.k.split(":"); go(`abc/v/${S}/${A}`); };
  const tr = en() ? v.en : v.ru;
  return (
    <div className="page card-page">
      <div className="quiz-top"><button className="x" onClick={() => { stop(); go("abc"); }}>✕</button>
        <div className="abc-vtitle"><b>{v.tru ? (en() ? v.ten : v.tru) : t("abcShort")}</b><small>{refLabel(data.books, k, st.settings.lang)}</small></div></div>
      <div className="word-card illum abc-card">
        <div className="abc-words" dir="rtl">{v.w.map((w, j) => (
          <button key={j} className={"abc-w" + (j === hi ? " hi" : "")} onClick={() => tapWord(j)}>
            <Heb size={2}>{w[0]}</Heb>
            <small lang="en" className={"abc-wtl" + (hide && !open[j] ? " veil" : "")}>{hide && !open[j] ? "?" : w[1]}</small>
          </button>))}</div>
        <p className="abc-line" lang="en">{hide ? "" : v.w.map((w) => w[1]).join(" ")}</p>
        <div className="abc-actions">
          <button className="btn" onClick={readAlong}>{t("abcAlong")}</button>
          <AudioBtn url={readVerseAudio(v.va)} label={t("abcWhole")} />
        </div>
        <div className="seg abc-toggle"><button aria-pressed={!hide} onClick={() => setHide(false)}>{t("abcShowTl")}</button>
          <button aria-pressed={hide} onClick={() => setHide(true)}>{t("abcSelf")}</button></div>
        {hide && <p className="hint">{t("abcSelfHint")}</p>}
        {tr && <><Divider /><p className="tr"><TrText text={tr} /></p><p className="src">{t("trSrc")}</p></>}
      </div>
      <div className="sticky-actions abc-nav">
        <button className="btn ghost" disabled={!prev} onClick={() => prev && goV(prev)}>← {t("abcPrev")}</button>
        <button className="btn" onClick={() => { markVerse(k); next ? goV(next) : go("abc"); }}>{next ? t("abcNext") + " →" : t("abc")}</button>
      </div>
    </div>);
}
