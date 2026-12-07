"""Waslah render library: fonts, palette, vector stickers, logo, checks, renderer."""
import os, re, json, base64
from pathlib import Path

B = Path('/home/claude/build')
C = dict(bur='#6a0825', rose='#a1314b', olive='#675829', brown='#88411d',
         gold='#f8b331', cream='#f5efe6', ink='#3a0614', sand='#efe2cc')

def _font(name, fam, w):
    p = B / 'fonts' / name
    fmt = 'opentype' if name.endswith('otf') else 'woff2'
    return f"@font-face{{font-family:'{fam}';src:url('file://{p}') format('{fmt}');font-weight:{w};}}"

FONTS = ''.join([
    _font('itfHuwiyaArabic_Regular.otf', 'Huwiya', 400),
    _font('itfHuwiyaArabic_Medium.otf', 'Huwiya', 500),
    _font('itfHuwiyaArabic_Bold.otf', 'Huwiya', 700),
    _font('thmanyahseriftext_Regular.woff2', 'ThSerif', 400),
    _font('thmanyahseriftext_Bold.woff2', 'ThSerif', 700),
    _font('thmanyahseriftext_Black.woff2', 'ThSerif', 900),
    _font('thmanyahsans_Bold.woff2', 'ThSans', 700),
])

def logo(color, h=54):
    ic = (B / 'logo/icon.svg').read_text().replace('#6A0825', color)
    wm = (B / 'logo/brand-AR.svg').read_text().replace('#6A0825', color)
    ic = re.sub(r'width="[\d.]+" height="[\d.]+"', f'height="{h}"', ic, count=1)
    wm = re.sub(r'width="[\d.]+" height="[\d.]+"', f'height="{h}"', wm, count=1)
    return f'<div class="logo" data-a>{ic}{wm}</div>'

def mark(color, h=80):
    ic = (B / 'logo/icon.svg').read_text().replace('#6A0825', color)
    return re.sub(r'width="[\d.]+" height="[\d.]+"', f'height="{h}"', ic, count=1)

# ---------- vector stickers (viewBox 0 0 200 200) ----------
_sid = [0]
def sticker(inner, size, r=7, extra_style='', defs='', after=''):
    _sid[0] += 1
    i = _sid[0]
    return f'''<svg class="stk" data-a viewBox="-20 -20 240 240" width="{size}" height="{size}" style="{extra_style}" xmlns="http://www.w3.org/2000/svg">
<defs>{defs}<filter id="dc{i}" x="-25%" y="-25%" width="150%" height="150%" color-interpolation-filters="sRGB">
<feMorphology in="SourceAlpha" operator="dilate" radius="{r}" result="d"/>
<feFlood flood-color="#fffaf2"/><feComposite in2="d" operator="in" result="w"/>
<feGaussianBlur in="d" stdDeviation="5" result="b"/><feOffset in="b" dy="7" result="o"/>
<feFlood flood-color="#3a0614" flood-opacity=".28"/><feComposite in2="o" operator="in" result="s"/>
<feMerge><feMergeNode in="s"/><feMergeNode in="w"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
<g filter="url(#dc{i})">{inner}</g>{after}</svg>'''

def g(id_, a, b, x2='0', y2='1'):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'

