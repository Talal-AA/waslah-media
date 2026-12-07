from lib import *

W, H = 1080, 1350
SW, SH = 1080, 1920
FEED = dict(margin=70, top=70, bottom=1280, gap=28)
STORY = dict(margin=70, top=225, bottom=1790, gap=28)
XCFG = dict(margin=60, top=60, bottom=840, gap=28)

def foot(color, n, total=5, counter_color=None):
    cc = counter_color or color
    return f'''<div style="display:flex;justify-content:space-between;align-items:center;margin-top:auto">
{logo(color, 50)}<div class="counter" data-c style="color:{cc};opacity:.75">{n}/{total}</div></div>'''

def rain(color, op, count=26, w=W, h=H, seed=3):
    import random
    rnd = random.Random(seed)
    lines = ''
    for _ in range(count):
        x = rnd.randint(0, w); y = rnd.randint(-100, h); L = rnd.randint(40, 110)
        lines += f'<path d="M{x} {y} l{-L*0.35:.0f} {L}" />'
    return f'<svg data-d style="position:absolute;inset:0;z-index:1" width="{w}" height="{h}"><g stroke="{color}" stroke-width="6" stroke-linecap="round" opacity="{op}" fill="none">{lines}</g></svg>'

AR = ['٠','١','٢','٣','٤','٥','٦','٧','٨','٩']
def ar(n): return ''.join(AR[int(c)] for c in str(n))

# ------------------------------------------------------------------ IG single: receipt
def ig_receipt():
    rows = [('حطب سمر', 'ربطتين'), ('دلة وترمس', 'واحد'), ('شاي مخدّر على الجمر', 'ما يخلص'),
            ('بطانيات', ar(6)), ('كراسي بر', ar(5)), ('واحد ناسي الولاعة', 'دايم')]
    rws = ''.join(f'<div class="row"><span>{a}</span><span class="q">{b}</span></div>' for a, b in rows)
    bars = ''.join(f'<rect x="{x}" y="0" width="{wd}" height="64" fill="#3a0614"/>' for x, wd in
                   zip(range(0, 520, 13), [3,6,2,4,7,2,3,5,2,6,3,2,7,4,2,3,6,2,5,3,2,4,7,3,2,6,3,5,2,4,6,2,3,7,2,4,3,6,2,5]))
    css = '''
.rc{background:#fbf6ec;padding:46px 54px 66px;color:#3a0614;
  -webkit-mask:conic-gradient(from -45deg at bottom,#0000,#000 1deg 89deg,#0000 90deg) 50%/34px 100%;}
.rc .top{display:flex;justify-content:space-between;font-family:ThSans;font-size:26px;color:#88411d;padding-bottom:22px;border-bottom:3px dashed #d8c3a0}
.row{display:flex;justify-content:space-between;align-items:baseline;font-family:Huwiya;font-weight:500;font-size:38px;line-height:1.5;padding:12px 0}
.row .q{font-family:ThSans;font-size:32px;color:#a1314b}
.tot{display:flex;justify-content:space-between;align-items:baseline;border-top:3px dashed #d8c3a0;margin-top:14px;padding-top:24px}
.tot span:first-child{font-family:ThSans;font-size:34px}
.tot span:last-child{font-family:ThSerif;font-weight:900;font-size:46px;color:#6a0825;line-height:1.6}
'''
    body = f'''{rain('#f5efe6', .05, 18)}
<div class="stack" style="inset:80px 80px 70px">
  <div style="display:flex;justify-content:space-between;align-items:center" >
    <div style="display:flex;flex-direction:column;gap:6px" data-c>
      <div class="hs" style="color:{C['gold']};font-size:30px">طلعة الخميس مع الشلة</div>
      <div class="h" style="color:{C['cream']};font-size:100px">فاتورة الكشتة</div>
    </div>
    {fire(200)}
  </div>
  <div class="rc" data-c style="margin-top:34px">
    <div class="top"><span>البر • بعد العصر</span><span>رقم الطلعة {ar(7)}</span></div>
    {rws}
    <div class="tot"><span>المجموع</span><span>ليلة ما تنتسى</span></div>
    <svg width="520" height="64" style="display:block;margin:30px auto 0">{bars}</svg>
  </div>
  <div style="margin-top:auto;display:flex;justify-content:flex-start">{logo(C['cream'], 52)}</div>
</div>'''
    return page(W, H, C['olive'], body, css)

