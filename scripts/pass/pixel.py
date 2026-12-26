"""Draws the pixel headings and cards in art/pass. Run: python scripts/pass/pixel.py"""
import pathlib
OUT = pathlib.Path(__file__).resolve().parents[2] / 'art/pass'
F = dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXY'", (s.split('/') for s in '''.###./#...#/#...#/#####/#...#/#...#/#...# ####./#...#/#...#/####./#...#/#...#/####. .####/#..../#..../#..../#..../#..../.#### ####./#...#/#...#/#...#/#...#/#...#/####. #####/#..../#..../####./#..../#..../##### #####/#..../#..../####./#..../#..../#.... .####/#..../#..../#..##/#...#/#...#/.#### #...#/#...#/#...#/#####/#...#/#...#/#...# ###/.#./.#./.#./.#./.#./### ..###/...#./...#./...#./...#./#..#./.##.. #...#/#..#./#.#../##.../#.#../#..#./#...# #..../#..../#..../#..../#..../#..../##### #...#/##.##/#.#.#/#.#.#/#...#/#...#/#...# #...#/##..#/#.#.#/#.#.#/#..##/#...#/#...# .###./#...#/#...#/#...#/#...#/#...#/.###. ####./#...#/#...#/####./#..../#..../#.... .###./#...#/#...#/#...#/#.#.#/#..#./.##.# ####./#...#/#...#/####./#.#../#..#./#...# .####/#..../#..../.###./....#/....#/####. #####/..#../..#../..#../..#../..#../..#.. #...#/#...#/#...#/#...#/#...#/#...#/.###. #...#/#...#/#...#/#...#/#...#/.#.#./..#.. #...#/#...#/#...#/#.#.#/#.#.#/##.##/#...# #...#/#...#/.#.#./..#../.#.#./#...#/#...# #...#/#...#/.#.#./..#../..#../..#../..#.. #/#/./././././.'''.split())))
F["'"] = ['#', '#', '.', '.', '.', '.', '.']
C = dict(o='#ff7a3d', d='#c9491d', m='#7fe8bf', g='#35e39a', c='#fff1cc', p='#a58bff', k='#05090f', w='#dfe7ee', s='#8b98a8', t='#4b5868', b='#2b3645', y='#ffd27a', e='#6b3f26', f='#8a5533', u='#4f8fe0', r='#ff5d6c')
MONO = "ui-monospace,'SFMono-Regular',Consolas,'Liberation Mono',monospace"
def R(x, y, w, h, f, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{C.get(f, f)}"{extra}/>'
def rows(art, x, y, u=1, col=None):
    o = []
    for j, row in enumerate(art):
        i = 0
        while i < len(row):
            n = i
            while n < len(row) and row[n] == row[i]: n += 1
            if row[i] not in '. ': o.append(R(x+i*u, y+j*u, (n-i)*u, u, col[j] if col else row[i]))
            i = n
    return ''.join(o)
def word(s, x, y, u, col):
    o = ''
    for l in s:
        if l == ' ': x += 3*u; continue
        o += rows(F[l], x, y, u, col); x += (len(F[l][0]) + 1)*u
    return o, x - u
def svg(name, w, h, zoom, title, body, css='', desc=''):
    (OUT/name).write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w*zoom}" height="{h*zoom}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d"><title id="t">{title}</title><desc id="d">{desc or title}</desc>
