"""Смешанные варианты: «Облако над Печенькой» + «Типографика» -> design/combo.html / combo.png"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_variants import M, MIC, HERE

W = lambda: '<b class="w">thank you</b>'
V = [
("Облако-заголовок", "Огромное слово в строгом облаке, под облаком Печенька. Транскрипция и перевод — по линейке.", f'''
<div class="c1"><div class="top"><span>01 / 12</span><span>A1 · ПРИВЕТСТВИЯ</span></div>
<div class="cloud"><b>thank<br>you</b><hr><div class="two"><i>[ˈθæŋk juː]</i><span>спасибо</span></div></div>
<div class="mm">{M(68,0,"c1")}</div>{MIC}</div>'''),
("Слово сверху, Печенька говорит", "Типографика сверху, а Печенька внизу подсказывает в облачке.", f'''
<div class="c2"><div class="top"><span>01 / 12</span><span>A1</span></div><b class="w">thank<br>you</b><hr><div class="two"><i>[ˈθæŋk juː]</i><span>спасибо</span></div>
<div class="talk"><div class="bub">Повторите вслух.<br>TH — язык между зубами.</div>{M(58,-3,"c2")}</div>{MIC}</div>'''),
("Контурное облако", "Облако тонкой чёрной линией, как в журнале. Минимум цвета — только Печенька и кнопка.", f'''
<div class="c3"><div class="top"><span>01 / 12</span><span>A1</span></div>
<div class="cloud"><small>НОВОЕ СЛОВО</small><b>thank you</b><div class="two"><i>[ˈθæŋk juː]</i><span>спасибо</span></div></div>
<div class="mm">{M(76,0,"c3")}</div>{MIC}</div>'''),
("Слово на фоне", "Огромное слово светлым фоном на весь экран, поверх — облако с текущим словом над Печенькой.", f'''
<div class="c4"><div class="bg">thank<br>you<br>thank<br>you</div>
<div class="cloud"><b>thank you</b><i>[ˈθæŋk juː] · спасибо</i></div><div class="mm">{M(96,0,"c4")}</div>{MIC}</div>'''),
("Две половины", "Сверху — строгая типографика слова, снизу на сером — Печенька с облаком-заданием.", f'''
<div class="c5"><div class="up"><div class="top"><span>01 / 12</span><span>A1</span></div><b class="w">thank you</b><hr><div class="two"><i>[ˈθæŋk juː]</i><span>спасибо</span></div></div>
<div class="down"><div class="bub">Как это сказать по-английски? Нажмите на микрофон.</div><div class="mrow">{M(64,0,"c5")}{MIC}</div></div></div>'''),
("Облако с номером", "Облако как карточка урока: номер шага крупно, слово, линейка, перевод. Печенька под хвостиком.", f'''
<div class="c6"><div class="cloud"><div class="num">01</div><b>thank you</b><hr><div class="two"><i>[ˈθæŋk juː]</i><span>спасибо</span></div></div>
<div class="mm">{M(80,0,"c6")}</div><div class="prog"><s class="on"></s><s></s><s></s><s></s><s></s><s></s></div>{MIC}</div>'''),
]

CSS = open(os.path.join(HERE, "variants.html"), encoding="utf-8").read().split("<style>")[1].split("</style>")[0]
CSS += """
.grid{grid-template-columns:repeat(3,340px)!important}
.top{display:flex;justify-content:space-between;width:100%;font-size:11px;font-weight:600;color:#86868b;letter-spacing:.06em}
hr{width:100%;border:0;border-top:1.5px solid #1d1d1f;margin:16px 0 10px}
.two{display:flex;justify-content:space-between;width:100%;font-size:15px}.two i{color:#86868b}
.cloud{position:relative;background:#fff;border-radius:26px;box-shadow:0 12px 32px rgba(0,0,0,.09)}
.cloud:after{content:"";position:absolute;left:50%;bottom:-10px;width:22px;height:22px;background:inherit;transform:translateX(-50%) rotate(45deg);border-radius:4px}
.mm{filter:drop-shadow(0 14px 22px rgba(10,132,255,.3))}
/* c1 */.c1 .cloud{width:100%;margin-top:22px;padding:22px 22px 18px}.c1 .cloud b{display:block;font-size:56px;line-height:.95;letter-spacing:-.06em}.c1 .mm{margin-top:18px}
/* c2 */.c2{align-items:flex-start!important;padding:26px!important}.c2 .w{font-size:62px;line-height:.95;letter-spacing:-.06em;margin-top:24px}
.c2 .talk{position:absolute;left:22px;right:22px;bottom:92px;display:flex;align-items:flex-end;gap:10px;justify-content:flex-end}
.c2 .bub{background:#fff;border:1px solid #e5e5ea;border-radius:16px 16px 4px 16px;padding:10px 12px;font-size:12.5px;line-height:1.4;color:#424245;box-shadow:0 6px 16px rgba(0,0,0,.06)}
/* c3 */.c3 .cloud{width:100%;margin-top:26px;padding:24px 20px;box-shadow:none;border:1.5px solid #1d1d1f;text-align:left}
.c3 .cloud:after{border-right:1.5px solid #1d1d1f;border-bottom:1.5px solid #1d1d1f;bottom:-12px;background:#fbfbfd}
.c3 .cloud small{font-size:10px;font-weight:600;letter-spacing:.08em;color:#86868b}.c3 .cloud b{display:block;font-size:46px;letter-spacing:-.05em;margin:8px 0 14px}.c3 .mm{margin-top:28px}
/* c4 */.c4 .bg{position:absolute;inset:-10px -20px;font-size:110px;line-height:.86;font-weight:800;letter-spacing:-.07em;color:#eef0f3}
.c4 .cloud{margin-top:60px;padding:18px 24px;text-align:center}.c4 .cloud b{display:block;font-size:36px;letter-spacing:-.04em}.c4 .cloud i{color:#86868b;font-size:13px}.c4 .mm{margin-top:24px;position:relative}
/* c5 */.c5{padding:0!important}.c5 .up{width:100%;padding:24px 24px 18px}.c5 .w{display:block;font-size:52px;letter-spacing:-.06em;margin-top:30px}
.c5 .down{width:100%;flex:1;background:#f2f3f5;border-top:1px solid #e5e5ea;padding:18px 22px;display:flex;flex-direction:column;align-items:center;gap:12px}
.c5 .bub{position:relative;background:#fff;border-radius:16px;padding:10px 14px;font-size:13px;color:#424245;text-align:center;box-shadow:0 6px 16px rgba(0,0,0,.06)}
.c5 .bub:after{content:"";position:absolute;left:40%;bottom:-7px;width:14px;height:14px;background:#fff;transform:rotate(45deg)}
.c5 .mrow{display:flex;align-items:center;gap:22px}.c5 > .mic{display:none}
/* c6 */.c6 .cloud{width:100%;margin-top:16px;padding:20px 22px 18px}.c6 .num{font-size:12px;font-weight:700;color:#1a7fe8;letter-spacing:.06em}
.c6 .num:before{content:"ШАГ ";color:#86868b}.c6 .cloud b{display:block;font-size:46px;letter-spacing:-.05em;margin-top:6px}.c6 .mm{margin-top:24px}
.c6 .prog{display:flex;gap:5px;margin-top:18px}.c6 .prog s{width:22px;height:4px;border-radius:2px;background:#d2d2d7}.c6 .prog .on{background:#1a7fe8}
"""
html = f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<h1>Облако над Печенькой + Типографика</h1><p>Шесть способов объединить два выбранных стиля. Назовите номер — сделаю урок так.</p>
<div class="grid">{"".join(f'<div class="cell"><div class="ph">{body}</div><div class="cap"><b><span>{i+1}</span>{name}</b><p>{desc}</p></div></div>' for i,(name,desc,body) in enumerate(V))}</div></body></html>'''
open(os.path.join(HERE, "combo.html"), "w", encoding="utf-8").write(html)
print("ok")