# ------------------------------------------------------------------ IG carousel: أول مطرة
def car1():
    body = f'''{rain('#f8b331', .22, 34)}
<div class="stack" style="inset:80px 80px 70px">
  <div style="display:flex;align-items:center;gap:14px" data-c>{star4(30, C['gold'])}<span class="hs" style="color:{C['gold']};font-size:32px">أول مطرة بالموسم</span></div>
  <div style="display:flex;justify-content:flex-end;margin-top:36px">{cloud(220)}</div>
  <div data-grp style="margin-top:40px"><div class="h" style="color:{C['cream']};font-size:330px;line-height:1.25">مطرت</div>
  <div class="b" style="color:{C['cream']};font-size:46px;margin-top:10px;opacity:.92">وكل لمّة لها خطة.. اسحب وشوف</div></div>
  <div style="display:flex;justify-content:flex-start;margin-top:auto;margin-bottom:10px">{teapot(220)}</div>
  {foot(C['cream'], '١')}
</div>'''
    return page(W, H, C['bur'], body)

def car2():
    streaks = rain('#f5efe6', .35, 22, 520, 640, seed=9).replace('position:absolute;inset:0;z-index:1', 'position:absolute;inset:0')
    css = '''
.win{width:540px;height:640px;margin:0 auto;border-radius:270px 270px 18px 18px;border:24px solid #f5efe6;position:relative;overflow:hidden;
 background:linear-gradient(180deg,#2a0610,#5a0f26)}
.win .v{position:absolute;left:50%;top:0;bottom:0;width:16px;margin-left:-8px;background:#f5efe6}
.win .hz{position:absolute;left:0;right:0;top:46%;height:16px;background:#f5efe6}
.sill{width:640px;height:30px;margin:0 auto;background:#f5efe6;border-radius:10px;box-shadow:0 10px 0 rgba(58,6,20,.18)}
'''
    body = f'''
<div class="stack" style="inset:80px 80px 70px">
  <div style="position:relative" data-a>
    <div class="win">{streaks}<div class="v"></div><div class="hz"></div></div>
    <div class="sill"></div>
    <div style="position:absolute;bottom:4px;left:150px">{mugs(250)}</div>
  </div>
  <div data-grp style="margin-top:50px"><div class="hs" style="color:{C['gold']};font-size:32px">جمعة البنات</div>
  <div class="h" style="color:{C['cream']};font-size:82px;margin-top:8px">«مطرت؟ الكل عندي»</div>
  <div class="b" style="color:{C['cream']};font-size:40px;opacity:.9">شباك، بطانية، وسوالف للفجر</div></div>
  {foot(C['cream'], '٢')}
</div>'''
    return page(W, H, C['rose'], body, css)

def car3():
    body = f'''
<div class="stack" style="inset:80px 80px 70px">
  <div data-grp><div class="hs" style="color:{C['bur']};font-size:32px">صحن الجيران</div>
  <div class="h" style="color:{C['bur']};font-size:84px;margin-top:10px">يروح مليان شوربة<br>ويرجع مليان لقيمات</div></div>
  <div style="display:flex;justify-content:center;align-items:flex-end;margin-top:30px;position:relative" data-a>
    <div style="margin-left:-60px;z-index:2">{plate(300)}</div>
    {pot(470)}
  </div>
  <div class="b" data-c style="color:{C['ink']};font-size:40px;margin-top:40px">عادة الشتاء اللي ما تنكسر</div>
  {foot(C['bur'], '٣')}
</div>'''
    return page(W, H, C['gold'], body, star_color='#6a0825', star_op=.06)

