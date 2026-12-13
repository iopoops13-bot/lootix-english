import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_mascots as MM
V = [("4 · Печенька в деловых очках", "Сейчас стоит на сайте.", MM.svg(MM.COOKIE, extra_front=MM.square_glasses(), uid="a", size=260)),
     ("Облачко в деловых очках", "Те же очки, тот же фон и глаза — тело в форме облака.", MM.svg(MM.CLOUD, extra_front=MM.square_glasses(), uid="b", size=260))]
CSS = MM.CSS.replace("repeat(4,280px)", "repeat(2,460px)").replace("height:250px", "height:400px").replace("font:800 92px", "font:800 150px")
html = f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<h1>Деловые очки: Печенька и облачко</h1><p>Сравнение двух форм с одинаковыми очками.</p>
<div class="grid">{"".join(f'<div><div class="t"><div class="bg">{"hello " * 8}</div>{s}</div><div class="cap"><b>{n}</b><p>{d}</p></div></div>' for n,d,s in V)}</div></body></html>'''
open(os.path.join(MM.HERE, "compare.html"), "w", encoding="utf-8").write(html)