def teapot(size):
    d = g('tpb', '#ffc95a', '#e8962a') + g('tpl', '#8a1532', '#5a0620')
    inner = '''
<path d="M150 92 C178 70 188 60 196 50 C190 74 178 96 160 116 Z" fill="url(#tpb)" stroke="#b86a14" stroke-width="2"/>
<path d="M52 92 C20 90 14 128 46 140" fill="none" stroke="#6a0825" stroke-width="10" stroke-linecap="round"/>
<path d="M44 100 C44 72 70 62 100 62 C130 62 156 72 156 100 L162 150 C164 172 136 180 100 180 C64 180 36 172 38 150 Z" fill="url(#tpb)"/>
<path d="M44 112 H156" stroke="#6a0825" stroke-width="7"/><path d="M42 150 H160" stroke="#6a0825" stroke-width="4" opacity=".7"/><g fill="#6a0825"><path d="M70 131 l8 -9 8 9 -8 9z"/><path d="M92 131 l8 -9 8 9 -8 9z"/><path d="M114 131 l8 -9 8 9 -8 9z"/></g>
<path d="M60 70 C66 52 134 52 140 70 Z" fill="url(#tpl)"/>
<rect x="56" y="66" width="88" height="10" rx="5" fill="#6a0825"/>
<circle cx="100" cy="46" r="10" fill="url(#tpl)"/>
<path d="M62 84 C66 78 74 76 80 78" stroke="#fff6dc" stroke-width="5" stroke-linecap="round" fill="none" opacity=".8"/>
<ellipse cx="100" cy="178" rx="56" ry="7" fill="#c9771c"/>'''
    return sticker(inner, size, defs=d)

def steam(x, y, s=1, color='#fffaf2', op=.9):
    return f'''<g transform="translate({x} {y}) scale({s})" fill="none" stroke="{color}" stroke-width="6" stroke-linecap="round" opacity="{op}">
<path d="M0 0 C-10 -14 10 -22 0 -38"/><path d="M22 4 C12 -10 32 -20 22 -36"/></g>'''

def mugs(size):
    d = g('m1', '#fff8ec', '#ead9bf') + g('m2', '#c2405d', '#8f2140') + g('cof', '#7a3a1a', '#4a1e0b')
    inner = f'''
<path d="M120 96 C150 96 150 132 122 132" fill="none" stroke="#8f2140" stroke-width="9"/>
<path d="M70 86 H128 L122 168 C121 178 77 178 76 168 Z" fill="url(#m2)"/>
<ellipse cx="99" cy="86" rx="29" ry="8" fill="#5a0620"/><ellipse cx="99" cy="87" rx="24" ry="5" fill="url(#cof)"/>
<path d="M78 120 H120" stroke="#f8b331" stroke-width="6"/>
<path d="M30 114 C4 114 4 150 30 150" fill="none" stroke="#d9c4a2" stroke-width="9"/>
<path d="M28 104 H84 L80 178 C79 188 37 188 36 178 Z" fill="url(#m1)"/>
<ellipse cx="56" cy="104" rx="28" ry="8" fill="#cdb48e"/><ellipse cx="56" cy="105" rx="23" ry="5" fill="url(#cof)"/>
<path d="M44 140 l6 -10 6 10 -6 10z M60 140 l6 -10 6 10 -6 10z" fill="#a1314b"/>
'''
    return sticker(inner, size, defs=d, after=steam(50, 90, .9, '#fffaf2', .75)+steam(92, 72, .9, '#fffaf2', .75))

def heater(size):
    d = g('hb', '#fff6e6', '#e3cfae') + '<radialGradient id="hg" cx=".5" cy=".55" r=".6"><stop offset="0" stop-color="#ffd36b"/><stop offset=".55" stop-color="#ff8a2a"/><stop offset="1" stop-color="#b8321b"/></radialGradient>'
    inner = '''
<rect x="38" y="40" width="124" height="132" rx="22" fill="url(#hb)"/>
<rect x="54" y="56" width="92" height="88" rx="12" fill="url(#hg)"/>
<g stroke="#8a2a16" stroke-width="5" opacity=".55"><path d="M54 78 H146"/><path d="M54 100 H146"/><path d="M54 122 H146"/></g>
<g stroke="#f5efe6" stroke-width="4" opacity=".9"><path d="M74 56 V144"/><path d="M100 56 V144"/><path d="M126 56 V144"/></g>
<circle cx="64" cy="158" r="7" fill="#6a0825"/><circle cx="86" cy="158" r="7" fill="#a1314b"/>
<rect x="110" y="153" width="38" height="10" rx="5" fill="#cdb48e"/>
<rect x="50" y="170" width="18" height="16" rx="5" fill="#6a0825"/><rect x="132" y="170" width="18" height="16" rx="5" fill="#6a0825"/>
<path d="M50 48 C60 44 80 44 92 46" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".8" fill="none"/>'''
    return sticker(inner, size, defs=d)

