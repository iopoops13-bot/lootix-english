"""10 вариантов всего дизайна Lootix English: главная (компьютер) + урок (телефон)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_mascots as MM, glasses as G
P = MM.COOKIE
DEFS = f'''<svg width="0" height="0" style="position:absolute"><defs><clipPath id="kc"><path d="{P}"/></clipPath>
<filter id="kb" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9"/></filter>{G.DEFS}</defs></svg>'''
def M(sz):
    return f'''<svg width="{sz}" height="{sz}" viewBox="-12 -12 144 144" class="mm"><g clip-path="url(#kc)"><rect width="120" height="120" fill="#1a7fe8"/>
<g filter="url(#kb)"><circle cx="22" cy="20" r="46" fill="#3ccf7c"/><circle cx="96" cy="28" r="26" fill="#27c3c0"/><circle cx="58" cy="66" r="30" fill="#20a8d0"/>
<circle cx="108" cy="108" r="40" fill="#0b5fd6"/></g></g>{MM.EYES}{G.GLASSES}</svg>'''
MIC = '<i class="mic"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round"><rect x="9" y="3" width="6" height="12" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg></i>'
WORDS = '<div class="ws"><span>hello</span><span>good morning</span><span>thank you</span><span>please</span></div>'
SIDE = lambda: f'''<div class="sd"><div class="br">{M(18)}<b>Lootix English</b></div><div class="go">▶ Продолжить урок</div>
<div class="sh">ПРОГРЕСС</div><div class="st"><span>Уровень</span><b>A1</b></div><div class="st"><span>Пройдено</span><b>11 / 40</b></div><div class="st"><span>Результат</span><b>86%</b></div>
<div class="sb"><i></i></div><div class="ft">⚙︎</div></div>'''
CARD = lambda: f'''<div class="cd"><small>УРОК 12 ИЗ 100 · A1</small><h3>Погода</h3>{WORDS}<div class="go big">▶ Продолжить урок</div></div>'''
LESSON = lambda bgw="thank you": f'''<div class="bgw">{(bgw+" ")*6}</div><div class="cl"><small>ШАГ 03</small><b>thank you</b><em>[ˈθæŋk juː] · спасибо</em></div><div class="lm">{M(56)}</div><p class="sy">Повторите вслух</p>{MIC}'''

V = [
("Светлый Apple", "Нынешний стиль: боковая панель, белая карточка урока, кнопки в цветах Печеньки.", "v1",
 f'{SIDE()}<div class="mn"><div class="hm">{M(52)}<h2>Английский <em>голосом</em></h2></div>{CARD()}</div>', LESSON()),
("Графит", "Тёмная тема: графитовый фон, светлые надписи, яркие кнопки Печеньки.", "v2",
 f'{SIDE()}<div class="mn"><div class="hm">{M(52)}<h2>Английский <em>голосом</em></h2></div>{CARD()}</div>', LESSON()),
("Шапка-градиент", "Сверху широкая полоса в цветах Печеньки, ниже — белые карточки прогресса.", "v3",
 f'<div class="mn"><div class="band">{M(60)}<div><small>УРОК 12 ИЗ 100</small><h2>Погода</h2><div class="go wb">▶ Продолжить урок</div></div></div><div class="tiles"><div><b>A1</b><span>уровень</span></div><div><b>11</b><span>пройдено</span></div><div><b>86%</b><span>результат</span></div></div></div>', LESSON()),
("Журнал", "Редакционный стиль: тёплая бумага, заголовки с засечками, тонкие линейки, крупные номера.", "v4",
 f'<div class="mn"><div class="mast"><b>LOOTIX ENGLISH</b><span>№ 12 · A1</span></div><div class="ed"><div class="num">12</div><div><h2>Погода</h2><p>sun, rain, snow, wind — шесть слов о том, что за окном.</p><div class="go">Продолжить урок →</div></div>{M(70)}</div></div>', LESSON("rain")),
("Дашборд", "Как деловое приложение: плитки с кольцом прогресса, серией дней и временем занятий.", "v5",
 f'{SIDE()}<div class="mn"><div class="grid4"><div class="ring"><i></i><b>28%</b><span>уровень A1</span></div><div><b>7</b><span>дней подряд</span></div><div><b>46 мин</b><span>за неделю</span></div><div class="nx"><small>ДАЛЕЕ</small><b>Урок 12 · Погода</b><div class="go">▶ Продолжить</div></div></div></div>', LESSON()),
("Один экран", "Без панели: по центру Печенька и одна большая кнопка, настройки — значком сверху.", "v6",
 f'<div class="mn"><div class="tp"><b>Lootix English</b><span>⚙︎</span></div><div class="cen">{M(84)}<small>УРОК 12 · ПОГОДА</small><div class="go big">▶ Продолжить урок</div><div class="pb"><i></i></div></div></div>', LESSON()),
("Стекло", "Размытые пятна цветов Печеньки на фоне, панели из матового стекла.", "v7",
 f'<div class="bl a"></div><div class="bl b"></div><div class="bl c"></div>{SIDE()}<div class="mn"><div class="hm">{M(52)}<h2>Английский голосом</h2></div>{CARD()}</div>', LESSON()),
("Тёмно-синий корпоративный", "Тёмно-синяя панель слева, белая рабочая область — как в деловых сервисах.", "v8",
 f'{SIDE()}<div class="mn"><div class="tb"><b>Главная</b><span>A1 · Начальный</span></div>{CARD()}</div>', LESSON()),
("Тёплый нейтральный", "Мягкий бежевый фон, скруглённые формы, спокойные тени — уютно, но по-взрослому.", "v9",
 f'{SIDE()}<div class="mn"><div class="hm">{M(52)}<h2>С возвращением!</h2></div>{CARD()}</div>', LESSON()),
("Маршрут курса", "Курс как путь: точки уроков на линии, Печенька стоит на текущем уроке.", "v10",
 f'<div class="mn"><div class="tp"><b>Lootix English · A1</b><span>11 / 40</span></div><div class="road"><svg viewBox="0 0 440 150" width="440" height="150"><path d="M10 120 C90 120 90 40 170 40 S260 120 330 110 S420 40 430 40" fill="none" stroke="#d2d2d7" stroke-width="4" stroke-dasharray="2 9" stroke-linecap="round"/><path d="M10 120 C90 120 90 40 170 40 S240 105 262 112" fill="none" stroke="url(#rg)" stroke-width="5" stroke-linecap="round"/><defs><linearGradient id="rg"><stop offset="0" stop-color="#3ccf7c"/><stop offset="1" stop-color="#1a7fe8"/></linearGradient></defs>{"".join(f"<circle cx='{x}' cy='{y}' r='7' fill='{c}'/>" for x,y,c in [(10,120,"#3ccf7c"),(92,84,"#30b8a0"),(170,40,"#27c3c0"),(330,110,"#d2d2d7"),(430,40,"#d2d2d7")])}</svg><div class="pin">{M(54)}</div></div><div class="go big">▶ Урок 12 · Погода</div></div>', LESSON()),
]

CSS = """*{box-sizing:border-box;margin:0}body{background:#e9ebef;font-family:-apple-system,BlinkMacSystemFont,"SF Pro Text",system-ui,sans-serif;color:#1d1d1f;padding:36px}
h1{font-size:32px;letter-spacing:-.03em}h1+p{margin:6px 0 26px;color:#86868b;font-size:15px}
.grid{display:grid;grid-template-columns:repeat(2,700px);gap:30px 34px}
.row{display:flex;gap:16px;align-items:flex-end}.cap{margin-top:12px}.cap b{font-size:16px}.cap b span{display:inline-grid;place-items:center;width:24px;height:24px;border-radius:50%;margin-right:8px;color:#fff;font-size:12px;background:linear-gradient(120deg,#3ccf7c,#27c3c0 38%,#1a7fe8 78%,#0b5fd6)}
.cap p{color:#6e6e73;font-size:13px;margin-top:4px;line-height:1.4}
.desk{position:relative;width:520px;height:330px;border-radius:14px;overflow:hidden;display:flex;background:#fbfbfd;box-shadow:0 1px 2px rgba(0,0,0,.05),0 14px 34px rgba(0,0,0,.13);font-size:11px}
.ph{position:relative;width:164px;height:330px;border-radius:26px;overflow:hidden;background:#fbfbfd;box-shadow:0 1px 2px rgba(0,0,0,.05),0 14px 34px rgba(0,0,0,.13);display:flex;flex-direction:column;align-items:center;padding:30px 12px 0}
.mm{filter:drop-shadow(0 8px 14px rgba(10,132,255,.28));flex:none}
.go{display:inline-flex;align-items:center;justify-content:center;gap:5px;border-radius:9px;padding:7px 10px;font-weight:600;color:#fff;background:linear-gradient(120deg,#3ccf7c 0%,#27c3c0 38%,#20a8d0 58%,#1a7fe8 78%,#0b5fd6);box-shadow:0 5px 12px rgba(26,127,232,.28)}
.go.big{display:flex;width:100%;padding:11px;font-size:13px;border-radius:11px;margin-top:12px}
.sd{width:140px;flex:none;padding:12px 9px;display:flex;flex-direction:column;gap:4px;background:rgba(245,245,247,.9);border-right:1px solid #e5e5ea}
.br{display:flex;align-items:center;gap:6px;margin-bottom:6px}.br b{font-size:11.5px}.sd .go{width:100%;font-size:10px}
.sh{font-size:8.5px;font-weight:600;color:#86868b;letter-spacing:.06em;margin-top:10px}.st{display:flex;justify-content:space-between;padding:3px 2px;color:#424245}.st b{color:#1d1d1f}
.sb{height:4px;border-radius:4px;background:rgba(0,0,0,.07);margin-top:4px}.sb i{display:block;height:100%;width:28%;border-radius:4px;background:linear-gradient(90deg,#3ccf7c,#1a7fe8)}.ft{margin-top:auto;text-align:right;color:#86868b}
.mn{flex:1;padding:18px 22px;display:flex;flex-direction:column;align-items:center;justify-content:center;position:relative}
.hm{display:flex;flex-direction:column;align-items:center;gap:6px;margin-bottom:12px}.hm h2{font-size:22px;letter-spacing:-.03em}.hm h2 em{font-style:normal;background:linear-gradient(90deg,#30a46c,#0a84ff 60%,#5e5ce6);-webkit-background-clip:text;color:transparent}
.cd{width:100%;background:#fff;border:1px solid #e5e5ea;border-radius:14px;padding:12px 14px;box-shadow:0 4px 14px rgba(0,0,0,.05)}.cd small{font-size:8.5px;font-weight:600;color:#86868b;letter-spacing:.06em}.cd h3{font-size:17px;margin:4px 0 6px}
.ws{display:flex;gap:4px;flex-wrap:wrap}.ws span{font-size:9px;background:#f2f3f5;border-radius:99px;padding:3px 7px;color:#424245}
/* урок на телефоне */
.bgw{position:absolute;inset:-4px -10px;font:800 58px/.84 -apple-system,system-ui;letter-spacing:-.075em;color:#eceef2;word-break:break-word}
.cl{position:relative;width:100%;background:#fff;border-radius:16px;padding:10px 10px;text-align:center;box-shadow:0 8px 20px rgba(0,0,0,.08)}
.cl:after{content:"";position:absolute;left:50%;bottom:-6px;width:13px;height:13px;background:inherit;transform:translateX(-50%) rotate(45deg);border-radius:3px}
.cl small{display:block;font-size:7.5px;font-weight:600;color:#86868b;letter-spacing:.06em;text-align:left}.cl b{display:block;font-size:22px;letter-spacing:-.05em;margin-top:2px}.cl em{font-style:normal;font-size:9px;color:#86868b}
.lm{position:relative;margin-top:14px}.sy{position:relative;font-size:10px;color:#424245;margin-top:auto;margin-bottom:8px}
.mic{position:relative;display:grid;place-items:center;width:42px;height:42px;border-radius:50%;margin-bottom:16px;background:linear-gradient(120deg,#3ccf7c 0%,#27c3c0 38%,#20a8d0 58%,#1a7fe8 78%,#0b5fd6);box-shadow:0 6px 14px rgba(26,127,232,.35)}
/* 2 графит */
.v2 .desk,.v2 .ph{background:#16181d;color:#e8eaed}.v2 .sd{background:#1d2026;border-color:#2a2e35}.v2 .st,.v2 .ws span{color:#b4b8bf}.v2 .st b{color:#fff}.v2 .ws span{background:#262a31}
.v2 .cd,.v2 .cl{background:#1f232a;border-color:#2c3038;box-shadow:none}.v2 .bgw{color:#1e2127}.v2 .sy{color:#b4b8bf}.v2 .sb{background:#2a2e35}
/* 3 шапка */
.v3 .mn{justify-content:flex-start;padding:0}.v3 .band{width:100%;display:flex;align-items:center;gap:16px;padding:26px 26px;color:#fff;background:radial-gradient(60% 90% at 10% 0%,rgba(255,255,255,.25),transparent 70%),linear-gradient(120deg,#3ccf7c 0%,#27c3c0 35%,#20a8d0 55%,#1a7fe8 78%,#0b5fd6)}
.v3 .band small{font-size:9px;font-weight:600;letter-spacing:.06em;opacity:.85}.v3 .band h2{font-size:26px;letter-spacing:-.03em;margin:2px 0 8px}.v3 .go.wb{background:#fff;color:#1a7fe8;box-shadow:0 6px 14px rgba(0,0,0,.15)}
.v3 .tiles{display:flex;gap:10px;padding:18px 24px;width:100%}.v3 .tiles div{flex:1;background:#fff;border:1px solid #e5e5ea;border-radius:12px;padding:12px}.v3 .tiles b{display:block;font-size:20px}.v3 .tiles span{color:#86868b}
.v3 .ph .bgw{color:#e6f4f1}
/* 4 журнал */
.v4 .desk,.v4 .ph{background:#f7f3ec}.v4 .mn{justify-content:flex-start;align-items:stretch;padding:20px 28px}.v4 .mast{display:flex;justify-content:space-between;border-bottom:2px solid #1d1d1f;padding-bottom:6px;font-family:Georgia,serif}
.v4 .mast b{letter-spacing:.18em;font-size:12px}.v4 .ed{display:flex;gap:18px;align-items:center;margin-top:28px}.v4 .num{font:700 110px/0.8 Georgia,serif;letter-spacing:-.05em}.v4 h2{font:700 30px Georgia,serif;letter-spacing:-.02em}
.v4 .ed p{font:13px/1.45 Georgia,serif;color:#55524c;margin:6px 0 12px;max-width:200px}.v4 .go{border-radius:0;background:#1d1d1f;box-shadow:none}.v4 .bgw{color:#ece5d8;font-family:Georgia,serif}
.v4 .cl{border-radius:2px;border:1.5px solid #1d1d1f;box-shadow:none;background:#fffdf9}.v4 .cl b{font-family:Georgia,serif;letter-spacing:-.02em}.v4 .cl:after{border-right:1.5px solid #1d1d1f;border-bottom:1.5px solid #1d1d1f;border-radius:0}
/* 5 дашборд */
.v5 .grid4{width:100%;display:grid;grid-template-columns:1fr 1fr;gap:10px}.v5 .grid4>div{background:#fff;border:1px solid #e5e5ea;border-radius:12px;padding:12px;min-height:96px}
.v5 .grid4 b{display:block;font-size:20px;letter-spacing:-.03em}.v5 .grid4 span{color:#86868b}.v5 .ring{position:relative}.v5 .ring i{position:absolute;right:12px;top:12px;width:48px;height:48px;border-radius:50%;background:conic-gradient(#1a7fe8 0 28%,#eef0f3 28%)}
.v5 .ring i:after{content:"";position:absolute;inset:6px;background:#fff;border-radius:50%}.v5 .nx small{font-size:8.5px;color:#86868b;font-weight:600;letter-spacing:.06em}.v5 .nx b{font-size:13px!important;margin:4px 0 8px}
/* 6 один экран */
.v6 .mn{justify-content:flex-start}.v6 .tp{width:100%;display:flex;justify-content:space-between;font-size:12px}.v6 .cen{width:260px;margin-top:30px;display:flex;flex-direction:column;align-items:center;gap:8px}
.v6 .cen small{font-size:9px;font-weight:600;color:#86868b;letter-spacing:.06em}.v6 .pb{width:100%;height:4px;border-radius:4px;background:#e5e5ea;margin-top:8px}.v6 .pb i{display:block;width:28%;height:100%;border-radius:4px;background:linear-gradient(90deg,#3ccf7c,#1a7fe8)}
/* 7 стекло */
.v7 .desk,.v7 .ph{background:#eef3f8}.v7 .bl{position:absolute;border-radius:50%;filter:blur(40px);opacity:.6}.v7 .a{width:260px;height:260px;background:#3ccf7c;left:-60px;top:-80px}.v7 .b{width:240px;height:240px;background:#27c3c0;right:-60px;top:60px}.v7 .c{width:280px;height:280px;background:#1a7fe8;left:180px;bottom:-160px}
.v7 .sd,.v7 .cd{position:relative;background:rgba(255,255,255,.5);border-color:rgba(255,255,255,.8);-webkit-backdrop-filter:blur(16px)}.v7 .ph{background:linear-gradient(160deg,#c6f0dc,#cfeef0 40%,#cfe3fb)}.v7 .bgw{color:rgba(255,255,255,.45)}.v7 .cl{background:rgba(255,255,255,.6);-webkit-backdrop-filter:blur(12px)}
/* 8 тёмно-синий */
.v8 .sd{background:#0f1b33;border:0;color:#cfd8ea}.v8 .sd .st{color:#9fb0cf}.v8 .sd .st b,.v8 .br b{color:#fff}.v8 .sb{background:#22304d}.v8 .mn{justify-content:flex-start;align-items:stretch}
.v8 .tb{display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #e5e5ea;padding-bottom:10px;margin-bottom:20px}.v8 .tb b{font-size:15px}.v8 .tb span{color:#86868b}.v8 .cd{border-radius:8px}.v8 .go{border-radius:6px}
.v8 .ph{background:#f4f6fa}.v8 .cl{border-radius:8px}
/* 9 тёплый */
.v9 .desk,.v9 .ph{background:#f6f1ea}.v9 .sd{background:#efe8de;border-color:#e3d9cc}.v9 .cd{border-color:#eadfd1;border-radius:18px;box-shadow:0 8px 24px rgba(120,90,50,.08)}.v9 .ws span{background:#f3ece2}.v9 .bgw{color:#ede4d8}.v9 .cl{border-radius:20px}
/* 10 маршрут */
.v10 .mn{justify-content:flex-start}.v10 .tp{width:100%;display:flex;justify-content:space-between;font-size:12px}.v10 .road{position:relative;margin:24px 0 6px}.v10 .pin{position:absolute;left:236px;top:58px}
"""
html = f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{DEFS}
<h1>Lootix English — 10 вариантов всего дизайна</h1><p>Слева главная на компьютере, справа урок на телефоне. Печенька в деловых очках во всех вариантах. Назовите номер.</p>
<div class="grid">{"".join(f'<div class="{cls}"><div class="row"><div class="desk">{desk}</div><div class="ph">{ph}</div></div><div class="cap"><b><span>{i+1}</span>{n}</b><p>{d}</p></div></div>' for i,(n,d,cls,desk,ph) in enumerate(V))}</div></body></html>'''
open(os.path.join(MM.HERE, "full.html"), "w", encoding="utf-8").write(html)
print("ok")
