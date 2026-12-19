// Ornaments in the spirit of a printed Chumash: hexagram badges, a 12-petal rosette (12 tribes), a title cartouche.
// Hebrew numerals (gematria): 15 → ט״ו, 16 → ט״ז
export function toHeb(n) {
  const U = ["", "א", "ב", "ג", "ד", "ה", "ו", "ז", "ח", "ט"], T = ["", "י", "כ", "ל", "מ", "נ", "ס", "ע", "פ", "צ"], H = ["", "ק", "ר", "ש", "ת"];
  let s = ""; let x = n;
  while (x >= 400) { s += "ת"; x -= 400; }
  if (x >= 100) { s += H[Math.floor(x / 100)]; x %= 100; }
  if (x === 15) s += "טו"; else if (x === 16) s += "טז"; else { s += T[Math.floor(x / 10)]; s += U[x % 10]; }
  return s.length > 1 ? s.slice(0, -1) + "״" + s.slice(-1) : s + "׳";
}
export const toAr = toHeb;

// six-pointed star badge (two interlaced triangles, double gold outline)
export function Star8({ size = 46, fill = "var(--star-fill)", stroke = "var(--gold)", children, className = "" }) {
  const tri = (up) => up ? "M50 4 L91 75 H9 Z" : "M50 96 L9 25 H91 Z";
  return (
    <span className={"star8 " + className} style={{ width: size, height: size }}>
      <svg viewBox="0 0 100 100" width={size} height={size} aria-hidden="true">
        <g fill={fill} stroke={stroke} strokeWidth="3.4" strokeLinejoin="round"><path d={tri(true)} /><path d={tri(false)} /></g>
        <g fill="none" stroke={stroke} strokeWidth="1.2" opacity=".55" transform="translate(50 50) scale(.74) translate(-50 -50)"><path d={tri(true)} /><path d={tri(false)} /></g>
      </svg>
      <span className="star8-in">{children}</span>
    </span>
  );
}

export function Rosette({ size = 236 }) {
  const petals = [...Array(12).keys()].map((i) => <path key={i} d="M100 20 C 110 42, 110 56, 100 72 C 90 56, 90 42, 100 20 Z" transform={`rotate(${i * 30} 100 100)`} />);
  const dots = [...Array(24).keys()].map((i) => { const a = (i * Math.PI * 2) / 24; return <circle key={i} cx={100 + 94 * Math.cos(a)} cy={100 + 94 * Math.sin(a)} r="1.9" />; });
  return (
    <svg className="rosette" viewBox="0 0 200 200" width={size} height={size} aria-hidden="true">
      <g className="ros-petals">{petals}</g>
      <circle cx="100" cy="100" r="86" className="ros-line" /><circle cx="100" cy="100" r="90" className="ros-line thin" />
      <g className="ros-dots">{dots}</g>
    </svg>
  );
}

export function SurahBanner({ ar, sub, num }) {
  return (
    <div className="banner">
      <svg viewBox="0 0 600 110" preserveAspectRatio="none" aria-hidden="true" className="banner-bg">
        <defs><pattern id="bn-pat" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M12 3l7 12H5zM12 21L5 9h14z" fill="none" stroke="var(--gold)" strokeWidth=".8" opacity=".55" /></pattern></defs>
        <path d="M40 8 H560 Q592 8 592 40 V70 Q592 102 560 102 H40 Q8 102 8 70 V40 Q8 8 40 8 Z" fill="var(--banner)" stroke="var(--gold)" strokeWidth="3" />
        <path d="M46 18 H554 Q582 18 582 44 V66 Q582 92 554 92 H46 Q18 92 18 66 V44 Q18 18 46 18 Z" fill="url(#bn-pat)" stroke="var(--gold)" strokeWidth="1.2" />
        <rect x="118" y="26" width="364" height="58" rx="10" fill="var(--banner-in)" stroke="var(--gold)" strokeWidth="1.5" />
      </svg>
      <div className="banner-text"><span className="ar banner-ar" dir="rtl" lang="he">{ar}</span></div>
      {num != null && <Star8 size={40} className="banner-num">{num}</Star8>}
      {sub && <span className="banner-sub">{sub}</span>}
    </div>
  );
}

export function Divider() {
  return (
    <div className="divider" aria-hidden="true">
      <span /><svg viewBox="0 0 24 24" width="18" height="18"><path d="M12 2.5l8.2 14.2H3.8zM12 21.5L3.8 7.3h16.4z" fill="none" stroke="var(--gold)" strokeWidth="1.6" strokeLinejoin="round" /></svg><span />
    </div>
  );
}

// end of verse: sof pasuq + verse number in Hebrew letters
export function AyahEnd({ n, onPick, picked }) {
  const kids = <><span className="sof">׃</span><span className="vnum">{toHeb(n)}</span></>;
  if (!onPick) return <span className="ayah-end" aria-label={`verse ${n}`}>{kids}</span>;
  return <button type="button" className={"ayah-end pick" + (picked ? " on" : "")} aria-pressed={!!picked} aria-label={`verse ${n}`} onClick={(e) => { e.stopPropagation(); onPick(n); }}>{kids}</button>;
}