def cards(size):
    d = g('cd', '#fffdf8', '#efe3cf')
    def card(rot, sym, col):
        return f'''<g transform="rotate({rot} 100 170)"><rect x="62" y="40" width="76" height="110" rx="10" fill="url(#cd)" stroke="#d8c3a0" stroke-width="2"/>
<text x="74" y="66" font-family="ThSans" font-size="20" fill="{col}">{sym[0]}</text>
<g transform="translate(100 98)">{sym[1].format(col=col)}</g></g>'''
    heart = '<path d="M0 18 C-26 0 -22 -20 -8 -20 C-2 -20 0 -14 0 -12 C0 -14 2 -20 8 -20 C22 -20 26 0 0 18Z" fill="{col}"/>'
    spade = '<path d="M0 -22 C-24 -2 -22 14 -8 14 C-4 14 -2 12 -1 10 L-6 22 H6 L1 10 C2 12 4 14 8 14 C22 14 24 -2 0 -22Z" fill="{col}"/>'
    diam = '<path d="M0 -22 L16 0 L0 22 L-16 0Z" fill="{col}"/>'
    inner = card(-22, ('A', spade), '#3a0614') + card(0, ('K', diam), '#a1314b') + card(22, ('Q', heart), '#6a0825')
    return sticker(inner, size, defs=d)

def corn(size):
    d = g('cn', '#ffd45a', '#f0a321') + '<radialGradient id="emb" cx=".5" cy=".3" r=".8"><stop offset="0" stop-color="#ff9d3b"/><stop offset="1" stop-color="#8a2a16"/></radialGradient>'
    def cob(x, rot):
        k = ''.join(f'<ellipse cx="{x-12+ (c*12)}" cy="{58+r*14}" rx="5.5" ry="6.5" fill="#{"f7b733" if (r+c)%2 else "ffd76a"}" stroke="#d48a1c" stroke-width="1"/>' for r in range(7) for c in range(3))
        return f'''<g transform="rotate({rot} {x} 100)"><path d="M{x} 40 C{x+26} 50 {x+26} 140 {x} 160 C{x-26} 140 {x-26} 50 {x} 40Z" fill="url(#cn)"/>{k}
<path d="M{x-4} 150 C{x-30} 140 {x-34} 110 {x-28} 92 C{x-16} 120 {x-8} 140 {x} 160Z" fill="#7d8a3a"/>
<path d="M{x+4} 150 C{x+30} 140 {x+34} 110 {x+28} 92 C{x+16} 120 {x+8} 140 {x} 160Z" fill="#675829"/></g>'''
    inner = f'''<rect x="18" y="150" width="164" height="30" rx="10" fill="url(#emb)"/>
<g fill="#ffcf6b" opacity=".9"><circle cx="40" cy="160" r="4"/><circle cx="90" cy="168" r="3"/><circle cx="150" cy="158" r="4"/><circle cx="120" cy="172" r="3"/></g>
{cob(74, -18)}{cob(126, 16)}
<g stroke="#3a0614" stroke-width="6" stroke-linecap="round"><path d="M14 150 H186"/></g>'''
    return sticker(inner, size, defs=d)

