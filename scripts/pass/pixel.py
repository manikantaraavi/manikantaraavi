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