<style>text{{font-family:{MONO}}}{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<g shape-rendering="crispEdges">{body}</g></svg>
''', encoding='utf-8', newline='\n')

# Headings: readable on GitHub's dark and light pages
for name, s, icon in (('building', "WHAT I'M BUILDING", ['.....oo', '....ooo', '...ooo.', 's.oo...', 'sss....', '.sss...', 's..s...']), ('tools', 'TOOLS YOU CAN USE', ['.sssss.', '.s...s.', 'ooooooo', 'ooooooo', 'dddyddd', 'ooooooo', 'ooooooo']), ('beyond', 'BEYOND WORK', ['...s...', '..sss..', '..sss..', '.ooooo.', '.ooooo.', 'ooooooo', 'ooooooo']), ('certs', 'CERTIFICATIONS', ['.ooooo.', '.oyyyo.', '.oyyyo.', '.ooooo.', '..o.o..', '.oo.oo.', '.o...o.'])):
    o, end = word(s, 10, 1, 1, ['#e8642c']*5 + ['#d4521d']*2)
    svg(f'h-{name}.svg', end + 1, 9, 3, s.capitalize().replace("i'm", "I'm"), rows(icon, 0, 1) + o)

# BandVitals: a sunset theme
o = [R(0, 0, 272, 52, '#2a1033')]
for y, f in ((0, '#2a1033'), (14, '#3d1540'), (26, '#5c1f47'), (36, '#85304a'), (43, '#b0484a')): o.append(R(0, y, 272, 52-y, f))
o += [R(0, 50, 272, 2, '#ffb35c')]
for x, y in ((150, 5), (171, 9), (196, 4), (214, 11), (141, 12), (262, 6), (183, 13), (240, 4)): o.append(R(x, y, 1, 1, 'c', f' class="tw" style="animation-delay:-{x % 5}s"'))
o.append(word('BANDVITALS', 13, 12, 2, ['#8f2f3f']*7)[0]); o.append(word('BANDVITALS', 12, 11, 2, ['#fff1cc', '#fff1cc', '#ffe0a0', '#ffd27a', '#ffb35c', '#ff9450', '#ff7a5a'])[0])
o.append('<text x="12" y="38" font-size="5" fill="#ffe3c4">My fitness band app for Android.</text><text x="12" y="45" font-size="5" fill="#ffe3c4">No account needed.</text>')
beat = [0]*8 + [-1, -2, -1, 0, 0, 2, -9, -14, -6, 5, 8, 3, 0, 0, -1, -3, -3, -1] + [0]*6; x = 142; last = 0
for i in range(74):
    v = beat[i % len(beat)]; a, z = min(v, last), max(v, last); last = v
    o.append(R(x+i, 28+a, 1, z-a+1.5, '#ffd27a', f' class="line" style="animation-delay:{i*.045-3.4:.2f}s"'))
o.append(rows(['..tttttttttt..', '.tkkkkkkkkkkt.', 'tkkkkkkkkkkkkt', 'tttttttttttttt', 'bbbssssssssbbb', 'bbbswsssssgbbb', 'bbbssssssssbbb', '.bbssssssssbb.', '..bbbbbbbbbb..'], 224, 16, 3))
o.append(R(254, 31, 3, 3, 'g', ' class="led"'))
svg('band.svg', 272, 52, 4, 'BandVitals', ''.join(o), '.tw{animation:tw 5s steps(2) infinite}@keyframes tw{50%{opacity:.1}}.line{animation:line 3.4s linear infinite}@keyframes line{0%{opacity:1;fill:#fff}12%{opacity:1;fill:#ffd27a}100%{opacity:.28;fill:#ffd27a}}.led{animation:led 1s infinite}@keyframes led{0%,100%{opacity:.3}15%{opacity:1}}', 'My fitness band app for Android. No account needed. A pulse runs across a sunset to a fitness band with a green light.')

# Inventory: the tools named on this page
items = [('PowerShell', ['uuuuuuuuuu', 'uwuuuuuuuu', 'uuwuuuuuuu', 'uuuwuuuuuu', 'uuwuuuuuuu', 'uwuuwwwwuu', 'uuuuuuuuuu']), ('Python', ['..uuuu....', '..ukuu....', '..uuuu....', 'uuuuuuyy..', 'uuuyyyyy..', '...yyky...', '...yyyy...']), ('Kotlin', ['pppppppoo.', 'ppppppoo..', 'pppppoo...', 'ppppoo....', 'pppoooo...', 'ppoooooo..', 'poooooooo.']), ('Entra ID', ['....mm....', '...mmmm...', '..mmggmm..', '.mmggggmm.', 'mmggggggmm', '.mmmmmmmm.', '...mmmm...']), ('AD groups', ['..cc..yy..', '..cc..yy..', '.oooo.ooo.', 'ooooooddoo', 'oooo.ddddd', 'oooo.ddddd', 'oooo.ddddd']), ('Exchange', ['wwwwwwwwww', 'wswwwwwwsw', 'wwswwwwsww', 'wwwswwswww', 'wwwwsswwww', 'wwwwwwwwww', 'ssssssssss']), ('Slack', ['..gg.oo...', '..gg.oo...', 'gggg.oooo.', '..........', 'rrrr.yyyy.', '..rr.yy...', '..rr.yy...']), ('Jira', ['uuuuuuu...', '.....uu...', '..uuuuu...', '...u.uu...', 'uuuu.u....', '.uuu......', '.uu.......'])]
o = [R(0, 0, 272, 56, '#101d31'), R(1, 1, 270, 54, '#2b3b57'), R(2, 2, 268, 52, '#13223a')]; o.append(word('INVENTORY', 8, 6, 1, ['#fff1cc']*7)[0]); o.append('<text x="264" y="11.5" font-size="5" fill="#7fe8bf" text-anchor="end">8 / 8 equipped</text>')
for i, (name, art) in enumerate(items):
    x = 8 + i*32.25; o.append(f'<g transform="translate({x} 18)">' + R(0, 0, 30, 32, '#0a1424') + R(0, 0, 30, 1, '#05090f') + R(0, 31, 30, 1, '#34486a') + f'<g class="hop" style="animation-delay:{i*.35:.2f}s">' + rows(art, 5, 6, 2) + '</g>' + f'<text x="15" y="28" font-size="4.4" fill="#c4d3e4" text-anchor="middle">{name}</text>' + f'<path class="pick" style="animation-delay:{i*1.5}s" d="M.5.5H29.5V31.5H.5Z" fill="none" stroke="#ffd27a"/></g>')
svg('inventory.svg', 272, 56, 4, 'Inventory', ''.join(o), '.pick{opacity:0;animation:pick 12s steps(1) infinite}@keyframes pick{0%{opacity:1}12.5%,100%{opacity:0}}.hop{animation:hop 2.8s steps(1) infinite}@keyframes hop{0%,100%{transform:none}50%{transform:translateY(-1px)}}', 'Tools I use: ' + ', '.join(n for n, _ in items))

# Certifications: four medals
o = [R(0, 0, 272, 44, '#101d31'), R(1, 1, 270, 42, '#2b3b57'), R(2, 2, 268, 40, '#13223a')]
for i, (a, b, f, l) in enumerate((('Claude', 'Architect', '#ff7a3d', '#ffb98a'), ('Claude', 'Developer', '#c9491d', '#ff9a63'), ('AWS', 'Architect', '#ffb35c', '#ffe0a0'), ('Microsoft 365', 'Endpoint', '#4f8fe0', '#a9cdf8'))):
    x = 7 + i*66; art = ['..dd..uu..', '..dd..uu..', '...ffff...', '.ffffffff.', '.fllfffff.', 'fflffffwff', 'ffffffwfff', 'ffwffwffff', '.ffwwffff.', '.ffffffff.', '...ffff...']
    pal = {'f': f, 'l': l}; o.append(''.join(rows([''.join(c if c == q else '.' for c in r) for r in art], x, 10, 2, [pal.get(q, C.get(q, q))]*11) for q in 'dufwl'))
    o.append(R(x+4, 18, 2, 2, 'w', f' class="shine" style="animation-delay:{i*.9}s"') + f'<text x="{x+24}" y="21" font-size="5" fill="#fff1cc" font-weight="bold">{a}</text><text x="{x+24}" y="28" font-size="5" fill="#7fe8bf">{b}</text>')
svg('certs.svg', 272, 44, 4, 'Four certifications', ''.join(o), '.shine{opacity:0;animation:shine 3.6s steps(1) infinite}@keyframes shine{0%{opacity:1}10%{opacity:0;transform:translate(4px,0)}12%{opacity:1}22%{opacity:0}}', 'Claude Architect, Claude Developer, AWS Solutions Architect and Microsoft 365 Endpoint Administrator')
