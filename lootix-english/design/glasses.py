"""Проработанные деловые очки Печеньки (координаты в системе маскота 0..120)."""
L = "M28 40h20a9 9 0 0 1 9 9v14a9 9 0 0 1-9 9h-20a9 9 0 0 1-9-9v-14a9 9 0 0 1 9-9z"
R = "M72 40h20a9 9 0 0 1 9 9v14a9 9 0 0 1-9 9h-20a9 9 0 0 1-9-9v-14a9 9 0 0 1 9-9z"
DEFS = f'''<linearGradient id="gl-tint" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".34"/>
<stop offset=".55" stop-color="#dff1ff" stop-opacity=".12"/><stop offset="1" stop-color="#9fd3ff" stop-opacity=".22"/></linearGradient>
<linearGradient id="gl-rim" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b2f36"/><stop offset="1" stop-color="#0d0f13"/></linearGradient>
<clipPath id="gl-cl"><path d="{L}"/></clipPath><clipPath id="gl-cr"><path d="{R}"/></clipPath>'''
def lens(path, clip):
    return f'''<path d="{path}" fill="url(#gl-tint)"/>
<g clip-path="url({clip})" stroke="#fff" stroke-linecap="round"><path d="M{'14 70 L44 34' if 'cl' in clip else '58 70 L88 34'}" stroke-width="5" opacity=".38"/>
<path d="M{'24 74 L50 42' if 'cl' in clip else '68 74 L94 42'}" stroke-width="1.6" opacity=".45"/></g>
<path d="{path}" fill="none" stroke="url(#gl-rim)" stroke-width="2.6"/>'''
GLASSES = f'''<g class="glasses">
{lens(L, "#gl-cl")}{lens(R, "#gl-cr")}
<path d="M21 45 Q22 40 28 40 H48 Q55 40 56.5 45 M63.5 45 Q65 40 72 40 H92 Q98 40 99 45" fill="none" stroke="#0d0f13" stroke-width="4.4" stroke-linecap="round"/>
<path d="M57 47 Q60 43.5 63 47" fill="none" stroke="#0d0f13" stroke-width="3" stroke-linecap="round"/>
<ellipse cx="55.2" cy="64" rx="1.6" ry="2.6" fill="rgba(255,255,255,.7)" stroke="rgba(13,15,19,.35)" stroke-width=".6"/>
<ellipse cx="64.8" cy="64" rx="1.6" ry="2.6" fill="rgba(255,255,255,.7)" stroke="rgba(13,15,19,.35)" stroke-width=".6"/>
<rect x="16.5" y="43" width="4" height="5" rx="1.2" fill="#0d0f13"/><rect x="99.5" y="43" width="4" height="5" rx="1.2" fill="#0d0f13"/>
<path d="M17 45.5 Q11 44 6 41.5 M103 45.5 Q109 44 114 41.5" fill="none" stroke="#0d0f13" stroke-width="2.6" stroke-linecap="round"/>
<circle cx="25" cy="44.5" r=".9" fill="#c9ced6"/><circle cx="95" cy="44.5" r=".9" fill="#c9ced6"/>
</g>'''