def fire(size):
    d = g('fl1', '#ffd36b', '#ff7a2a') + g('fl2', '#ff9a3c', '#c2263f')
    inner = '''<path d="M100 26 C128 62 150 80 146 118 C143 148 124 166 100 166 C76 166 56 148 54 120 C52 92 72 84 76 60 C88 74 90 86 96 92 C100 70 96 48 100 26Z" fill="url(#fl2)"/>
<path d="M102 70 C120 96 132 108 128 132 C125 152 114 160 100 160 C86 160 74 150 74 132 C74 114 88 108 92 92 C98 104 100 110 104 112 C106 98 102 84 102 70Z" fill="url(#fl1)"/>
<g transform="rotate(-16 100 170)"><rect x="30" y="156" width="140" height="24" rx="12" fill="#88411d"/><circle cx="160" cy="168" r="9" fill="#c98a5a"/></g>
<g transform="rotate(16 100 170)"><rect x="30" y="156" width="140" height="24" rx="12" fill="#6b3115"/><circle cx="40" cy="168" r="9" fill="#b07548"/></g>'''
    return sticker(inner, size, defs=d)

def pot(size):
    d = g('pt', '#b43a56', '#6a0825') + g('lq', '#ffcf5a', '#e8962a')
    inner = f'''
<path d="M26 92 H174 L164 160 C162 176 140 182 100 182 C60 182 38 176 36 160 Z" fill="url(#pt)"/>
<rect x="10" y="98" width="26" height="14" rx="7" fill="#5a0620"/><rect x="164" y="98" width="26" height="14" rx="7" fill="#5a0620"/>
<path d="M44 124 H156" stroke="#f8b331" stroke-width="7"/><path d="M48 140 H152" stroke="#f8b331" stroke-width="3" opacity=".7"/>
<path d="M30 92 C40 62 160 62 170 92 Z" fill="#8f2140"/>
<rect x="26" y="88" width="148" height="10" rx="5" fill="#5a0620"/>
<rect x="88" y="52" width="24" height="14" rx="7" fill="#f8b331"/>
<path d="M50 80 C62 70 80 68 92 68" stroke="#ffd9e0" stroke-width="5" stroke-linecap="round" opacity=".6" fill="none"/>
'''
    return sticker(inner, size, defs=d, after=steam(86, 44, 1, '#fffaf2', .8))

def plate(size):
    d = g('lq2', '#ffd66b', '#e0891f')
    balls = ''.join(f'<circle cx="{x}" cy="{y}" r="17" fill="url(#lq2)"/><path d="M{x-8} {y-6} q6 -6 12 -2" stroke="#fff3c4" stroke-width="3" fill="none" stroke-linecap="round"/>' for x, y in [(72,104),(104,96),(136,104),(88,124),(120,124),(104,112)])
    inner = f'''<ellipse cx="104" cy="128" rx="88" ry="40" fill="#fffaf2" stroke="#e3cfae" stroke-width="3"/>
<ellipse cx="104" cy="124" rx="64" ry="26" fill="#f1e4cd"/>{balls}
<path d="M70 100 C90 90 120 88 138 96" stroke="#6a0825" stroke-width="4" fill="none" stroke-linecap="round" opacity=".7"/>'''
    return sticker(inner, size, defs=d)

def cloud(size):
    d = g('cl', '#fffaf2', '#e6d8c2')
    drops = ''.join(f'<path d="M{x} {y} c0 0 -9 12 -9 18 a9 9 0 0 0 18 0 c0 -6 -9 -18 -9 -18z" fill="#a1314b"/>' for x, y in [(66,132),(100,146),(134,132)])
    inner = f'''<path d="M50 120 C20 120 18 82 46 78 C48 50 84 40 100 60 C112 38 152 44 152 74 C182 74 186 120 154 120 Z" fill="url(#cl)"/>{drops}'''
    return sticker(inner, size, defs=d)

