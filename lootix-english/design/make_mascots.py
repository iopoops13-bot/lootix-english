"""Варианты Печеньки для Lootix English: тот же фон-градиент и те же глаза-палочки, разные формы и очки."""
import math, os
HERE = os.path.dirname(os.path.abspath(__file__))
COOKIE = open(os.path.join(HERE, "..", "site", "mascot", "cookie-path.txt")).read().strip()

def squircle(r=56, n=4.2, cx=60, cy=60):
    pts = []
    for i in range(120):
        t = i / 120 * 2 * math.pi
        c, s = math.cos(t), math.sin(t)
        x = cx + r * (abs(c) ** (2 / n)) * (1 if c >= 0 else -1)
        y = cy + r * (abs(s) ** (2 / n)) * (1 if s >= 0 else -1)
        pts.append(f"{x:.1f} {y:.1f}")
    return "M" + "L".join(pts) + "Z"

def soft_cookie(waves=8, amp=4.5, r=52):
    pts = []
    for i in range(240):
        t = i / 240 * 2 * math.pi
        rr = r + amp * math.cos(waves * t)
        pts.append(f"{60 + rr * math.cos(t):.1f} {60 + rr * math.sin(t):.1f}")
    return "M" + "L".join(pts) + "Z"

CLOUD = "M30 98 C12 98 6 82 12 70 C4 60 10 42 26 42 C28 24 48 16 62 26 C72 12 98 16 100 38 C116 42 118 64 108 74 C116 88 104 102 90 98 Z"

def body(shape, uid):
    return f'''<defs><clipPath id="c{uid}"><path d="{shape}"/></clipPath><filter id="b{uid}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9"/></filter>
<filter id="s{uid}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.2"/></filter></defs>
<g clip-path="url(#c{uid})"><rect width="120" height="120" fill="#1a7fe8"/><g filter="url(#b{uid})"><circle cx="22" cy="20" r="46" fill="#3ccf7c"/>
<circle cx="96" cy="28" r="26" fill="#27c3c0"/><circle cx="58" cy="66" r="30" fill="#20a8d0"/><circle cx="108" cy="108" r="40" fill="#0b5fd6"/><circle cx="10" cy="110" r="26" fill="#2bbfae"/></g>
<path d="M20 38q-3-13 8-21" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".8" filter="url(#s{uid})"/>
<circle cx="92" cy="22" r="6" fill="#fff" opacity=".6" filter="url(#s{uid})"/></g>'''

EYES = '<rect x="31" y="32" width="20" height="50" rx="10" fill="#fff"/><rect x="69" y="32" width="20" height="50" rx="10" fill="#fff"/>'

def round_glasses(dark="#1d1d1f", w=3):
    return f'''<g><circle cx="41" cy="57" r="18" fill="rgba(255,255,255,.16)" stroke="{dark}" stroke-width="{w}"/>
<circle cx="79" cy="57" r="18" fill="rgba(255,255,255,.16)" stroke="{dark}" stroke-width="{w}"/>
<path d="M61 54q-1-5 -0 0M58 52q2-4 4 0" fill="none" stroke="{dark}" stroke-width="{w}" stroke-linecap="round"/>
<path d="M23 54 L9 50 M97 54 L111 50" stroke="{dark}" stroke-width="{w}" stroke-linecap="round"/>
<path d="M28 47q5-8 14-9 M66 47q5-8 14-9" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" opacity=".85"/></g>'''

def square_glasses(dark="#1d1d1f"):
    return f'''<g><rect x="20" y="40" width="42" height="34" rx="10" fill="rgba(255,255,255,.16)" stroke="{dark}" stroke-width="3"/>
<rect x="58" y="40" width="42" height="34" rx="10" fill="rgba(255,255,255,.16)" stroke="{dark}" stroke-width="3"/>
<path d="M20 50 L8 46 M100 50 L112 46" stroke="{dark}" stroke-width="3" stroke-linecap="round"/>
<path d="M27 47l9-0 M65 47l9 0" stroke="#fff" stroke-width="2.4" stroke-linecap="round" opacity=".85"/></g>'''

def clear_glasses():
    return '''<g><circle cx="41" cy="57" r="18" fill="rgba(255,255,255,.22)" stroke="rgba(255,255,255,.9)" stroke-width="2.4"/>
<circle cx="79" cy="57" r="18" fill="rgba(255,255,255,.22)" stroke="rgba(255,255,255,.9)" stroke-width="2.4"/>
<path d="M58 52q2-4 4 0" fill="none" stroke="rgba(255,255,255,.9)" stroke-width="2.4" stroke-linecap="round"/>
<path d="M23 54 L9 50 M97 54 L111 50" stroke="rgba(255,255,255,.9)" stroke-width="2.4" stroke-linecap="round"/>
<path d="M28 47q5-8 14-9 M66 47q5-8 14-9" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/></g>'''

def half_glasses():
    return '''<g><path d="M22 58 h38 v6 a15 15 0 0 1 -15 15 h-8 a15 15 0 0 1 -15 -15 z" fill="rgba(255,255,255,.18)" stroke="#1d1d1f" stroke-width="3" stroke-linejoin="round"/>
<path d="M60 58 h38 v6 a15 15 0 0 1 -15 15 h-8 a15 15 0 0 1 -15 -15 z" fill="rgba(255,255,255,.18)" stroke="#1d1d1f" stroke-width="3" stroke-linejoin="round"/>
<path d="M22 60 L9 55 M98 60 L111 55" stroke="#1d1d1f" stroke-width="3" stroke-linecap="round"/></g>'''

