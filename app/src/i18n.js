import { getState } from "./store";
const T = {
  ru: { abc: "Учусь читать", abcHint: "Настоящие слова и стихи Торы с транслитерацией латиницей — от коротких слов к целым стихам. Нажмите на слово, чтобы услышать его.", abcWordsSec: "Лёгкие слова", abcFamous: "Известные стихи", abcShort: "Короткие стихи", abcShortHint: "Самые короткие стихи Торы — по 3–6 слов", abcWords: "слов",
    abcLv1: "Две буквы", abcLv2: "Три буквы", abcLv3: "Четыре буквы", abcLv4: "С приставками и окончаниями", abcRead: "Прочитайте вслух", abcCheck: "Проверить себя", abcHowRead: "Как читается это слово?", abcHearPick: "Послушайте и выберите слово",
    abcAlong: "▶ Читать по словам", abcWhole: "Весь стих", abcShowTl: "С транслитерацией", abcSelf: "Проверь себя", abcSelfHint: "Прочитайте слово сами, потом нажмите на него — появится транслитерация и звук", abcPrev: "Назад", abcNext: "Следующий стих", loadFail: "Не удалось загрузить. Проверьте интернет.", abcHome: "Читайте Тору на иврите: лёгкие слова и стихи с транслитерацией", home: "Главная", read: "Чтение", review: "Повторение", settings: "Настройки", know: "вы понимаете", ofQuran: "слов Торы", continue: "Продолжить", lesson: "Урок", start: "Начать",
    words: "слов", due: "к повторению", streak: "дней подряд", path: "Путь", newWord: "Новое слово", meets: "встречается в Торе", times: "раз", inAyah: "В стихе", next: "Дальше",
    correct: "Верно!", wrong: "Правильно:", choose: "Выберите значение", chooseAr: "Выберите слово", listen: "Послушайте и выберите", match: "Соедините пары", inContext: "Что значит выделенное слово?",
    done: "Урок пройден!", plus: "Тора, которую вы понимаете", backHome: "На главную", nothingDue: "Сейчас повторять нечего — загляните позже или пройдите новый урок.",
    books: "Пятикнижие", chapters: "Главы", parashot: "Недельные главы", understood: "понятно", tapWord: "Нажмите на слово, чтобы увидеть значение", appMeaning: "значение — перевод приложения", trSrc: "Синодальный перевод",
    language: "Язык", translit: "Транслитерация", textSize: "Размер текста на иврите", reset: "Сбросить прогресс", resetSure: "Нажмите ещё раз, чтобы стереть весь прогресс", about: "О данных",
    sources: "Текст Торы (Ленинградский кодекс), разбор и пословные значения: STEPBible TAHOT (CC BY). Перевод стихов: Синодальный (рус.), JPS 1917 (англ.). Недельные главы: Sefaria. Русские значения слов — перевод приложения. Слова озвучены синтезом речи; Имя Всевышнего читается «Адонай».",
    learned: "изучено", xp: "XP", locked: "Сначала пройдите предыдущие уроки", learnThis: "Это слово есть в уроке", inSurahs: "Это слово в разных главах", verses: "стихов", part: "Часть", wordsRange: "слова",
    keys: "Ключи к словам", keyExamples: "Примеры из разных глав", theme: "Тема", themeAuto: "Авто", themeLight: "Светлая", themeDark: "Ночная", silent: "Тихий режим", silentHint: "ничего не звучит само; упражнений на слух нет",
    silentOn: "Тихий режим включён", silentOff: "Звук включён", listenEx: "Упражнения на слух", on: "Вкл", off: "Выкл", night: "Ночная тема",
    keysHint: "Приставки и окончания, которые есть почти в каждом стихе: «и», «в», «его», «их»…", prefix: "Приставка", suffix: "Окончание", whatPart: "Что значит выделенная часть слова?",
    wordVoice: "Слово целиком — голосом устройства", headword: "Словарная форма", chapter: "Глава", parasha: "Недельная глава", open: "Открыть", viewText: "Текст", viewWords: "Пословно", trShow: "Перевод", glossShow: "Подстрочник", verseDay: "Стих дня", openChapter: "Открыть главу", fromStart: "С начала главы", continueReading: "Продолжить чтение", transfer: "Перенос прогресса", transferHint: "На iPhone приложение на экране «Домой» и Safari хранят прогресс отдельно. В том месте, где есть прогресс, нажмите «Скопировать код», затем в другом месте вставьте код и нажмите «Загрузить». Прогресс объединится, ничего не сотрётся.", copyCode: "Скопировать код", copied: "Код скопирован ✓", pasteHere: "Вставьте код сюда", load: "Загрузить", loaded: "Прогресс загружен ✓", badCode: "Код не подошёл — скопируйте его целиком", petucha: "открытый абзац", setuma: "закрытый абзац" },
  en: { abc: "Learn to read", abcHint: "Real Torah words and verses with English transliteration — from short words to whole verses. Tap a word to hear it.", abcWordsSec: "Easy words", abcFamous: "Famous verses", abcShort: "Short verses", abcShortHint: "The shortest verses of the Torah — 3 to 6 words each", abcWords: "words",
    abcLv1: "Two letters", abcLv2: "Three letters", abcLv3: "Four letters", abcLv4: "With prefixes and endings", abcRead: "Read it aloud", abcCheck: "Check yourself", abcHowRead: "How is this word read?", abcHearPick: "Listen and choose the word",
    abcAlong: "▶ Read word by word", abcWhole: "Whole verse", abcShowTl: "With transliteration", abcSelf: "Test yourself", abcSelfHint: "Read the word yourself, then tap it to see the transliteration and hear it", abcPrev: "Back", abcNext: "Next verse", loadFail: "Could not load. Check your connection.", abcHome: "Read the Torah in Hebrew: easy words and verses with transliteration", home: "Home", read: "Read", review: "Review", settings: "Settings", know: "you understand", ofQuran: "of Torah words", continue: "Continue", lesson: "Lesson", start: "Start",
    words: "words", due: "due", streak: "day streak", path: "Path", newWord: "New word", meets: "appears in the Torah", times: "times", inAyah: "In the verse", next: "Next",
    correct: "Correct!", wrong: "Answer:", choose: "Choose the meaning", chooseAr: "Choose the word", listen: "Listen and choose", match: "Match the pairs", inContext: "What does the highlighted word mean?",
    done: "Lesson complete!", plus: "of the Torah you understand", backHome: "Home", nothingDue: "Nothing to review right now — come back later or take a new lesson.",
    books: "The Five Books", chapters: "Chapters", parashot: "Weekly portions", understood: "understood", tapWord: "Tap a word to see its meaning", appMeaning: "meaning", trSrc: "Translation: JPS 1917",
    language: "Language", translit: "Transliteration", textSize: "Hebrew text size", reset: "Reset progress", resetSure: "Tap again to erase all progress", about: "About the data",
    sources: "Torah text (Leningrad Codex), parsing and word glosses: STEPBible TAHOT (CC BY). Verse translations: Russian Synodal, JPS 1917. Weekly portions: Sefaria. Words are voiced by speech synthesis; the Name is read “Adonai”.",
    learned: "learned", xp: "XP", locked: "Finish the previous lessons first", learnThis: "This word is in lesson", inSurahs: "This word across the chapters", verses: "verses", part: "Part", wordsRange: "words",
    keys: "Keys to words", keyExamples: "Examples from different chapters", theme: "Theme", themeAuto: "Auto", themeLight: "Light", themeDark: "Night", silent: "Silent mode", silentHint: "nothing plays by itself; no listening exercises",
    silentOn: "Silent mode on", silentOff: "Sound on", listenEx: "Listening exercises", on: "On", off: "Off", night: "Night theme",
    keysHint: "Prefixes and endings found in almost every verse: “and”, “in”, “his”, “their”…", prefix: "Prefix", suffix: "Ending", whatPart: "What does the highlighted part mean?",
    wordVoice: "Whole word — device voice", headword: "Dictionary form", chapter: "Chapter", parasha: "Weekly portion", open: "Open", viewText: "Text", viewWords: "Word by word", trShow: "Translation", glossShow: "Interlinear", verseDay: "Verse of the day", openChapter: "Open chapter", fromStart: "From the start", continueReading: "Continue reading", transfer: "Transfer progress", transferHint: "On iPhone the home-screen app and Safari keep progress separately. Where your progress is, tap “Copy code”; in the other place paste it and tap “Load”. Progress is merged, nothing is erased.", copyCode: "Copy code", copied: "Code copied ✓", pasteHere: "Paste the code here", load: "Load", loaded: "Progress loaded ✓", badCode: "That code didn’t work — copy all of it", petucha: "open paragraph", setuma: "closed paragraph" },
};
export const t = (k) => (T[getState().settings.lang] || T.ru)[k] || k;
export const meaning = (lemma) => (getState().settings.lang === "en" ? lemma.en : lemma.ru);
export const ayahTr = (a) => (getState().settings.lang === "en" ? a.en : a.ru);
// short word-level gloss for interlinear lines: app meaning of the lemma (RU) or the STEPBible gloss (EN / rare words)
export function cleanGloss(s) {
  return (s || "").replace(/<obj\.>/g, "").replace(/[<>[\]{}]/g, "").replace(/\s+/g, " ").replace(/¿/g, "?").trim();
}
export function wordGloss(w, lemmasById) {
  const l = w[3] && lemmasById[w[3]];
  if (getState().settings.lang !== "en" && l) return l.id === 1 ? "→" : l.ru.split(/[;(]/)[0].split(",")[0].trim();
  return cleanGloss(w[2]) || "→";
}
// true when the interlinear gloss falls back to English for a Russian reader (rare words outside the 600)
export const glossIsFallback = (w, lemmasById) => getState().settings.lang !== "en" && !(w[3] && lemmasById[w[3]]);