def car4():
    notes = [('مين جايب الفطور؟', '#f8b331', -4), ('أنا الشاي', '#f3c9cf', 3),
             ('أنا الفطاير', '#d9d2a6', -2), ('وأنا أجيب نفسي', '#ffffff', 4)]
    nh = ''.join(f'''<div class="note" style="background:{c};transform:rotate({r}deg)"><div class="pin"></div><span>{t}</span></div>''' for t, c, r in notes)
    css = '''
.notes{display:grid;grid-template-columns:1fr 1fr;gap:44px 48px;padding:20px 40px}
.note{height:250px;display:flex;align-items:center;justify-content:center;text-align:center;padding:30px;position:relative;
 box-shadow:0 14px 22px rgba(58,6,20,.16);font-family:Huwiya;font-weight:700;font-size:44px;line-height:1.5;color:#3a0614}
.pin{position:absolute;top:-14px;left:50%;margin-left:-16px;width:32px;height:32px;border-radius:50%;background:#6a0825;box-shadow:0 4px 0 rgba(0,0,0,.15)}
'''
    body = f'''
<div class="stack" style="inset:80px 80px 70px">
  <div data-grp><div class="hs" style="color:{C['rose']};font-size:32px">فطور الدوام</div>
  <div class="h" style="color:{C['bur']};font-size:78px;margin-top:10px">أول مطرة بالدوام<br>يعني فطور جماعي</div></div>
  <div class="notes" data-a style="margin-top:34px">{nh}</div>
  {foot(C['bur'], '٤')}
</div>'''
    return page(W, H, C['cream'], body, css, star_color='#6a0825', star_op=.05)

def sadu(w, h, t=58):
    tri = f"<svg xmlns='http://www.w3.org/2000/svg' width='58' height='58'><rect width='58' height='58' fill='%236a0825'/><path d='M0 58 L29 14 L58 58Z' fill='%23f8b331'/><path d='M14 58 L29 36 L44 58Z' fill='%23f5efe6'/><path d='M29 4 l5 5 -5 5 -5 -5z' fill='%23f5efe6'/></svg>"
    bg = f'url(&quot;data:image/svg+xml;utf8,{tri}&quot;)'
    s = f'position:absolute;background-image:{bg};background-size:{t}px {t}px;z-index:1'
    return f'''<div data-d style="{s};top:40px;left:40px;right:40px;height:{t}px"></div>
<div data-d style="{s};bottom:40px;left:40px;right:40px;height:{t}px;transform:rotate(180deg)"></div>'''

def car5():
    body = f'''{sadu(W, H)}
<div class="stack" style="inset:150px 100px 140px;align-items:center;text-align:center">
  <div data-a style="margin-top:20px">{mark(C['gold'], 120)}</div>
  <div class="h" data-c style="color:{C['cream']};font-size:92px;margin-top:50px">المطر يجمعنا<br>والتجهيز علينا</div>
  <div data-c style="display:flex;align-items:center;gap:14px;margin-top:40px"><span class="hs" style="color:{C['gold']};font-size:42px">كل مناسبة تبدأ بوصلة</span>{heart(46)}</div>
  <div data-a style="display:flex;gap:34px;align-items:flex-end;margin-top:90px">{cloud(150)}{mugs(150)}{pot(150)}{teapot(150)}</div>
  <div style="margin-top:auto;display:flex;flex-direction:column;align-items:center;gap:40px">{logo(C['cream'], 54)}<div class="counter" data-c style="color:{C['cream']};opacity:.75">٥/٥</div></div>
</div>'''
    return page(W, H, C['brown'], body)

# ------------------------------------------------------------------ Stories: ألبوم الاستراحة
def polaroid(stk, inner_bg, caption, rot, width=800, size=430):
    return f'''<div class="pol" style="width:{width}px;transform:rotate({rot}deg)">
<div class="ph" style="background:{inner_bg};height:{width-56}px">{stk}</div>
<div class="cap">{caption}</div></div>'''

POL_CSS = '''
.pol{background:#fffaf2;padding:28px 28px 0;box-shadow:0 26px 40px rgba(30,4,10,.28);margin:0 auto}
.ph{display:flex;align-items:center;justify-content:center;position:relative;overflow:hidden}
.ph::after{content:"";position:absolute;inset:0;background:radial-gradient(circle at 30% 20%,rgba(255,255,255,.18),transparent 60%)}
.cap{font-family:ThSans;font-weight:700;font-size:40px;color:#3a0614;text-align:center;padding:26px 0 30px;direction:rtl}
'''