def tent(size):
    inner = '''<path d="M100 30 L182 170 H18 Z" fill="#a1314b"/><path d="M100 30 L182 170 H130 Z" fill="#6a0825"/>
<path d="M100 74 L136 170 H64 Z" fill="#3a0614"/><path d="M100 74 L118 170 H100 Z" fill="#f8b331" opacity=".9"/>
<path d="M100 30 L96 14" stroke="#3a0614" stroke-width="5" stroke-linecap="round"/><path d="M96 14 l18 6 -16 6z" fill="#f8b331"/>
<g fill="#f5efe6" opacity=".9"><path d="M40 150 l8 -8 8 8 -8 8z"/><path d="M60 150 l8 -8 8 8 -8 8z"/><path d="M144 150 l8 -8 8 8 -8 8z"/></g>'''
    return sticker(inner, size)

def brazier(size):
    d = '<radialGradient id="cl2" cx=".5" cy=".3" r=".7"><stop offset="0" stop-color="#ffcf6b"/><stop offset=".6" stop-color="#ff7a2a"/><stop offset="1" stop-color="#9a2414"/></radialGradient>' + g('bz', '#a65428', '#5e2810')
    inner = '''<ellipse cx="100" cy="92" rx="76" ry="22" fill="url(#cl2)"/>
<g fill="#3a0614" opacity=".55"><circle cx="70" cy="90" r="9"/><circle cx="104" cy="84" r="10"/><circle cx="134" cy="94" r="8"/><circle cx="90" cy="100" r="7"/></g>
<path d="M24 92 C28 132 60 150 100 150 C140 150 172 132 176 92 C160 110 130 116 100 116 C70 116 40 110 24 92Z" fill="url(#bz)"/>
<path d="M44 118 H156" stroke="#f8b331" stroke-width="5" opacity=".8"/>
<path d="M70 148 L60 182 M130 148 L140 182 M100 150 V184" stroke="#5e2810" stroke-width="9" stroke-linecap="round"/>
<path d="M98 70 C110 52 92 44 104 26" stroke="#f5efe6" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>'''
    return sticker(inner, size, defs=d)

def heart(size, color='#f8b331'):
    return f'<svg data-a width="{size}" height="{size}" viewBox="0 0 40 40" style="vertical-align:middle"><path d="M20 34 C4 24 2 12 10 7 C15 4 19 7 20 10 C21 7 25 4 30 7 C38 12 36 24 20 34Z" fill="{color}"/></svg>'

def star4(size, color, op=1, style=''):
    return f'<svg data-d width="{size}" height="{size}" viewBox="0 0 40 40" style="{style}"><path d="M20 0 C22 14 26 18 40 20 C26 22 22 26 20 40 C18 26 14 22 0 20 C14 18 18 14 20 0Z" fill="{color}" opacity="{op}"/></svg>'

def bg_layers(star_color='#ffffff', star_op=.07):
    star = f"<svg xmlns='http://www.w3.org/2000/svg' width='120' height='120'><path d='M60 44 C61 54 66 59 76 60 C66 61 61 66 60 76 C59 66 54 61 44 60 C54 59 59 54 60 44Z' fill='{star_color}' fill-opacity='{star_op}'/><path d='M0 -16 C1 -6 6 -1 16 0 C6 1 1 6 0 16 C-1 6 -6 1 -16 0 C-6 -1 -1 -6 0 -16Z' transform='translate(0 0)' fill='{star_color}' fill-opacity='{star_op}'/><path d='M120 104 C121 114 126 119 136 120 C126 121 121 126 120 136 C119 126 114 121 104 120 C114 119 119 114 120 104Z' fill='{star_color}' fill-opacity='{star_op}'/></svg>"
    grain = "<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .55 0'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>"
    s = base64.b64encode(star.encode()).decode()
    return f'''<div class="pat" style="background-image:url(data:image/svg+xml;base64,{s})"></div>
<div class="grain" style="background-image:url(&quot;data:image/svg+xml;utf8,{grain}&quot;)"></div>'''

