"""10 вариантов дизайна экрана урока -> design/variants.html (и PNG через snap.py)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
P = open(os.path.join(HERE, "..", "site", "mascot", "cookie-path.txt")).read().strip()

def M(size, eyes_dx=0, uid="a"):
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 120 120"><defs><clipPath id="c{uid}"><path d="{P}"/></clipPath>
<filter id="b{uid}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9"/></filter></defs>
<g clip-path="url(#c{uid})"><rect width="120" height="120" fill="#1a7fe8"/><g filter="url(#b{uid})"><circle cx="22" cy="20" r="46" fill="#3ccf7c"/>
<circle cx="96" cy="28" r="26" fill="#27c3c0"/><circle cx="58" cy="66" r="30" fill="#20a8d0"/><circle cx="108" cy="108" r="40" fill="#0b5fd6"/></g></g>
<rect x="{31+eyes_dx}" y="32" width="20" height="50" rx="10" fill="#fff"/><rect x="{69+eyes_dx}" y="32" width="20" height="50" rx="10" fill="#fff"/></svg>'''

MIC = '<div class="mic"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><rect x="9" y="3" width="6" height="12" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg></div>'

V = [
("Карточка", "Слово на белой карточке с мягкой тенью, Печенька сбоку подсказывает.", f'''
<div class="v1"><div class="row">{M(54,3,"1")}<div class="bub">Слушайте и повторяйте.</div></div>
<div class="crd"><small>НОВОЕ СЛОВО · 1/12</small><b>thank you</b><i>[ˈθæŋk juː]</i><span>спасибо</span></div>{MIC}</div>'''),
("Диалог", "Урок идёт как переписка: реплики Печеньки и ваши ответы с оценкой.", f'''
<div class="v2"><div class="m">{M(30,2,"2")}<p>Как по-английски «спасибо»?</p></div>
<div class="u"><p>thank you</p><em>✓ Верно</em></div><div class="m">{M(30,2,"2b")}<p>Отлично! Теперь звук TH — язык между зубами.</p></div>
<div class="big"><b>thank you</b><i>[ˈθæŋk juː]</i></div>{MIC}</div>'''),
("Флеш-карта", "Карточка переворачивается: спереди английское, сзади перевод.", f'''
<div class="v3"><div class="stack"><div class="c back"></div><div class="c mid"></div><div class="c front"><b>thank you</b><i>[ˈθæŋk juː]</i><u>нажмите, чтобы перевернуть</u></div></div>
<div class="dots"><span class="on"></span><span></span><span></span><span></span><span></span></div>{MIC}</div>'''),
("Облако над Печенькой", "Печенька в центре, слово появляется в её облачке.", f'''
<div class="v4"><div class="cloud"><b>thank you</b><i>[ˈθæŋk juː] · спасибо</i></div><div class="mm">{M(120,0,"4")}</div>{MIC}</div>'''),
("Градиент Печеньки", "Весь экран в цветах маскота, белый текст, волна голоса.", f'''
<div class="v5"><small>УРОК 1 · ПРИВЕТСТВИЯ</small><b>thank you</b><i>[ˈθæŋk juː]</i><span>спасибо</span>
<div class="wave">{"".join(f'<s style="height:{h}px"></s>' for h in [8,18,30,14,36,22,10,26,40,18,12,28,16,8])}</div><div class="mic w"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="#1a7fe8" stroke-width="2" stroke-linecap="round"><rect x="9" y="3" width="6" height="12" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg></div></div>'''),
("Типографика", "Строгий стиль: огромное слово, тонкие линии, минимум деталей.", f'''
<div class="v6"><div class="top"><span>01 / 12</span><span>A1</span></div><b>thank<br>you</b><hr><div class="two"><i>[ˈθæŋk juː]</i><span>спасибо</span></div>
<div class="bot">{M(26,2,"6")}<em>Повторите вслух</em>{MIC}</div></div>'''),
("Тёмный режим", "Как в кино: тёмный фон, слово подсвечивается по мере произношения.", f'''
<div class="v7"><div class="mm">{M(70,0,"7")}</div><b><span class="lit">thank</span> you</b><i>[ˈθæŋk juː]</i><span>спасибо</span>
<div class="bar"><i style="width:40%"></i></div>{MIC}</div>'''),
("Разделённый экран", "Слева слова урока и прогресс, справа текущее слово.", f'''
<div class="v8"><div class="l"><small>УРОК 1</small><p class="d">hello ✓</p><p class="d">good morning ✓</p><p class="on">thank you</p><p>please</p><p>goodbye</p></div>
<div class="r"><b>thank you</b><i>[ˈθæŋk juː]</i><span>спасибо</span><div class="mrow">{M(28,2,"8")}{MIC}</div></div></div>'''),
("Стекло", "Матовое стекло поверх размытых пятен цветов Печеньки.", f'''
<div class="v9"><div class="blob a"></div><div class="blob b"></div><div class="blob c"></div>
<div class="glass"><div class="row">{M(34,2,"9")}<small>Слушайте и повторяйте</small></div><b>thank you</b><i>[ˈθæŋk juː]</i><span>спасибо</span></div>{MIC}</div>'''),
("Разбор по звукам", "Слово разбито на звуки, трудный звук отмечен, есть шкала точности.", f'''
<div class="v10"><div class="row">{M(40,3,"10")}<div class="ring"><b>82%</b><small>точность</small></div></div>
<b class="w">thank you</b><div class="snd"><span class="bad">θ</span><span>æ</span><span>ŋ</span><span>k</span><span class="gap"></span><span>j</span><span>uː</span></div>
<p>Звук <b>TH</b>: кончик языка между зубами</p>{MIC}</div>'''),
]

CSS = """
*{box-sizing:border-box}body{margin:0;background:#eef0f4;font-family:-apple-system,BlinkMacSystemFont,"SF Pro Text",system-ui,sans-serif;color:#1d1d1f;padding:34px 34px 30px}
h1{margin:0 0 4px;font-size:30px;letter-spacing:-.03em}h1+p{margin:0 0 26px;color:#86868b;font-size:15px}
.grid{display:grid;grid-template-columns:repeat(5,340px);gap:24px}
.cell{display:flex;flex-direction:column;gap:10px}
.ph{width:340px;height:430px;border-radius:26px;overflow:hidden;background:#fbfbfd;box-shadow:0 1px 2px rgba(0,0,0,.05),0 14px 34px rgba(0,0,0,.12);position:relative}
.cap b{font-size:16px}.cap b span{display:inline-grid;place-items:center;width:24px;height:24px;border-radius:50%;margin-right:8px;color:#fff;font-size:12px;
background:linear-gradient(120deg,#3ccf7c,#27c3c0 38%,#1a7fe8 78%,#0b5fd6)}.cap p{margin:4px 0 0;color:#6e6e73;font-size:13px;line-height:1.4}
.mic{width:54px;height:54px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(120deg,#3ccf7c 0%,#27c3c0 38%,#20a8d0 58%,#1a7fe8 78%,#0b5fd6);box-shadow:0 8px 18px rgba(26,127,232,.35)}
.mic.w{background:#fff;box-shadow:0 8px 18px rgba(0,0,0,.18)}
.ph > div{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;padding:22px}
.ph > div > .mic{position:absolute;bottom:22px;left:50%;transform:translateX(-50%)}
i{font-style:normal}
/* 1 */.v1 .row{display:flex;gap:10px;align-items:center;align-self:stretch}.v1 .bub{background:#fff;border:1px solid #e5e5ea;border-radius:14px 14px 14px 4px;padding:9px 12px;font-size:13px;color:#424245}
.v1 .crd{margin-top:26px;width:100%;background:#fff;border-radius:20px;box-shadow:0 10px 30px rgba(0,0,0,.08);padding:30px 16px;display:flex;flex-direction:column;align-items:center;gap:6px}
.v1 small{font-size:10px;font-weight:600;color:#86868b;letter-spacing:.08em}.v1 b{font-size:42px;letter-spacing:-.04em}.v1 i{color:#86868b}.v1 span{font-size:18px;color:#424245;margin-top:6px}
/* 2 */.v2{gap:10px;align-items:stretch!important}.v2 .m{display:flex;gap:8px;align-items:flex-end}.v2 .m p{margin:0;background:#fff;border:1px solid #e5e5ea;border-radius:16px 16px 16px 4px;padding:9px 12px;font-size:13px;max-width:230px}
.v2 .u{align-self:flex-end;text-align:right}.v2 .u p{margin:0;background:#0071e3;color:#fff;border-radius:16px 16px 4px 16px;padding:9px 12px;font-size:14px}.v2 .u em{font-style:normal;font-size:11px;color:#30a46c;font-weight:600}
.v2 .big{margin-top:6px;text-align:center}.v2 .big b{display:block;font-size:34px;letter-spacing:-.04em}.v2 .big i{color:#86868b;font-size:13px}
/* 3 */.v3 .stack{position:relative;width:250px;height:250px;margin-top:40px}.v3 .c{position:absolute;inset:0;border-radius:22px;background:#fff;box-shadow:0 10px 30px rgba(0,0,0,.08)}
.v3 .back{transform:rotate(-7deg) translate(-8px,6px);background:#e9f3ff}.v3 .mid{transform:rotate(4deg) translate(6px,2px);background:#eafaf2}
.v3 .front{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;border:1px solid #e5e5ea}.v3 b{font-size:40px;letter-spacing:-.04em}.v3 i{color:#86868b}.v3 u{text-decoration:none;font-size:11px;color:#0071e3;margin-top:16px}
.v3 .dots{display:flex;gap:6px;margin-top:24px}.v3 .dots span{width:7px;height:7px;border-radius:50%;background:#d2d2d7}.v3 .dots .on{width:22px;border-radius:9px;background:#1a7fe8}
/* 4 */.v4 .cloud{margin-top:24px;background:#fff;border-radius:26px;padding:20px 26px;box-shadow:0 10px 30px rgba(0,0,0,.08);text-align:center;position:relative}
.v4 .cloud:after{content:"";position:absolute;left:50%;bottom:-10px;width:22px;height:22px;background:#fff;transform:translateX(-50%) rotate(45deg);border-radius:4px}
.v4 b{display:block;font-size:36px;letter-spacing:-.04em}.v4 i{color:#86868b;font-size:13px}.v4 .mm{margin-top:26px;filter:drop-shadow(0 14px 22px rgba(10,132,255,.3))}
/* 5 */.v5{background:radial-gradient(60% 50% at 10% 0%,rgba(255,255,255,.25),transparent 70%),linear-gradient(150deg,#3ccf7c 0%,#27c3c0 30%,#20a8d0 52%,#1a7fe8 75%,#0b5fd6);color:#fff;justify-content:center}
.v5 small{position:absolute;top:22px;font-size:10px;font-weight:600;letter-spacing:.08em;opacity:.8}.v5 b{font-size:46px;letter-spacing:-.04em}.v5 i{opacity:.85}.v5 span{font-size:18px;margin-top:8px;opacity:.95}
.v5 .wave{display:flex;gap:4px;align-items:center;height:44px;margin:22px 0 60px}.v5 .wave s{width:5px;border-radius:3px;background:rgba(255,255,255,.85)}
/* 6 */.v6{align-items:flex-start!important;padding:26px 26px!important}.v6 .top{display:flex;justify-content:space-between;width:100%;font-size:11px;font-weight:600;color:#86868b;letter-spacing:.06em}
.v6 b{font-size:64px;line-height:.95;letter-spacing:-.06em;margin-top:30px}.v6 hr{width:100%;border:0;border-top:1px solid #1d1d1f;margin:22px 0 12px}
.v6 .two{display:flex;justify-content:space-between;width:100%;font-size:15px}.v6 .two i{color:#86868b}.v6 .bot{position:absolute;left:26px;right:26px;bottom:24px;display:flex;align-items:center;gap:10px}
.v6 .bot em{font-style:normal;font-size:13px;color:#424245;flex:1}.v6 .bot .mic{width:46px;height:46px}
/* 7 */.v7{background:#0d1117;color:#e6edf3}.v7 .mm{margin-top:20px;filter:drop-shadow(0 0 30px rgba(39,195,192,.45))}.v7 b{font-size:42px;letter-spacing:-.04em;margin-top:22px;color:#59636e}
.v7 .lit{color:#fff;text-shadow:0 0 18px rgba(60,207,124,.6)}.v7 i{color:#8b949e;margin-top:4px}.v7 span{color:#c9d1d9;margin-top:6px}
.v7 .bar{width:70%;height:4px;background:#21262d;border-radius:4px;margin-top:22px}.v7 .bar i{display:block;height:100%;border-radius:4px;background:linear-gradient(90deg,#3ccf7c,#1a7fe8)}
/* 8 */.v8{flex-direction:row!important;padding:0!important}.v8 .l{width:118px;background:#f2f3f5;border-right:1px solid #e5e5ea;padding:20px 12px;font-size:12px}
.v8 .l small{font-size:10px;font-weight:600;color:#86868b;letter-spacing:.06em}.v8 .l p{margin:10px 0 0;padding:7px 8px;border-radius:8px;color:#424245}.v8 .l .d{color:#30a46c}.v8 .l .on{background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.08);font-weight:600;color:#1d1d1f}
.v8 .r{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;padding:16px}.v8 b{font-size:30px;letter-spacing:-.04em}.v8 i{color:#86868b;font-size:12px}.v8 span{font-size:15px;color:#424245}
.v8 .mrow{display:flex;align-items:center;gap:12px;margin-top:40px}
/* 9 */.v9{background:#f4f7fb;justify-content:center}.v9 .blob{position:absolute;border-radius:50%;filter:blur(30px)}.v9 .a{width:200px;height:200px;background:#3ccf7c;left:-40px;top:-30px;opacity:.7}
.v9 .b{width:180px;height:180px;background:#27c3c0;right:-30px;top:120px;opacity:.6}.v9 .c{width:220px;height:220px;background:#1a7fe8;left:40px;bottom:-60px;opacity:.6}
.v9 .glass{position:relative;width:100%;margin-bottom:60px;background:rgba(255,255,255,.55);border:1px solid rgba(255,255,255,.8);border-radius:24px;padding:20px;
-webkit-backdrop-filter:blur(18px);backdrop-filter:blur(18px);display:flex;flex-direction:column;align-items:center;gap:6px;box-shadow:0 10px 30px rgba(0,0,0,.08)}
.v9 .row{display:flex;align-items:center;gap:8px;align-self:flex-start;font-size:12px;color:#424245;margin-bottom:10px}.v9 b{font-size:40px;letter-spacing:-.04em}.v9 i{color:#6e6e73}.v9 span{font-size:17px}
/* 10 */.v10 .row{display:flex;justify-content:space-between;align-items:center;width:100%}.v10 .ring{width:70px;height:70px;border-radius:50%;display:grid;place-items:center;align-content:center;
background:conic-gradient(#30a46c 0 82%,#e5e5ea 82%);position:relative}.v10 .ring:before{content:"";position:absolute;inset:6px;background:#fbfbfd;border-radius:50%}
.v10 .ring b,.v10 .ring small{position:relative}.v10 .ring b{font-size:16px}.v10 .ring small{font-size:9px;color:#86868b}
.v10 .w{font-size:40px;letter-spacing:-.04em;margin-top:20px}.v10 .snd{display:flex;gap:5px;margin-top:14px}.v10 .snd span{min-width:30px;height:34px;border-radius:9px;background:#fff;border:1px solid #e5e5ea;display:grid;place-items:center;font-size:15px}
.v10 .snd .bad{border-color:#e5352b;background:#fff1f0;color:#e5352b;font-weight:700}.v10 .snd .gap{min-width:8px;border:0;background:none}
.v10 p{font-size:13px;color:#424245;margin:16px 0 0;background:#fff7e6;border-radius:10px;padding:8px 12px}
"""
html = f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<h1>Lootix English — 10 вариантов экрана урока</h1><p>Выберите номер — сделаю урок в этом стиле. Кнопки во всех вариантах в цветах Печеньки.</p>
<div class="grid">{"".join(f'<div class="cell"><div class="ph">{body}</div><div class="cap"><b><span>{i+1}</span>{name}</b><p>{desc}</p></div></div>' for i,(name,desc,body) in enumerate(V))}</div></body></html>'''
open(os.path.join(HERE, "variants.html"), "w", encoding="utf-8").write(html)
print("ok")
