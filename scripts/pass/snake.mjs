// Draws art/pass/snake.svg: a snake eats a name written in squares, then the name grows back.
// This is pixel art. It doesn't show contributions. Run: node scripts/pass/snake.mjs
import {writeFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
import {crawl} from './activity.mjs';

const letters={
  M:['#...#','##.##','#.#.#','#.#.#','#...#','#...#','#...#'],
  A:['.##.','#..#','#..#','####','#..#','#..#','#..#'],
  N:['#..#','##.#','##.#','#.##','#.##','#..#','#..#'],
  I:['###','.#.','.#.','.#.','.#.','.#.','###'],
  R:['###.','#..#','#..#','###.','##..','#.#.','#..#'],
  V:['#...#','#...#','#...#','#...#','.#.#.','.#.#.','..#..'],
  ' ':['..','..','..','..','..','..','..']
};
// Mint to deep green for the first word, amber to red for the second.
const tones=[['#c4f7dd','#a3efcc','#7fdfb9','#62cda6','#4cb893','#3aa181','#2c8a70'],['#ffb27a','#ff9d63','#ff8a50','#ff7841','#ff6636','#f4552b','#dc4622']];

export function board(text='MANI RAAVI') {
  const cells=Array.from({length:364},()=>({count:0,tone:0})), word=text.split('');
  const width=word.reduce((n,l)=>n+letters[l][0].length+1,-1);
  if(width>50) throw Error('The name is too long for the board');
  let col=Math.floor((52-width)/2), tone=0;
  for(const l of word) {
    if(l===' ') tone=1;
    letters[l].forEach((line,r)=>[...line].forEach((c,x)=>{ if(c==='#') cells[(col+x)*7+r]={count:1,tone}; }));
    col+=letters[l][0].length+1;
  }
  return cells;
}

export function draw(cells=board()) {
  const body=9, pace=.075, step=19, high=19, left=49, top=72;
  const {path,eaten}=crawl(cells,body), last=path.length-1, loop=+(path.length*pace).toFixed(2);
  const at=i=>+(100*i/last).toFixed(3);
  const moves=path.map((q,i)=>[q,i]).filter(([[c,r],i])=>!i||i===last||c-path[i-1][0]!==path[i+1][0]-c||r-path[i-1][1]!==path[i+1][1]-r)
    .map(([[c,r],i])=>`${at(i)}%{transform:translate(${c*step}px,${r*high}px)}`).join('');
  const bites=[...eaten].map(([i,n])=>`@keyframes b${i}{0%,${at(n)}%{opacity:1}${+(at(n)+.05).toFixed(3)}%,97%{opacity:0}100%{opacity:1}}`).join('\n');
  const o=[`<svg xmlns="http://www.w3.org/2000/svg" width="1086" height="236" viewBox="0 0 1086 236" role="img" aria-labelledby="t d">
<title id="t">A snake eats my name</title><desc id="d">Pixel art. MANI RAAVI is written in glowing squares. A snake crawls through and eats them, then they grow back.</desc>
<style>
text{font-family:ui-monospace,'SFMono-Regular',Consolas,'Liberation Mono',monospace}
${bites}
@keyframes crawl{${moves}}
.snake{transform:translate(-400px,0);animation:crawl ${loop}s linear infinite}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<clipPath id="field"><rect x="${left-3}" y="${top-3}" width="${52*step+2}" height="${7*high+2}"/></clipPath>
<rect x=".75" y=".75" width="1084.5" height="234.5" rx="16" fill="#061923" stroke="#22404a" stroke-width="1.5"/>
<text x="${left}" y="43" font-size="21" fill="#ffeacb" font-weight="bold" letter-spacing="1">&gt;_ snake</text>
<text x="${left+52*step-4}" y="43" font-size="17" fill="#a5ccc7" text-anchor="end">just for fun</text>`];
  cells.forEach(({count,tone},i)=>{
    const c=Math.floor(i/7), r=i%7, place=`x="${left+step*c}" y="${top+high*r}" width="15" height="15" rx="3"`;
    o.push(`<rect ${place} fill="#122b36"/>`);
    if(count) o.push(`<rect ${place} fill="${tones[tone][r]}" style="animation:b${i} ${loop}s linear infinite"/>`);
  });
  o.push('<g clip-path="url(#field)">');
  for(let k=body-1;k>=0;k--) {
    const cut=k?+Math.min(4,k*.45).toFixed(2):0;
    o.push(`<g class="snake" style="animation-delay:${+(k*pace*.8).toFixed(3)}s"><rect x="${left-1.5+cut}" y="${top-1.5+cut}" width="${18-2*cut}" height="${18-2*cut}" rx="6" fill="${k?['#b9a3ff','#a58bff','#9176f5'][k%3]:'#efe8ff'}"/>`+
      (k?'':`<circle cx="${left+11}" cy="${top+4.5}" r="2" fill="#061923"/><circle cx="${left+11}" cy="${top+10.5}" r="2" fill="#061923"/>`)+'</g>');
  }
  o.push('</g></svg>');
  return o.join('\n')+'\n';
}

if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)) writeFileSync(new URL('../../art/pass/snake.svg',import.meta.url),draw());
