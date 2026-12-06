import { useState } from "react";
import { resetAll, setSetting, useStore } from "../store";
import { t } from "../i18n";
import Heb from "../components/Heb";
export default function Settings() {
  const s = useStore().settings; const [sure, setSure] = useState(false);
  const seg = (key, opts, cur) => <div className="seg">{opts.map(([v, l]) => <button key={String(v)} aria-pressed={cur === v} onClick={() => { setSetting(key, v); if (key === "theme") setSetting("themeSet", true); }}>{l}</button>)}</div>;
  return (
    <div className="page settings">
      <h1 className="title">{t("settings")}</h1>
      <div className="set"><span>{t("language")}</span>{seg("lang", [["ru", "Русский"], ["en", "English"]], s.lang)}</div>
      <div className="set"><span>{t("theme")}</span>{seg("theme", [["light", t("themeLight")], ["dark", t("themeDark")], ["auto", t("themeAuto")]], s.theme || "light")}</div>
      <div className="set"><span>{t("silent")}<small className="muted block">{t("silentHint")}</small></span>{seg("silent", [[false, t("off")], [true, t("on")]], !!s.silent)}</div>
      <div className="set"><span>{t("listenEx")}</span>{seg("listenEx", [[true, t("on")], [false, t("off")]], s.listenEx !== false)}</div>
      <div className="set"><span>{t("translit")}</span>{seg("translit", [[true, t("on")], [false, t("off")]], s.translit)}</div>
      <div className="set col"><span>{t("textSize")}</span><input type="range" min="0.8" max="1.6" step="0.1" value={s.size} onChange={(e) => setSetting("size", +e.target.value)} />
        <Heb size={1.6}>בְּרֵאשִׁית בָּרָא אֱלֹהִים אֵת הַשָּׁמַיִם וְאֵת הָאָרֶץ</Heb></div>
      <div className="set col"><span>{t("about")}</span><p className="muted small">{t("sources")}</p></div>
      <button className={"btn " + (sure ? "danger" : "ghost")} onClick={() => { if (sure) { resetAll(); setSure(false); } else setSure(true); }}>{sure ? t("resetSure") : t("reset")}</button>
    </div>
  );
}
