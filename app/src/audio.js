// One shared <audio> for recorded headwords + the device's Hebrew voice for any other word. Every play starts from a tap.
import { getState } from "./store";
let el = null, current = null, onEnd = null, rate = 1;
export function setRate(r) { rate = r; if (el) { el.defaultPlaybackRate = r; el.playbackRate = r; } }
export function play(url, done, { auto = false } = {}) {
  if (getState().settings.muted) { done && done(); return false; }   // sound switched off: nothing plays at all
  if (auto && getState().settings.silent) { done && done(); return false; }
  stopSpeech();
  if (!el) { el = new Audio(); el.preload = "auto"; window.__binaAudio = el; el.addEventListener("ended", () => { current = null; onEnd && onEnd(); }); }
  if (current === url && !el.paused) { el.pause(); current = null; onEnd && onEnd(); return false; }
  onEnd = done || null; current = url; el.src = url; el.defaultPlaybackRate = rate; el.playbackRate = rate;
  el.play().catch(() => { current = null; done && done(); });
  return true;
}
export const stop = () => { if (el) el.pause(); current = null; stopSpeech(); };
const synth = typeof window !== "undefined" ? window.speechSynthesis : null;
const heVoice = () => (synth ? synth.getVoices().find((v) => /^he|^iw/i.test(v.lang)) : null);
export const canSpeak = () => !!synth;
function stopSpeech() { try { synth && synth.cancel(); } catch { /* ignore */ } }
// speak pointed Hebrew with the device voice (the Name is read as "Adonai")
export function speak(text, done) {
  if (!synth || getState().settings.muted) { done && done(); return false; }
  if (el) el.pause();
  stopSpeech();
  const u = new SpeechSynthesisUtterance(text.replace(/יְהוָה|יְהֹוָה|יהוה/g, "אֲדֹנָי").replace(/־/g, " "));
  u.lang = "he-IL"; const v = heVoice(); if (v) u.voice = v; u.rate = 0.85;
  u.onend = u.onerror = () => done && done();
  synth.speak(u); return true;
}