def story_frame(bg, n, polar, label, headline, sub, fg, accent, star_color='#ffffff', star_op=.07):
    body = f'''
<div class="stack" style="top:240px;bottom:150px;left:80px;right:80px">
  <div style="display:flex;justify-content:space-between;align-items:center" data-c>
    <span class="hs" style="color:{accent};font-size:32px">{label}</span>
    <span class="counter" style="color:{fg};opacity:.75">{n}/٥</span></div>
  <div data-a style="margin-top:70px">{polar}</div>
  <div data-grp style="margin-top:80px"><div class="h" style="color:{fg};font-size:84px">{headline}</div>
  <div class="b" style="color:{fg};font-size:42px;opacity:.9;margin-top:6px">{sub}</div></div>
  <div style="margin-top:auto">{logo(fg, 50)}</div>
</div>'''
    return page(SW, SH, bg, body, POL_CSS, star_color=star_color, star_op=star_op)

def st1():
    trio = f'''<div style="position:relative;height:720px;width:100%">
<div style="position:absolute;right:20px;top:60px">{polaroid(cards(260), C['gold'], '٩:١٥ م', 9, 430)}</div>
<div style="position:absolute;left:10px;top:120px">{polaroid(corn(260), C['rose'], '١١:٤٠ م', -8, 430)}</div>
<div style="position:absolute;left:50%;margin-left:-225px;top:0">{polaroid(heater(270), C['olive'], '٨:٠٠ م', -1, 450)}</div></div>'''
    body = f'''
<div class="stack" style="top:240px;bottom:150px;left:80px;right:80px">
  <div style="display:flex;justify-content:space-between;align-items:center" data-c>
    <span class="hs" style="color:{C['gold']};font-size:32px">سالفة الخميس</span>
    <span class="counter" style="color:{C['cream']};opacity:.75">١/٥</span></div>
  <div data-grp style="margin-top:40px"><div class="h" style="color:{C['cream']};font-size:120px">ألبوم الاستراحة</div>
  <div class="b" style="color:{C['cream']};font-size:44px;opacity:.9">ثلاث صور تتكرر كل خميس</div></div>
  <div data-a style="margin-top:70px">{trio}</div>
  <div style="margin-top:auto">{logo(C['cream'], 50)}</div>
</div>'''
    return page(SW, SH, C['bur'], body, POL_CSS)

def st2():
    return story_frame(C['olive'], '٢', polaroid(heater(480), '#4f431f', '٨:٠٠ مساءً', -3),
                       'الصورة الأولى', 'أول واحد يوصل<br>يشغّل الدفاية', 'ويقعد جنبها كأنه حاجزها من أمس', C['cream'], C['gold'])

def st3():
    return story_frame(C['gold'], '٣', polaroid(cards(480), '#6a0825', '٩:١٥ مساءً', 3),
                       'الصورة الثانية', 'صكّة بلوت وحدة<br>صارت ثلاث ساعات', 'واللي خسر يسوي الشاي للكل', C['bur'], C['bur'], '#6a0825', .06)

def st4():
    return story_frame(C['rose'], '٤', polaroid(corn(480), '#3a0614', '١١:٤٠ مساءً', -2),
                       'الصورة الثالثة', 'الذرة على الفحم', 'نص ساعة شوي.. ودقيقة أكل', C['cream'], C['gold'])

def st5():
    body = f'''{sadu(SW, SH)}
<div class="stack" style="top:250px;bottom:160px;left:90px;right:90px;align-items:center;text-align:center">
  <div class="counter" data-c style="color:{C['cream']};opacity:.75;align-self:flex-start">٥/٥</div>
  <div data-a style="margin-top:170px">{teapot(500)}</div>
  <div class="h" data-c style="color:{C['cream']};font-size:100px;margin-top:120px">خميسكم الجاي<br>خلّوا تجهيزه علينا</div>
  <div data-c style="display:flex;align-items:center;gap:14px;margin-top:40px"><span class="hs" style="color:{C['gold']};font-size:44px">كل مناسبة تبدأ بوصلة</span>{heart(48)}</div>
  <div style="margin-top:auto">{logo(C['cream'], 56)}</div>
</div>'''
    return page(SW, SH, C['brown'], body)