def headset():
    return '''<g fill="none" stroke="#1d1d1f" stroke-width="4" stroke-linecap="round"><path d="M14 58 C14 16 106 16 106 58"/></g>
<rect x="4" y="50" width="16" height="26" rx="7" fill="#1d1d1f"/><rect x="100" y="50" width="16" height="26" rx="7" fill="#1d1d1f"/>
<path d="M12 74 C14 96 36 100 52 98" fill="none" stroke="#1d1d1f" stroke-width="3" stroke-linecap="round"/><rect x="50" y="94" width="12" height="8" rx="4" fill="#1d1d1f"/>'''

def bow():
    return '''<g transform="translate(60 104)"><path d="M0 0 L-16 -9 Q-20 0 -16 9 Z M0 0 L16 -9 Q20 0 16 9 Z" fill="#1d1d1f"/><rect x="-4" y="-5" width="8" height="10" rx="3" fill="#1d1d1f"/></g>'''

def monocle():
    return '''<circle cx="79" cy="57" r="20" fill="rgba(255,255,255,.18)" stroke="#c9a227" stroke-width="3"/>
<path d="M66 47q5-8 14-9" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/>
<path d="M92 72 C100 90 98 104 88 116" fill="none" stroke="#c9a227" stroke-width="1.6"/>'''

def svg(shape, extra_back="", extra_front="", uid="x", size=150, vb="-12 -12 144 144"):
    return f'<svg width="{size}" height="{size}" viewBox="{vb}">{body(shape, uid)}{extra_back}{EYES}{extra_front}</svg>'

V = [
 ("Классика", "Нынешняя Печенька — для сравнения.", svg(COOKIE, uid="1")),
 ("Прозрачные круглые очки", "Тонкая тёмная оправа, стёкла почти прозрачные, с бликом. Глаза видны сквозь стёкла.", svg(COOKIE, extra_front=round_glasses(), uid="2")),
 ("Стеклянные очки", "Оправа тоже прозрачная, белая — очки будто из стекла, очень лёгкие.", svg(COOKIE, extra_front=clear_glasses(), uid="3")),
 ("Деловые прямоугольные очки", "Строгая оправа со скруглёнными углами — как у преподавателя.", svg(COOKIE, extra_front=square_glasses(), uid="4")),
 ("Очки-половинки", "Как у профессора: стёкла только снизу, Печенька смотрит поверх.", svg(COOKIE, extra_front=half_glasses(), uid="5")),
 ("Гарнитура", "Наушники с микрофоном — репетитор на связи. Подходит голосовому режиму.", svg(COOKIE, extra_front=headset(), uid="6")),
 ("Очки и бабочка", "Круглые очки и галстук-бабочка — английский стиль.", svg(COOKIE, extra_front=round_glasses() + bow(), uid="7")),
 ("Монокль", "Один золотой монокль с цепочкой — по-британски и с юмором.", svg(COOKIE, extra_front=monocle(), uid="8")),
 ("Мягкая Печенька в очках", "Форма с 8 мягкими волнами вместо 10 и прозрачные очки.", svg(soft_cookie(), extra_front=round_glasses(), uid="9")),
 ("Сквиркл в очках", "Скруглённый квадрат, как иконка приложения, в прозрачных очках.", svg(squircle(), extra_front=round_glasses(), uid="10")),
 ("Облачко", "Тело в форме облака — перекликается с облаком на экране урока.", svg(CLOUD, uid="11")),
 ("Облачко в очках", "Облако и прозрачные круглые очки.", svg(CLOUD, extra_front=round_glasses(), uid="12")),
]
CSS = """*{box-sizing:border-box}body{margin:0;background:#eef0f4;font-family:-apple-system,BlinkMacSystemFont,"SF Pro Text",system-ui,sans-serif;color:#1d1d1f;padding:34px}
h1{margin:0 0 4px;font-size:30px;letter-spacing:-.03em}h1+p{margin:0 0 26px;color:#86868b;font-size:15px}
.grid{display:grid;grid-template-columns:repeat(4,280px);gap:22px}
.t{position:relative;height:250px;border-radius:24px;background:#fbfbfd;overflow:hidden;display:grid;place-items:center;box-shadow:0 1px 2px rgba(0,0,0,.05),0 12px 30px rgba(0,0,0,.1)}
.t .bg{position:absolute;inset:-6px -14px;font:800 92px/.84 -apple-system,system-ui;letter-spacing:-.075em;color:#eceef2;word-break:break-word}
.t svg{position:relative;filter:drop-shadow(0 14px 22px rgba(10,132,255,.3))}
.cap{margin-top:10px}.cap b{font-size:15px}.cap b span{display:inline-grid;place-items:center;width:22px;height:22px;border-radius:50%;margin-right:7px;color:#fff;font-size:11px;
background:linear-gradient(120deg,#3ccf7c,#27c3c0 38%,#1a7fe8 78%,#0b5fd6)}.cap p{margin:4px 0 0;color:#6e6e73;font-size:12.5px;line-height:1.4}"""
html = f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<h1>Новые варианты Печеньки</h1><p>Тот же фон-градиент и те же глаза-палочки. Фон — как на экране урока «Слово на фоне». Назовите номер.</p>
<div class="grid">{"".join(f'<div><div class="t"><div class="bg">{"hello " * 8}</div>{s}</div><div class="cap"><b><span>{i+1}</span>{n}</b><p>{d}</p></div></div>' for i,(n,d,s) in enumerate(V))}</div></body></html>'''
open(os.path.join(HERE, "mascots.html"), "w", encoding="utf-8").write(html)
print("ok")