BASE_CSS = '''
*{margin:0;padding:0;box-sizing:border-box}
html,body{background:#000}
.frame{position:relative;overflow:hidden;direction:rtl;font-family:Huwiya;-webkit-font-smoothing:antialiased}
.pat{position:absolute;inset:0;background-size:120px 120px;pointer-events:none}
.grain{position:absolute;inset:0;opacity:.10;mix-blend-mode:multiply;pointer-events:none;background-size:300px 300px}
.stack{position:absolute;display:flex;flex-direction:column;z-index:2}
.h{font-family:ThSerif;font-weight:900;line-height:1.6}
.hs{font-family:ThSans;font-weight:700}
.b{font-family:Huwiya;font-weight:500;line-height:1.6}
.logo{display:flex;align-items:center;gap:12px;direction:rtl}
.logo svg{display:block}
.counter{font-family:ThSans;font-weight:700;font-size:26px;letter-spacing:1px}
.stk{display:block;overflow:visible}
'''

def page(w, h, bg, body, css='', star_color='#ffffff', star_op=.07, grain=True):
    layers = bg_layers(star_color, star_op) if grain else ''
    return f'''<!doctype html><html lang="ar"><head><meta charset="utf-8"><style>{FONTS}{BASE_CSS}{css}
.frame{{width:{w}px;height:{h}px;background:{bg}}}</style></head>
<body><div class="frame" id="F">{layers}{body}</div></body></html>'''

CHECK_JS = '''
(cfg) => {
  const F = document.getElementById('F').getBoundingClientRect();
  const els = [...document.querySelectorAll('[data-c],[data-a],[data-grp]')].filter(e => !e.closest('[data-skip]'));
  const top = els.filter(e => !els.some(o => o !== e && o.contains(e)));
  const R = top.map(e => ({e, r: e.getBoundingClientRect(), t: e.hasAttribute('data-c')||e.hasAttribute('data-grp')}));
  const issues = [];
  const name = e => (e.className && e.className.baseVal !== undefined ? e.className.baseVal : e.className) + ':' + (e.textContent||'').trim().slice(0,24);
  for (const a of R) {
    const m = cfg.margin;
    if (a.r.left < F.left + m - 1 || a.r.right > F.right - m + 1 || a.r.top < F.top + cfg.top - 1 || a.r.bottom > F.top + cfg.bottom + 1)
      issues.push('OUT ' + name(a.e) + ' ' + JSON.stringify([a.r.left|0,a.r.top|0,a.r.right|0,a.r.bottom|0]));
  }
  for (let i=0;i<R.length;i++) for (let j=i+1;j<R.length;j++) {
    const a=R[i], b=R[j];
    if (!a.t && !b.t) continue;
    if (a.e.hasAttribute('data-ok') && b.e.hasAttribute('data-ok')) continue;
    const dx = Math.max(0, Math.max(a.r.left,b.r.left) - Math.min(a.r.right,b.r.right));
    const dy = Math.max(0, Math.max(a.r.top,b.r.top) - Math.min(a.r.bottom,b.r.bottom));
    const gap = Math.max(dx, dy);
    if (gap < cfg.gap) issues.push('GAP ' + gap.toFixed(0) + ' ' + name(a.e) + ' | ' + name(b.e));
  }
  return issues;
}
'''

def render(jobs, outdir):
    """jobs: list of (name, html, w, h, check_cfg)"""
    from playwright.sync_api import sync_playwright
    os.makedirs(outdir, exist_ok=True)
    report = {}
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--font-render-hinting=none'])
        for name, html, w, h, cfg in jobs:
            hp = (Path(outdir) / f'{name}.html').resolve()
            hp.write_text(html)
            pg = br.new_page(viewport={'width': w, 'height': h}, device_scale_factor=2)
            pg.goto(f'file://{hp}')
            pg.evaluate('document.fonts.ready')
            pg.wait_for_timeout(400)
            issues = pg.evaluate(CHECK_JS, cfg)
            pg.locator('#F').screenshot(path=str(Path(outdir) / f'{name}.png'))
            report[name] = issues
            pg.close()
        br.close()
    return report