# ------------------------------------------------------------------ X 16:9: طوابع الشتاء
def x_stamps():
    XW, XH = 1600, 900
    css = '''
.stamp{width:268px;position:relative;padding:22px 22px 0}
.stamp>svg.bgs{position:absolute;inset:0;z-index:0}
.stamp .in,.stamp .nm{position:relative;z-index:1}
.stamp .in{height:224px;display:flex;align-items:center;justify-content:center}
.stamp .nm{font-family:ThSerif;font-weight:900;font-size:42px;line-height:1.6;color:#3a0614;text-align:center;padding:10px 0 22px}
'''
    def scallop(w, h, r=9, s=24):
        import math
        nx = max(2, round(w / s)); ny = max(2, round(h / s))
        sx = w / nx; sy = h / ny
        d = f'M0 0'
        for i in range(nx):
            d += f' L{i*sx + sx/2 - r:.1f} 0 A{r} {r} 0 0 0 {i*sx + sx/2 + r:.1f} 0'
        d += f' L{w} 0'
        for i in range(ny):
            d += f' L{w} {i*sy + sy/2 - r:.1f} A{r} {r} 0 0 0 {w} {i*sy + sy/2 + r:.1f}'
        d += f' L{w} {h}'
        for i in range(nx):
            d += f' L{w - (i*sx + sx/2 - r):.1f} {h} A{r} {r} 0 0 0 {w - (i*sx + sx/2 + r):.1f} {h}'
        d += f' L0 {h}'
        for i in range(ny):
            d += f' L0 {h - (i*sy + sy/2 - r):.1f} A{r} {r} 0 0 0 0 {h - (i*sy + sy/2 + r):.1f}'
        return f'<svg class="bgs" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><path d="{d} Z" fill="#fbf6ec"/></svg>'
    def stamp(stk, bg, nm, rot):
        return f'''<div style="transform:rotate({rot}deg);filter:drop-shadow(0 18px 22px rgba(20,2,8,.35))"><div class="stamp">{scallop(268, 336)}<div class="in" style="background:{bg}">{stk}</div><div class="nm">{nm}</div></div></div>'''
    body = f'''
<div class="stack" style="inset:80px 90px;flex-direction:row;align-items:center;justify-content:space-between">
  <div style="display:flex;flex-direction:column;width:440px;height:100%" >
    <div data-grp style="margin-top:30px"><div class="hs" style="color:{C['gold']};font-size:30px">مجموعة موسم الشتاء</div>
    <div class="h" style="color:{C['cream']};font-size:116px;margin-top:10px">طوابع<br>الشتاء</div>
    <div class="b" style="color:{C['cream']};font-size:34px;opacity:.9;margin-top:6px">ثلاث لمّات ما يكمل<br>الموسم إلا فيها</div></div>
    <div style="margin-top:auto">{logo(C['cream'], 48)}</div>
  </div>
  <div data-a style="display:flex;gap:30px;align-items:center;direction:rtl;margin-right:60px">
    {stamp(tent(190), C['olive'], 'كشتة', -5)}
    {stamp(brazier(190), C['rose'], 'شبّة', 3)}
    {stamp(cloud(190), C['brown'], 'أول مطرة', -3)}
  </div>
</div>'''
    return page(XW, XH, C['bur'], body, css)

