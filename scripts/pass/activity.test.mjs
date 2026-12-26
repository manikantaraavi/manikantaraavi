import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {board,draw} from './snake.mjs';
import {dates,fetchCalendar,fromAPI,fromPublicHTML,crawl,login,normalize,render,summarize} from './activity.mjs';

const keys=dates(Date.parse('2025-02-27T13:35:00Z'));
const rows=keys.map((date,i)=>({date,contributionCount:i>=6 && i<9?i:0}));
const input={data:{user:{login,contributionsCollection:{contributionCalendar:{weeks:[{contributionDays:rows}]}}}}};
const normalized=normalize(rows,keys);
const read=file=>readFileSync(new URL('../../'+file,import.meta.url),'utf8');

test('52 complete weeks, last day is yesterday, leap day included',()=>{
  assert.equal(keys.length,364);
  assert.equal(keys.at(-1),'2025-02-26');
  assert.ok(keys.includes('2024-02-29'));
  assert.equal(new Set(keys).size,364);
});
test('streak across week boundaries and correct totals',()=>{
  const {total,active,longest,peak,weeks}=summarize(fromAPI(input,keys));
  assert.deepEqual([total,active,longest,peak],[21,3,3,15]);
  assert.equal(weeks.length,52);
  assert.deepEqual(weeks.slice(0,2),[6,15]);
  assert.deepEqual(normalize([...rows].reverse(),keys),normalized);
});
test('invalid or partial responses cannot clear a previous graph',()=>{
  for(const bad of [rows.slice(1),[...rows,rows[0]],[{...rows[0],contributionCount:-1},...rows.slice(1)]])
    assert.throws(()=>normalize(bad,keys));
  assert.throws(()=>fromAPI({...input,errors:[{}]},keys));
  assert.throws(()=>fromPublicHTML('<html>retry later</html>',keys));
});
test('anonymous HTML route validates every day and never gets credentials',async()=>{
  const html=rows.map(({date,contributionCount:c},i)=>
    `<td data-date="${date}" id="c-${i}"></td><tool-tip for="c-${i}">${c||'No'} contributions on test day</tool-tip>`).join('\n');
  const actual=await fetchCalendar(keys,undefined,async(url,opts)=>{
    assert.equal(opts.headers.Authorization,undefined);
    assert.equal(new URL(url).hostname,'github.com');
    return {ok:true,text:async()=>html};
  });
  assert.deepEqual(actual,normalized);
});
test('repository token only goes to the GitHub GraphQL endpoint',async()=>{
  const actual=await fetchCalendar(keys,'unit-test',async(url,opts)=>{
    assert.equal(url,'https://api.github.com/graphql');
    assert.equal(opts.headers.Authorization,'Bearer unit-test');
    assert.equal(opts.redirect,'error');
    assert.equal(JSON.parse(opts.body).variables.end,keys.at(-1)+'T23:59:59Z');
    return {ok:true,json:async()=>input};
  });
  assert.deepEqual(actual,normalized);
});
test('zero, sparse and full years render stable SVGs with all days present',()=>{
  for(const sample of [normalized,normalized.map(d=>({...d,count:0})),normalized.map(d=>({...d,count:1}))]){
    const svg=render(sample);
    assert.equal((svg.match(/<title>\d{4}-/g)||[]).length,364);
    assert.doesNotMatch(svg,/Infinity|NaN|undefined|DEMO DATA/);
    assert.match(svg,/prefers-reduced-motion/);
    assert.equal(render(sample),svg);
  }
  assert.equal(summarize(normalized.map(d=>({...d,count:1}))).longest,364);
  assert.match(render(normalized,{demo:true}),/DEMO DATA/);
});
test('the snake moves one square at a time and eats every active day once',()=>{
  for(const sample of [normalized,normalized.map(d=>({...d,count:0})),normalized.map((d,i)=>({...d,count:i%3?0:2})),normalized.map(d=>({...d,count:1}))]){
    const {path,eaten}=crawl(sample);
    assert.equal(eaten.size,sample.filter(d=>d.count).length);
    for(let i=1;i<path.length;i++) assert.equal(Math.abs(path[i][0]-path[i-1][0])+Math.abs(path[i][1]-path[i-1][1]),1);
    assert.ok(path.every(([,r])=>r>=0&&r<7) && path[0][0]<-7 && path.at(-1)[0]>51+6);
  }
});
test('the name snake is drawn from the script and eats every square',()=>{
  assert.equal(read('art/pass/snake.svg').replaceAll('\r\n','\n'),draw());
  assert.equal(crawl(board(),9).eaten.size,board().filter(c=>c.count).length);
});
test('public profile uses tag-free Markdown with working local files',()=>{
  const md=read('Readme.md');
  assert.doesNotMatch(md,/<\/?[a-zA-Z]|<!--|shields\.io|badgen\.net/);
  const assets=Array.from(md.matchAll(/\]\((art\/pass\/[^)]+)\)/g),m=>m[1]);
  assert.deepEqual(assets,['art/pass/ride.svg','art/pass/wins.svg','art/pass/snake.svg','art/pass/band.svg']);
  for(const file of assets){
    if(file.endsWith('.png')) {
      const bytes=readFileSync(new URL('../../'+file,import.meta.url));
      assert.ok(bytes.length<1000000);
      assert.equal(bytes.readUInt32BE(16),500);
      assert.equal(bytes.readUInt32BE(20),500);
    } else {
      const svg=read(file);
      assert.match(svg,/^<svg\b[\s\S]*<\/svg>\s*$/);
      assert.doesNotMatch(svg.replace(/data:image\/(?:jpeg|png);base64,[^"]+/g,"embedded"),/<script|<foreignObject|DEMO DATA|href="https?:|NaN|undefined/);
    }
  }
});
