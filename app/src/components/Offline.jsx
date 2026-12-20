import { useEffect, useState } from "react";
import { useStore } from "../store";
import { abs, removeAll, usage, mb, useInstall, checkAll, useAll } from "../offline";
import OfflineCard from "./OfflineCard";
import { DATA_VERSION } from "../data";

/* global __OFFLINE__ */
export const PARTS = () => [
  { cache: "torah-text-v1", urls: __OFFLINE__.ch.map((p) => abs(`${p}?v=${DATA_VERSION}`)) },
  { cache: "bina-audio-v1", urls: __OFFLINE__.audio.map((p) => abs(p)) },
];
const S = {
  ru: { title: "Офлайн", hint: "Скачайте всё один раз — и Бина работает без интернета: весь Танах, переводы, уроки и звук.",
    install: "Установить приложение", installed: "Приложение установлено ✓", iosHow: "Чтобы установить: в Safari нажмите «Поделиться» ↑, затем «На экран „Домой“».", otherHow: "Чтобы установить: в меню браузера выберите «Установить приложение» или «Добавить на главный экран».",
    pack: "Весь Танах и звук для чтения", sub: "929 глав, переводы и все записи «Учусь читать»", get: "Скачать", retry: "Докачать", stop: "Пауза", del: "Удалить", ready: "Всё сохранено — можно без интернета", of: "из", failed: "не скачалось", used: "Занято на устройстве" },
  en: { title: "Offline", hint: "Download everything once and Bina works without internet: the whole Tanakh, translations, lessons and audio.",
    install: "Install the app", installed: "App installed ✓", iosHow: "To install: in Safari tap Share ↑, then “Add to Home Screen”.", otherHow: "To install: choose “Install app” or “Add to Home screen” in the browser menu.",
    pack: "The whole Tanakh and reading audio", sub: "929 chapters, translations and all “Learn to read” recordings", get: "Download", retry: "Resume", stop: "Pause", del: "Delete", ready: "All saved — works without internet", of: "of", failed: "failed", used: "Used on this device" },
};
export const ALL = { getParts: async () => PARTS(), size: 49e6, what: (lang) => (lang === "en" ? "The whole Tanakh, translations, lessons and all audio" : "Весь Танах, переводы, уроки и весь звук") };
export default function Offline() {
  const st = useStore().settings; const L = S[st.lang] || S.ru; const inst = useInstall(); const a = useAll();
  const [use, setUse] = useState(null);
  useEffect(() => { usage().then(setUse); }, [a.have, a.run]);
  const full = a.checked && a.total > 0 && a.have >= a.total && !a.run;
  const del = async () => { for (const p of PARTS()) await removeAll(p.cache, p.urls); checkAll(ALL.getParts); };
  return (
    <div className="set col offline">
      <span>{L.title}</span>
      <p className="muted small">{L.hint}</p>
      {inst.installed ? <p className="small ok">{L.installed}</p> : inst.canPrompt ? <button className="btn" onClick={inst.prompt}>{L.install}</button> : <p className="small muted">{inst.ios ? L.iosHow : L.otherHow}</p>}
      <OfflineCard {...ALL} />
      {full && <button className="btn ghost sm" onClick={del}>{L.del}</button>}
      {use && use.usage > 0 && <p className="muted small">{L.used}: {mb(use.usage)}</p>}
    </div>
  );
}
