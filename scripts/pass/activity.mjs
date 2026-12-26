// Node 20+ • GitHub Actions uses the repository token. No installed packages.
import {readFileSync, writeFileSync, renameSync} from 'node:fs';
import {resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
import {setTimeout as sleep} from 'node:timers/promises';

export const login = 'manikantaraavi';
const day = 86_400_000;
const iso = ms => new Date(ms).toISOString().slice(0,10);
const short = (d,year=false) => new Intl.DateTimeFormat('en-GB', {
  day:'numeric',month:'short', ...(year ? {year:'numeric'} : {}),timeZone:'UTC'
}).format(new Date(d));
const num = n => n.toLocaleString('en-US');

export function dates(now=Date.now()) {
  // End at yesterday UTC. Every column has exactly seven completed days.
  const today = Date.parse(iso(now));
  return Array.from({length:364},(_,i)=>iso(today-(364-i)*day));
}

export function normalize(rows, keys) {
  const byDate = new Map();
  for (const {date,contributionCount:n} of rows) {
    if (!Number.isSafeInteger(n) || n<0 || n>1e8 || byDate.has(date))
      throw Error('Unexpected contribution data');
    byDate.set(date,n);
  }
  if(keys.length!==364 || keys.some(k=>!byDate.has(k))) throw Error('Incomplete contribution calendar');
  return keys.map(date=>({date,count:byDate.get(date)}));
}

export function fromAPI(response,keys) {
  if(response.errors?.length || response.data?.user?.login?.toLowerCase()!==login)
    throw Error('GitHub did not return the requested account');
  const calendar = response.data.user.contributionsCollection.contributionCalendar;
  return normalize(calendar.weeks.flatMap(w=>w.contributionDays),keys);
}

// Only numeric counts and ISO dates are accepted from GitHub's public calendar.
// No token is sent on this route. An unfamiliar layout must never zero the chart.
export function fromPublicHTML(html,keys) {
  const notes = new Map();
  for (const [,tag,body] of html.matchAll(/<tool-tip\b([^>]+)>([\s\S]*?)<\/tool-tip>/gi)) {
    const id = tag.match(/\bfor=["']([^"']+)["']/)?.[1];
    const label = body.replace(/<[^>]*>/g,' ').replace(/&nbsp;|&#160;/g,' ').trim();
    const m = label.match(/^(No|[\d,]+)\s+contributions?\b/i);
    if(id && m) notes.set(id,/^no$/i.test(m[1])?0:Number(m[1].replaceAll(',','')));
  }
  const rows=[];
  for (const [cell] of html.matchAll(/<td\b[^>]*\bdata-date=["'][^"']+["'][^>]*>/gi)) {
    const id = cell.match(/\bid=["']([^"']+)["']/)?.[1];
    const date = cell.match(/\bdata-date=["'](\d{4}-\d\d-\d\d)["']/)?.[1];
    if (date && id && notes.has(id)) rows.push({date,contributionCount:notes.get(id)});
  }
  return normalize(rows,keys);
}

export async function fetchCalendar(keys, token, request=fetch) {
  const headers={'User-Agent':'manikantaraavi-profile','Accept-Language':'en-US'};
  if (token) {
    const query=`query Calendar($account:String!, $start:DateTime!, $end:DateTime!) {
      user(login:$account) { login contributionsCollection(from:$start,to:$end) {
        contributionCalendar { weeks { contributionDays { date contributionCount } } }
      } }
    }`;
    const variables={account:login,start:keys[0]+'T00:00:00Z',end:keys.at(-1)+'T23:59:59Z'};
    for(let attempt=0;attempt<2;attempt++){
      try {
        const result=await request('https://api.github.com/graphql',{
          method:'POST',redirect:'error',signal:AbortSignal.timeout(20000),
          headers:{...headers,Authorization:'Bearer '+token,'Content-Type':'application/json'},
          body:JSON.stringify({query,variables})
        });
        if(!result.ok)throw Error('GitHub response '+result.status);
        return fromAPI(await result.json(),keys);
      } catch {
        if(!attempt) await sleep(1200);
      }
    }
    console.warn('GraphQL unavailable. Checking the anonymous public calendar.');
  }
  const url=`https://github.com/users/${login}/contributions?from=${keys[0]}&to=${keys.at(-1)}`;
  const res=await request(url,{headers,signal:AbortSignal.timeout(20000),redirect:'error'});
  if(!res.ok)throw Error('Public calendar HTTP '+res.status);
  return fromPublicHTML(await res.text(),keys);
}

export function summarize(days) {
  let streak=0,longest=0,active=0,total=0;
  const weeks=Array(52).fill(0);
  for (const [i,{count}] of days.entries()) {
    total+=count;
    weeks[Math.floor(i/7)] += count;
    streak=count?streak+1:0;
    if(count)active++;
    longest=Math.max(longest,streak);
  }
  return {weeks,total,active,longest,peak:Math.max(...weeks)};
}

// The snake's way through the calendar, one square per step. It only moves right or up and down,
// eats every active day on the way, and slithers where there is nothing to eat.
export function crawl(days,length=7) {
  const food=Array.from({length:52},(_,c)=>[0,1,2,3,4,5,6].filter(r=>days[c*7+r].count));
  const path=[], eaten=new Map();
  let col=-length-1,row=3,turn=1,quiet=0;
  const stay=()=>{ path.push([col,row]); const i=col*7+row; if(col>=0 && col<52 && days[i].count && !eaten.has(i)) eaten.set(i,path.length-1); };
  const climb=to=>{ while(row!==to){ row+=Math.sign(to-row); stay(); } };
  stay();
  while(col<52+length) {
    col++; stay();
    const rows=food[col]||[];
    if(rows.length) {
      const top=rows[0],end=rows.at(-1);
      if(Math.abs(row-top)<=Math.abs(row-end)) { climb(top); climb(end); } else { climb(end); climb(top); }
      quiet=0;
    } else if(col>=0 && col<51 && ++quiet%3===0) { climb(Math.max(0,Math.min(6,3+2*turn))); turn=-turn; }
  }
  return {path,eaten};
}

export function render(days,{demo=false}={}) {
  const {weeks,total,active,longest,peak}=summarize(days);
  const highest=Math.max(1,...days.map(d=>d.count));
  const dateRange=short(days[0].date,true)+' – '+short(days.at(-1).date,true);
  const edge=62, step=19, plotY=284, size=15;
  const x=i=>edge+step*i+size/2;
  const unit=Math.pow(10,Math.floor(Math.log10(Math.max(1,peak))));
  const top=Math.max(2,Math.ceil(peak*2/unit)*unit/2);
  const y=count=>+(plotY-111*count/top).toFixed(2);
  const line=weeks.map((n,i)=>`${i?'L':'M'}${x(i)} ${y(n)}`).join(' ');
  const colors=['#17313c','#205457','#2a8378','#54baa1','#a3efcc','#ff8056'];
  const parts=[];
  const body=7, {path,eaten}=crawl(days,body), last=path.length-1, pace=.11, loop=+(path.length*pace).toFixed(2);
  const at=i=>+(100*i/last).toFixed(3);
  const corner=path.filter(([c,r],i)=>!i||i===last||c-path[i-1][0]!==path[i+1][0]-c||r-path[i-1][1]!==path[i+1][1]-r);
  const steps=new Map(path.map((q,i)=>[q,i]));
  const moves=corner.map(q=>`${at(steps.get(q))}%{transform:translate(${q[0]*step}px,${q[1]*17}px)}`).join('');
  const bites=[...eaten].map(([i,n])=>`@keyframes b${i}{0%,${at(n)}%{opacity:1}${+(at(n)+.05).toFixed(3)}%,97%{opacity:0}100%{opacity:1}}`).join('\n');
  const text=(a,b,str,sz=17,fill='#a3bfc1',attrs='')=>`<text x="${a}" y="${b}" font-size="${sz}" fill="${fill}" ${attrs}>${str}</text>`;
  const label=demo?'DEMO DATA  /  52 WEEKS':'52 WEEKS  /  UTC';
  const alt=`${demo?'Demonstration only. ':''}${dateRange}. ${num(total)} contributions on ${active} days. Longest streak ${longest} days. Peak week ${num(peak)} contributions.`;
  parts.push(`<svg xmlns="http://www.w3.org/2000/svg" width="1086" height="492" viewBox="0 0 1086 492" role="img" aria-labelledby="t d">
<title id="t">GitHub activity • ${label}</title><desc id="d">${alt}</desc>
<defs>
<linearGradient id="ridge" x1="0" y1="0" x2="0" y2="1">
<stop stop-color="#88f3cf" stop-opacity=".58"/><stop offset="1" stop-color="#028380" stop-opacity=".06"/>
</linearGradient>
<pattern id="slopes" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M0 6L6 0" stroke="#91fce4" stroke-opacity=".14"/></pattern>
</defs>
<style>
text{font-family:ui-monospace,'SFMono-Regular',Consolas,'Liberation Mono',monospace}
.value{font-family:'Arial',sans-serif;font-weight:700;letter-spacing:-1px}
.pass{stroke-dasharray:38 1662;animation:trail 11s linear infinite}
@keyframes trail{0%{stroke-dashoffset:42;opacity:0}8%,86%{opacity:1}100%{stroke-dashoffset:-1650;opacity:0}}
.halo{animation:peak 3s ease-in-out infinite}
@keyframes peak{0%,100%{opacity:.15}50%{opacity:.48}}
${bites}
@keyframes crawl{${moves}}
.snake{transform:translate(-400px,0);animation:crawl ${loop}s linear infinite}
@media (prefers-reduced-motion:reduce){*{animation:none!important}.pass{opacity:0}}
</style>
<clipPath id="field"><rect x="${edge-2}" y="321" width="${52*step}" height="120"/></clipPath>
<rect x=".75" y=".75" width="1084.5" height="490.5" rx="16" fill="#061923" stroke="#22404a" stroke-width="1.5"/>
<g transform="translate(35 25)" stroke="#ff8158" stroke-width="3" fill="none" stroke-linejoin="round"><path d="M0 18L8 6l5 7L22 0l13 18H0Z"/><path d="M17 8l5 2 4-3"/></g>`);
  parts.push(text(85,43,'GITHUB ACTIVITY',21,'#ffeacb','font-weight="bold" letter-spacing="1"'));
  parts.push(text(1050,43,label+'   '+dateRange,17,demo?'#ff9666':'#a5ccc7','text-anchor="end"'));
  const fields=[[total,'Contributions'],[active,'Active days'],[longest+'d','Longest streak'],[peak,'Peak week']];
  fields.forEach(([v,k],i)=>{
    const pos=40+266*i;
    parts.push(text(pos,104,typeof v==='number'?num(v):v,46,i===3?'#ff865a':'#f4f4df','class="value"'));
    parts.push(text(pos,132,k,19,'#a9c9c8'));
  });
  for (const n of [0,top/2,top]){
    if(n%1) continue;
    parts.push(`<path d="M62 ${y(n)}H1046" stroke="#284650" stroke-dasharray="3 6"/>`);
    parts.push(text(52,y(n)+5,n>=1000?(+(n/1000).toFixed(1))+'k':n,15,'#9abdc3','text-anchor="end"'));
  }
  if(peak){
    const area=line+'V284 H'+x(0)+' Z';
    parts.push(`<path fill="url(#ridge)" d="${area}"/><path fill="url(#slopes)" d="${area}"/>
<g stroke-linecap="round" stroke-linejoin="round" fill="none">
<path d="${line}" stroke="#6ce3bb" stroke-width="3.3"/>
<path class="pass" d="${line}" pathLength="1650" stroke="#ffefbf" stroke-width="4.5"/></g>`);
    const p=x(weeks.lastIndexOf(peak)),h=y(peak);
    parts.push(`<circle class="halo" cx="${p}" cy="${h}" r="13" fill="#ff754d" opacity=".23"/><circle cx="${p}" cy="${h}" r="6" fill="#ff7944" stroke="#ffdfab" stroke-width="2"/>`);
  }
  let lastMonth=-4;
  for(const [i,{count,date}] of days.entries()) {
    const col=Math.floor(i/7),row=i%7;
    const level=!count?0:count===highest?5:Math.min(4,1+Math.floor(4*Math.sqrt(count/highest)));
    const labelDate=new Date(date);
    if (labelDate.getUTCDate()===1 && col-lastMonth>2 && col<51) {
      parts.push(text(edge+step*col,311,labelDate.toLocaleString('en-US',{month:'short',timeZone:'UTC'}),15,'#a1bfc1'));
      lastMonth=col;
    }
    if(col===0 && row%2===0)parts.push(text(52,335+row*17,labelDate.toLocaleString('en-US',{weekday:'short',timeZone:'UTC'}),14,'#9ebbbb','text-anchor="end"'));
    const place=`x="${edge+step*col}" y="${323+row*17}" width="15" height="14" rx="2.5"`;
    parts.push(`<rect ${place} fill="${colors[0]}"><title>${date} · ${count}</title></rect>`);
    if(level) parts.push(`<rect ${place} fill="${colors[level]}" style="animation:b${i} ${loop}s linear infinite" pointer-events="none"/>`);
  }
  // Tail first, so the head lies on top. Each part follows the same way a little later.
  parts.push('<g clip-path="url(#field)">');
  for(let k=body-1;k>=0;k--) {
    const cut=k?Math.min(4,k*.6):0, late=`style="animation-delay:${+(k*pace*.8).toFixed(3)}s"`;
    parts.push(`<g class="snake" ${late}><rect x="${edge-1+cut}" y="${322+cut}" width="${17-2*cut}" height="${16-2*cut}" rx="${k?5:6}" fill="${k?['#ffd58a','#ffb866','#ff9d58'][k%3]:'#fff1cc'}"/>`+
      (k?'':`<circle cx="${edge+10}" cy="327" r="1.9" fill="#061923"/><circle cx="${edge+10}" cy="333" r="1.9" fill="#061923"/>`)+'</g>');
  }
  parts.push('</g>');
  parts.push(text(62,471,'Weekly totals above  /  Daily contributions below',15));
  parts.push(text(830,471,'Less',15));
  colors.forEach((color,i)=>parts.push(`<rect x="${880+19*i}" y="458" width="15" height="14" rx="2" fill="${color}"/>`));
  parts.push(text(1002,471,'More',15),'</svg>');
  return parts.join('\n')+'\n';
}

export async function update() {
  const output=new URL('../../art/pass/activity.svg',import.meta.url);
  const keys=dates();
  const rows=await fetchCalendar(keys,process.env.GITHUB_TOKEN);
  const svg=render(rows);
  const before=readFileSync(output,'utf8');
  if(svg===before) return console.log('Calendar is current.');
  const temp=new URL('activity.tmp',output);
  writeFileSync(temp,svg);
  renameSync(temp,output);
  console.log('Updated calendar through '+keys.at(-1));
}

if (process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)) {
  update().catch(err=>{console.error('No update. '+err.message);process.exitCode=1;});
}
