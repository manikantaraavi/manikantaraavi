"""Draws art/pass/desk.svg, a pixel-art night desk. Run: python scripts/pass/desk.py"""
import random, pathlib
W, H = 272, 104
C = dict(o='#ff7a3d', d='#c9491d', m='#7fe8bf', g='#35e39a', c='#fff1cc', p='#a58bff', n='#0a1424', k='#05090f', w='#dfe7ee', s='#8b98a8', t='#4b5868', b='#2b3645', r='#e2413a', y='#ffd27a', e='#6b3f26', f='#8a5533', h='#a86a40')
out = []; css = []
def R(x, y, w, h, f, extra=''): out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{C.get(f, f)}"{extra}/>')
def G(cls='', at=None): out.append('<g' + (f' class="{cls}"' if cls else '') + (f' transform="translate({at[0]} {at[1]})"' if at else '') + '>')
def E(): out.append('</g>')
def sprite(rows, x, y, u=1):
    for j, row in enumerate(rows):
        i = 0
        while i < len(row):
            n = i
            while n < len(row) and row[n] == row[i]: n += 1
            if row[i] != '.': R(x + i*u, y + j*u, (n-i)*u, u, row[i])
            i = n
def T(x, y, s, f='c', size=5, extra=''): out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{C.get(f, f)}"{extra}>{s}</text>')
rnd = random.Random(7)

# Wall and floor
R(0, 0, W, H, '#101d31')
for y in range(0, 84, 12): R(0, y, W, 1, '#0d1829')
R(0, 84, W, 20, '#2a1c1a'); R(0, 84, W, 1, '#4a3027')
for x in range(10, W, 34): R(x, 89, 20, 1, '#3a2621'); R(x - 8, 96, 26, 1, '#3a2621')

# Window: the Himalayas at night, and a rider
R(8, 8, 92, 60, 'e'); R(10, 10, 88, 56, '#0a1230'); R(10, 34, 88, 12, '#1a2150'); R(10, 42, 88, 8, '#3b2a5c')
for i in range(34):
    x, y = rnd.randrange(12, 96), rnd.randrange(12, 36); R(x, y, 1, 1, 'c', f' class="tw" style="animation-delay:-{rnd.random()*4:.1f}s"' if i % 2 else ' opacity=".6"')
sprite(['..ccc..', '.ccccc.', 'ccccc..', 'cccc...', 'ccccc..', '.ccccc.', '..ccc..'], 80, 14)
def ridge(points, f, snow=None):
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        for x in range(x0, x1):
            y = round(y0 + (y1-y0)*(x-x0)/(x1-x0)); R(x, y, 1, 60 - y, f)
            if snow and y < snow: R(x, y, 1, min(5, snow - y + (x % 3)), 'w')
ridge([(10, 44), (24, 27), (34, 38), (48, 22), (62, 40), (74, 30), (86, 43), (98, 35)], '#27365f', 33)
ridge([(10, 52), (22, 45), (38, 53), (56, 44), (72, 52), (98, 46)], '#152343')
R(10, 58, 88, 8, '#0b1120'); 
for x in range(12, 98, 10): R(x, 62, 5, 1, '#c9a45c')
out.append('<clipPath id="pane"><rect x="10" y="10" width="88" height="56"/></clipPath><g clip-path="url(#pane)">')
G('ride')
out.append('<path d="M15 4L44 0V9L15 6Z" fill="#ffd27a" opacity=".28"/>')
sprite(['......ooo...........', '......oook..........', '.....ddoo...........', '....dddd..tt........', '....ddddddt.........', '.bb.dbbbbooot.y.....', '.bbbbbbboooooyy.....', '..kkkbbssbb.kkk.....', '.k...kttttsk...k....', '.k.s.k....sk.s.k....', '.k...k.....k...k....', '..kkk.......kkk.....'], 0, -3)
E(); out.append('</g>')
R(53, 10, 2, 56, 'e'); R(8, 68, 92, 3, 'f'); R(5, 71, 98, 2, 'e')

# Neon name
N = {'M': ['#...#', '##.##', '#.#.#', '#...#', '#...#'], 'A': ['.###.', '#...#', '#####', '#...#', '#...#'], 'N': ['#...#', '##..#', '#.#.#', '#..##', '#...#'], 'I': ['###', '.#.', '.#.', '.#.', '###']}
out.append('<ellipse class="neon" cx="148" cy="14" rx="44" ry="15" fill="url(#glow)"/>'); G('neon'); x = 122
for l in 'MANI':
    for j, row in enumerate(N[l]):
        for i, q in enumerate(row):
            if q == '#': R(x + i*2, 8 + j*2, 2, 2, 'o'); R(x + i*2, 8 + j*2, 1, 1, '#ffd0a8')
    x += len(N[l][0])*2 + 4