# ------------------------------------------------------------------ LinkedIn AR / EN
def li(lang):
    en = lang == 'en'
    chips = (['Coffee & dallah', 'Sweets', 'Dinner', 'Delivery timing', 'Seating', 'Setup', 'Incense', 'Clean-up'] if en else
             ['القهوة والدلة', 'الحلى', 'العشا', 'توقيت التوصيل', 'الجلسة', 'الترتيب', 'البخور', 'التنظيف'])
    chip_html = ''.join(f'<div class="chip">{c}</div>' for c in chips)
    xs = [130 + i * 220 for i in range(4)]
    lines = ''.join(f'<path d="M{x} 0 C{x} 90 460 70 460 170"/>' for x in xs)
    d = 'ltr' if en else 'rtl'
    hf = "font-family:ThSerif;font-weight:900" if not en else "font-family:ThSerif;font-weight:900;line-height:1.25"
    css = f'''
.frame{{direction:{d}}}
.chips{{display:grid;grid-template-columns:repeat(4,1fr);gap:22px 20px}}
.chip{{background:#fff;border:3px solid #e6d6bb;border-radius:999px;padding:18px 10px;text-align:center;font-family:{'ThSans' if en else 'Huwiya'};font-weight:700;font-size:{26 if en else 30}px;color:#3a0614;line-height:1.4}}
.chip:nth-child(3n+1){{border-color:#f8b331}}
.node{{display:flex;align-items:center;gap:22px;background:#6a0825;border-radius:999px;padding:22px 44px 22px 28px;margin:0 auto}}
'''
    label = 'Behind every gathering' if en else 'خلف كل لمّة'
    head = 'One evening.<br>A dozen moving parts.' if en else 'ليلة وحدة..<br>وعشرات التفاصيل'
    sub = ('The host carries all of it, usually alone, usually across several apps and endless calls.' if en else
           'والمضيف شايلها كلها، غالباً لحاله، بين كذا تطبيق وكذا اتصال')
    node = 'One order' if en else 'طلب واحد'
    tail = ('Everything the gathering needs, from trusted vendors,<br>planned and delivered in one place.' if en else 'كل اللي تحتاجه اللمّة، من مزودين موثوقين<br>مجهّز وواصل من مكان واحد')
    body = f'''
<div class="stack" style="inset:90px 80px 70px">
  <div data-grp><div class="hs" style="color:{C['rose']};font-size:30px">{label}</div>
  <div style="{hf};color:{C['bur']};font-size:{74 if en else 90}px;margin-top:{18 if en else 8}px">{head}</div>
  <div class="b" style="color:{C['ink']};font-size:{34 if en else 38}px;margin-top:{26 if en else 10}px;opacity:.85;{'line-height:1.45' if en else ''}">{sub}</div></div>
  <div class="chips" data-c style="margin-top:80px">{chip_html}</div>
  <svg data-d width="920" height="170" style="display:block;margin-top:6px"><g fill="none" stroke="#a1314b" stroke-width="4" stroke-dasharray="2 12" stroke-linecap="round">{lines.replace('M130','M130').replace('M350','M350')}{''.join(f'<path d="M{x} 0 C{x} 90 460 70 460 170"/>' for x in [xs[0]+110, xs[1]+110, xs[2]+110, xs[3]-110][:0])}</g></svg>
  <div class="node" data-c>{mark(C['gold'], 64)}<span style="font-family:{'ThSerif' if en else 'ThSerif'};font-weight:900;font-size:48px;color:{C['cream']};line-height:1.5">{node}</span></div>
  <div class="b" data-c style="color:{C['ink']};font-size:{32 if en else 36}px;text-align:center;margin-top:40px;opacity:.85;{'line-height:1.45' if en else ''}">{tail}</div>
  <div style="margin-top:auto;display:flex;justify-content:{'flex-end' if en else 'flex-start'}">{logo(C['bur'], 50)}</div>
</div>'''
    return page(W, H, C['cream'], body, css, star_color='#6a0825', star_op=.05)

JOBS = [
    ('ig-receipt', ig_receipt, W, H, FEED),
    ('ig-car-1', car1, W, H, FEED), ('ig-car-2', car2, W, H, FEED), ('ig-car-3', car3, W, H, FEED),
    ('ig-car-4', car4, W, H, FEED), ('ig-car-5', car5, W, H, FEED),
    ('story-1', st1, SW, SH, STORY), ('story-2', st2, SW, SH, STORY), ('story-3', st3, SW, SH, STORY),
    ('story-4', st4, SW, SH, STORY), ('story-5', st5, SW, SH, STORY),
    ('x-1', x_stamps, 1600, 900, XCFG),
    ('li-ar', lambda: li('ar'), W, H, FEED), ('li-en', lambda: li('en'), W, H, FEED),
]

if __name__ == '__main__':
    import sys
    only = sys.argv[1:]
    jobs = [(n, f(), w, h, c) for n, f, w, h, c in JOBS if not only or n in only]
    rep = render(jobs, 'out')
    for k, v in rep.items():
        print(k, 'OK' if not v else v)
