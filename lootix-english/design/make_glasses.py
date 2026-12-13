import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_mascots as MM, glasses as G
def one(size, uid, old=False):
    front = MM.square_glasses() if old else G.GLASSES
    return f'<svg width="{size}" height="{size}" viewBox="-12 -12 144 144"><defs>{G.DEFS}</defs>{MM.body(MM.COOKIE, uid)}{MM.EYES}{front}</svg>'
V = [("Было", one(300, "o", True)), ("Стало: проработанные очки", one(300, "n")), ("Маленький размер, как в панели", one(64, "s"))]
CSS = MM.CSS.replace("repeat(4,280px)", "460px 460px 260px").replace("height:250px", "height:420px").replace("font:800 92px", "font:800 150px")
html = f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<h1>Деловые очки Печеньки</h1><p>Оправа толще сверху, мостик между стёклами, тонированные стёкла с бликами, носоупоры, шарниры и дужки.</p>
<div class="grid">{"".join(f'<div><div class="t"><div class="bg">{"hello " * 8}</div>{s}</div><div class="cap"><b>{n}</b></div></div>' for n,s in V)}</div></body></html>'''
open(os.path.join(MM.HERE, "glasses.html"), "w", encoding="utf-8").write(html)
