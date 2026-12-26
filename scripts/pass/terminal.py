"""Draws art/pass/terminal.svg: a terminal that types itself. Run: python scripts/pass/terminal.py"""
import pathlib, html
root = pathlib.Path(__file__).resolve().parents[2]
face = [l.rstrip() for l in (root/'scripts/pass/face.txt').read_text(encoding='utf-8').splitlines()]
while not face[0].strip(): face.pop(0)
while not face[-1].strip(): face.pop()
cut = min(len(l) - len(l.lstrip()) for l in face if l.strip()); face = [l[cut:] for l in face]
LOOP = 26; W, H = 1088, 560; out = []; css = []
def show(cls, at): css.append(f'@keyframes {cls}{{0%,{100*at/LOOP:.2f}%{{opacity:0}}{100*at/LOOP+.05:.2f}%,97%{{opacity:1}}98.5%,100%{{opacity:0}}}}.{cls}{{animation:{cls} {LOOP}s linear infinite}}')
def T(x, y, s, f, size=17, cls='', extra=''): out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{f}"' + (f' class="{cls}"' if cls else '') + f' xml:space="preserve"{extra}>{s}</text>')
CW = 9.6 # one letter at size 16, set exactly with textLength so every font lines up
def typed(n, y, text, at):
    """The prompt, then the command, one letter at a time."""
    show(f'p{n}', at); T(30, y, '<tspan fill="#7fe8bf">mani@hyderabad</tspan><tspan fill="#8fa3b8"> ~ $</tspan>', '#7fe8bf', 16, f'p{n}', f' textLength="{18*CW:.1f}"')
    for i, c in enumerate(text):
        if c != ' ': show(f'k{n}_{i}', at + .7 + i*.11); T(f'{30 + (19+i)*CW:.1f}', y, html.escape(c), '#fff1cc', 16, f'k{n}_{i}')
    return at + .7 + len(text)*.11 + .4
t = typed(0, 74, 'whoami', .3); show('who', t); T(30, 98, 'Manikanta Raavi. AI, automation and security.', '#c8d6e5', 16, 'who')
t = typed(1, 130, 'neofetch', t + .5)
# The face, line by line
n = len(face); wide = max(map(len, face)); lh = min(376/n, 10.4); fs = lh*.98; w = min(430, wide*fs*.6)
for i, l in enumerate(face):
    k = i/n; col = '#ffd27a' if k < .3 else '#ffb066' if k < .55 else '#ff8a4c' if k < .8 else '#7fe8bf'
    if l: show(f'f{i}', t + i*2.4/n); lead = len(l) - len(l.lstrip()); body = l.strip(); T(f'{34 + lead*w/wide:.1f}', f'{160 + i*lh:.1f}', html.escape(body), col, f'{fs:.2f}', f'f{i}', f' textLength="{len(body)*w/wide:.1f}" lengthAdjust="spacingAndGlyphs"')
info = [('head', 'mani@hyderabad'), ('Role', 'AI, automation and security at Quantium'), ('First job', 'fixing laptops'), ('Building', 'OAuth reviewer, incident assistant'), ('Languages', 'PowerShell, Python, Kotlin'), ('Systems', 'Entra ID, AD, Exchange, Slack, Jira'), ('head', 'automated'), ('Passwords', '2,100+ resets a month, no ticket'), ('Metrics', '39 of 40 collected automatically'), ('Patching', 'report in 35 seconds, was 15 minutes'), ('head', 'off the clock'), ('App', 'BandVitals for Android'), ('Ride', 'Himalayan'), ('head', 'contact'), ('Web', 'manikantaraavi.netlify.app'), ('LinkedIn', 'in/manikantaraavi')]
x0 = 506; cols = 57; cw = (W - x0 - 26)/cols; y = 162
for i, (k, v) in enumerate(info):
    show(f'i{i}', t + .5 + i*.28); L = f' textLength="{cols*cw:.1f}"'
    if k == 'head': y += 4 if i else 0; T(x0, y, f'<tspan fill="#ff8a4c" font-weight="bold">{v}</tspan><tspan fill="#33485f"> {"─"*(cols-len(v)-1)}</tspan>', '#fff', 16, f'i{i}', L)
    else: dots = cols - len(k) - len(v) - 3; T(x0, y, f'<tspan fill="#7fe8bf">{k}:</tspan><tspan fill="#33485f"> {"."*dots} </tspan><tspan fill="#e6eef7">{html.escape(v)}</tspan>', '#fff', 16, f'i{i}', L)
    y += 23.4
show('sw', t + 5.2); out.append('<g class="sw">' + ''.join(f'<rect x="{x0+i*30}" y="{y-8:.0f}" width="30" height="13" fill="{c}"/>' for i, c in enumerate(('#0f1b2c', '#c9491d', '#ff7a3d', '#ffb35c', '#ffd27a', '#7fe8bf', '#a58bff', '#fff1cc'))) + '</g>')
show('p9', t + 5.6); T(30, 544, '<tspan fill="#7fe8bf">mani@hyderabad</tspan><tspan fill="#8fa3b8"> ~ $</tspan>', '#fff', 16, 'p9', f' textLength="{18*CW:.1f}"'); out.append(f'<g class="p9"><rect class="cur" x="{30+19*CW:.1f}" y="530" width="10" height="18" fill="#ff8a4c"/></g>')
said = 'Terminal: ' + '. '.join(f'{k}: {v}' for k, v in info if k != 'head')
(root/'art/pass/terminal.svg').write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d"><title id="t">Mani's terminal</title><desc id="d">{html.escape(said)}</desc>
<style>text{{font-family:ui-monospace,'SFMono-Regular',Consolas,'Liberation Mono',monospace;white-space:pre}}
.cur{{animation:cur 1s steps(1) infinite}}@keyframes cur{{50%{{opacity:0}}}}
{chr(10).join(css)}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<rect x="1" y="1" width="{W-2}" height="{H-2}" fill="#0a1424" stroke="#2b3b57" stroke-width="2"/><rect x="2" y="2" width="{W-4}" height="34" fill="#13223a"/>
<g shape-rendering="crispEdges"><rect x="18" y="13" width="12" height="12" fill="#ff5d6c"/><rect x="38" y="13" width="12" height="12" fill="#ffd27a"/><rect x="58" y="13" width="12" height="12" fill="#35e39a"/></g><text x="{W/2}" y="25" font-size="15" fill="#8fa3b8" text-anchor="middle">mani@hyderabad: ~</text>
{chr(10).join(out)}
</svg>
''', encoding='utf-8', newline='\n')