E()

# Solar system poster: the things Mani builds go round
R(202, 5, 62, 32, 'b'); R(203, 6, 60, 30, '#070d1c')
for i in range(16): R(rnd.randrange(204, 262), rnd.randrange(7, 35), 1, 1, 't')
for r in (7, 13): out.append(f'<ellipse cx="233" cy="21" rx="{r*2}" ry="{r}" fill="none" stroke="#2c3c5c" stroke-width=".5"/>')
R(230, 18, 6, 6, 'y'); R(231, 17, 4, 8, 'y'); R(229, 19, 8, 4, 'y'); R(231, 19, 2, 2, 'c')
import math
for k, (r, f, t) in enumerate([(7, 'm', 7), (13, 'p', 14), (13, 'o', 14)]):
    steps = ''.join(f'{round(100*i/24,2)}%{{transform:translate({2*r*math.cos(i*math.pi/12):.1f}px,{r*math.sin(i*math.pi/12):.1f}px)}}' for i in range(25)); css.append(f'@keyframes q{k}{{{steps}}}.q{k}{{animation:q{k} {t}s linear infinite;animation-delay:-{k*5}s;transform:translate({[14, -20, 18][k]}px,{[0, 8, -9][k]}px)}}')
    G(f'q{k}'); R(232, 20, 3, 3, f); E()

# Shelf: one book for each certification
R(202, 58, 62, 3, 'f'); R(206, 61, 2, 3, 'e'); R(258, 61, 2, 3, 'e')
for x, w, h, f, f2 in ((206, 6, 15, 'o', 'c'), (213, 5, 13, 'd', 'y'), (219, 7, 16, 'y', 'd'), (227, 6, 14, '#4f8fe0', 'w')): R(x, 58-h, w, h, f); R(x+1, 58-h+3, w-2, 1, f2); R(x+1, 55, w-2, 1, f2)
sprite(['..m..m.', '.mm.mm.', 'm.mmm.m', '.mmmmm.', '..mmm..', '..mm...', '.ooooo.', '.ooooo.', '..ooo..'], 242, 49)

# Desk
R(106, 74, 160, 4, 'h'); R(106, 78, 160, 2, 'e'); R(110, 80, 5, 18, 'e'); R(257, 80, 5, 18, 'e'); R(196, 80, 54, 13, 'f'); R(196, 86, 54, 1, 'e'); R(220, 82, 6, 1, 'y'); R(220, 89, 6, 1, 'y')

# The TV: four channels
R(112, 25, 80, 43, 'e'); R(113, 26, 78, 41, 'f'); R(115, 28, 66, 37, 'k'); R(116, 29, 64, 35, '#07211f'); R(184, 31, 4, 4, 's'); R(184, 38, 4, 4, 's'); R(185, 32, 1, 2, 'k'); R(186, 39, 1, 2, 'k')
for y in range(48, 62, 3): R(183, y, 6, 1, 'e')
R(120, 68, 6, 6, 'e'); R(178, 68, 6, 6, 'e')
for i, (a, b, c) in enumerate((('2,100+', 'password resets a month,', 'no ticket needed'), ('35 sec', 'for a patch report.', 'It took 15 minutes'), ('39 of 40', 'security metrics', 'collected by themselves'), ('BandVitals', 'my own Android app', 'for my fitness band'))):
    G(f'ch c{i}'); T(119, 36, f'CH 0{i+1}', 'g', 4); T(119, 48, a, 'c', 10 if i < 3 else 9, ' font-weight="bold"'); T(119, 55, b, 'm', 4); T(119, 60.5, c, 'm', 4); E()
for y in range(30, 64, 2): R(116, y, 64, .5, '#000', ' opacity=".22"')
R(116, 29, 64, 3, '#7fe8bf', ' opacity=".10" class="scan"')

# On the desk: mug, band, helmet
G('steam'); R(200, 61, 1, 3, 'w'); R(202, 58, 1, 3, 'w'); R(200, 55, 1, 3, 'w'); E()
sprite(['ccccccc..', 'eeeeeeccc', 'ccccccc.c', 'cooocccc.', 'ccccccc..', 'ccccccc..', '.ccccc...'], 197, 67)
sprite(['..tttttttttt..', '.tkkkkkkkkkkt.', 'tkkkkkkkkkkkkt', 'tttttttttttttt', 'bbbssssssssbbb', 'bbbswsssssgbbb', '.bbssssssssbb.', '..bbbbbbbbbb..'], 211, 66)
R(220, 71, 1, 1, 'g', ' class="beat"'); out.append('<circle class="beat" cx="220.5" cy="71.5" r="4" fill="url(#led)"/>')
sprite(['.....oooooooo....', '...oooooooooooo..', '..occoooooooooo..', '.ooooooooooooooo.', '.oooobbbbbbbbboo.', 'oooobkkkkkkkkkkb.', 'oooobkmmkkkkkkkkb', 'oooobkkkkkkkkkkkb', 'ooooobbbbbbbbbbb.', 'ooooooocccccooo..', '.ooooooooooooo...', '..ddddddddddd....'], 234, 62)

# A cat asleep on a rug
R(26, 93, 62, 6, 'd'); R(28, 94, 58, 1, 'y'); R(28, 97, 58, 1, 'y')
G('breath'); sprite(['....o...o...............', '....oo.oo...............', '....ooooo...oooooo......', '...ooooooooooodoodooo...', '...okookoooooodoodoooo..', '...oopooooooooooooooooo.', '....cccoooooooooooooooo.', '...cccooooooooooooooodo.'], 40, 86); E()
G('tail'); sprite(['oo.', '.oo', '.oo', 'oo.'], 62, 90); E()
for i, (x, y, s) in enumerate(((38, 84, 5), (34, 79, 6), (30, 78, 7))): T(x, y, 'z', 'c', s, f' class="z" style="animation-delay:{i*.7}s"')

style = '''text{font-family:ui-monospace,'SFMono-Regular',Consolas,'Liberation Mono',monospace}
.tw{animation:tw 4s steps(2) infinite}@keyframes tw{50%{opacity:.15}}
.ride{transform:translate(48px,52px);animation:ride 14s linear infinite}@keyframes ride{0%{transform:translate(-40px,52px)}80%,100%{transform:translate(110px,52px)}}
.neon{animation:neon 9s linear infinite}@keyframes neon{0%,40%,43%,46%,100%{opacity:1}41%,42%,44%,45%{opacity:.35}}
.ch{opacity:0;animation:ch 20s linear infinite}.c0{opacity:1}.c1{animation-delay:5s}.c2{animation-delay:10s}.c3{animation-delay:15s}@keyframes ch{0%{opacity:0}.5%{opacity:.6}1%{opacity:.2}1.5%,24.5%{opacity:1}25%,100%{opacity:0}}
.scan{animation:scan 5s linear infinite}@keyframes scan{to{transform:translateY(32px)}}
.steam{opacity:.5;animation:steam 3s ease-in-out infinite}@keyframes steam{0%{opacity:0;transform:translateY(3px)}50%{opacity:.55}100%{opacity:0;transform:translateY(-3px)}}
.beat{animation:beat 1s ease-out infinite}@keyframes beat{0%,100%{opacity:.35}15%{opacity:1}}
.breath{transform-origin:52px 94px;animation:breath 3.4s ease-in-out infinite}@keyframes breath{50%{transform:scaleY(1.06)}}
.tail{transform-origin:62px 94px;animation:tail 5s steps(2) infinite}@keyframes tail{0%,70%{transform:none}80%,90%{transform:translateY(-1px)}}
.z{opacity:.7;animation:z 3.4s linear infinite}@keyframes z{0%{opacity:0;transform:translate(3px,3px)}40%{opacity:.8}100%{opacity:0;transform:translate(-2px,-4px)}}
'''
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1088" height="416" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">Mani's night desk</title><desc id="d">Pixel art. A rider passes snowy mountains outside the window. A TV shows real results: 2,100+ password resets a month, patch reports in 35 seconds, 39 of 40 security metrics, and the BandVitals app. A helmet, a mug and a fitness band are on the desk, four books for four certifications are on the shelf, and a cat sleeps on the rug.</desc>
<style>{style}{chr(10).join(css)}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<defs><radialGradient id="glow"><stop stop-color="#ff7a3d" stop-opacity=".42"/><stop offset="1" stop-color="#ff7a3d" stop-opacity="0"/></radialGradient><radialGradient id="led"><stop stop-color="#35e39a" stop-opacity=".8"/><stop offset="1" stop-color="#35e39a" stop-opacity="0"/></radialGradient><clipPath id="card"><rect width="{W}" height="{H}" rx="4"/></clipPath></defs>
<g clip-path="url(#card)" shape-rendering="crispEdges">
''' + '\n'.join(out) + '\n</g></svg>\n'
pathlib.Path(__file__).resolve().parents[2].joinpath('art/pass/desk.svg').write_text(svg, encoding='utf-8', newline='\n')
