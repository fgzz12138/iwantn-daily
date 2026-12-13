(()=>{
const el=id=>document.getElementById(id);
const legacy=()=>['#sop','#skills','#001'].includes(location.hash);
const classic=legacy();
function switchView(hash){
 const route=new URL(location.href);
 route.searchParams.set('reader',classic?'daily':'classic');
 route.hash=hash;
 if(route.search===location.search)route.searchParams.delete('reader');
 location.assign(route.href)
}
addEventListener('hashchange',()=>{if(classic!==legacy())switchView(location.hash)});
document.addEventListener('click',event=>{
 const link=event.target.closest('a[href^="#"]');
 if(!link||event.button||event.ctrlKey||event.metaKey||event.altKey||event.shiftKey)return;
 if(classic!==['#sop','#skills','#001'].includes(link.hash)){
  event.preventDefault();switchView(link.hash)
 }
},true);
if(classic){
 document.querySelector('style').remove();
 document.body.replaceChildren();
 const root=document.createElement('div');root.id='root';document.body.append(root);
 const css=document.createElement('link');css.rel='stylesheet';css.href='/assets/index-DafZ5H2H.css';document.head.append(css);
 const script=document.createElement('script');script.type='module';script.src='/assets/index-By6HPK9P.js';document.body.append(script);
 return;
}
const read=(key,def)=>{try{return JSON.parse(localStorage.getItem('iwantn.'+key))??def}catch{return def}};
const save=(key,val)=>{try{localStorage.setItem('iwantn.'+key,JSON.stringify(val));return true}catch{return false}};
function theme(on){document.body.classList.toggle('light',on);el('mode').textContent=on?'切换深色':'切换浅色'}
theme(read('light',false));el('mode').onclick=()=>{const on=!document.body.classList.contains('light');theme(on);save('light',on)};
const base='https://raw.githubusercontent.com/fgzz12138/iwantn-daily/main/';
const fmt=new Intl.DateTimeFormat('en-CA',{timeZone:'Australia/Sydney',year:'numeric',month:'2-digit',day:'2-digit',hourCycle:'h23',hour:'2-digit'});
function cutoff(now=new Date()){
 const {year,month,day,hour}=Object.fromEntries(fmt.formatToParts(now).map(x=>[x.type,x.value]));
 return new Date(Date.UTC(+year,+month-1,+day-(+hour<8?1:0))).toISOString().slice(0,10)
}
const start='2026-12-13',seed=JSON.parse(el('starter').textContent);
const make=(tag,txt,cls)=>{const obj=document.createElement(tag);if(txt)obj.textContent=txt;if(cls)obj.className=cls;return obj};
const p=(label,body)=>{const obj=make('p');obj.append(make('strong',label+'　'),document.createTextNode(body));return obj};
const button=(title,act)=>{const b=make('button',title);b.onclick=act;return b};
const external=(txt,href)=>{const a=make('a',txt);if(new URL(href).protocol!=='https:')throw Error('link');a.href=href;a.target='_blank';a.rel='noreferrer noopener';return a};
const sources=(...as)=>{let node=make('div','','tags');node.append(...as);return node};
const validDate=d=>typeof d==='string'&&/^\d{4}-\d\d-\d\d$/.test(d)&&d>=start;
function valid(x){
 if(!x||!validDate(x.date)||!Number.isInteger(x.number)||!Array.isArray(x.stories)||!x.stories.length||x.stories.length>2)return false;
 if(!x.stories.every(s=>['headline','title','summary','explain','onsite','url','source','date','topic','question'].every(k=>typeof s[k]==='string'&&s[k].length>0&&s[k].length<550)&&/^https:\/\/[a-z0-9.-]+\//i.test(s.url)))return false;
 if(x.date===start)return true;
 const l=x.lab;
 return l&&['title','task','cmd','why','ref','video'].every(k=>typeof l[k]==='string')&&/^https:\/\//.test(l.video)&&/^https:\/\//.test(l.ref)&&[0,1].includes(l.first)&&['samples','notes','choices','english'].every(k=>Array.isArray(l[k])&&l[k].length===2&&l[k].every(z=>typeof z==='string'))
}
async function get(path){
 const r=await fetch(base+path,{referrerPolicy:'no-referrer',credentials:'omit',cache:'no-store',signal:AbortSignal.timeout(10000)});
 if(!r.ok)throw Error('network');
 const text=await r.text();if(text.length>500000)throw Error('size');return JSON.parse(text)
}
const dates=el('editions'),status=el('state'),daily=el('daily'),hero=document.querySelector('.hero'),original=hero.cloneNode(true);
const titleOf=i=>'第 '+String(i.number).padStart(3,'0')+' 期';
let selected='',view='',latest='',sequence=0,available=new Set([start]),all=new Map([[start,seed]]);
function include(feed){
 for(const d of feed.dates||[])if(validDate(d))available.add(d);
 for(const i of feed.recent||[])if(valid(i)){all.set(i.date,i);available.add(i.date)}
}
function menu(){
 const current=cutoff();dates.replaceChildren(new Option('最新一期',''));
 for(let day of [...available].filter(d=>d<=current).sort().reverse())dates.add(new Option(day,day));
 dates.add(new Option('第 001 期 · 从光纤看网络','001'));dates.value=selected;
}
function story(s,n,i){
 const a=make('section'),row=make('div','','srow'),key='daily.'+i.date+'.'+n;
 row.append(make('div',s.topic+'　/　'+s.source+'　·　'+s.date,'k'));
 const b=button('',()=>{if(save(key,!read(key,false)))bookmark();else b.textContent='本机未保存'});
 function bookmark(){const active=read(key,false);b.textContent=active?'★ 已收藏':'☆ 收藏';b.setAttribute('aria-pressed',String(active))}
 bookmark();row.append(b);a.append(row,make('h2',s.headline),p('速读',s.summary),p('新手解读',s.explain));
 const note=p('现场关联',s.onsite);note.className='note';a.append(note);
 const more=make('details');more.append(make('summary','带着问题读原文'),make('p',s.question),sources(external(s.title,s.url)));
 a.append(more,sources(external(s.source+' 原文',s.url)));return a
}
function section(k,title){const node=make('section');node.append(make('div',k,'k'),make('h2',title));return node}
function practice(l){
 const pane=section('实操　/　交互练习',l.title);pane.id='exercise';pane.append(make('p',l.task));
 const board=make('div','','panel'),buttons=make('div','','tabs'),box=make('div','','lab'),out=make('pre'),explain=make('div','','answer'),opts=make('div','','options'),hint=make('p');
 const language=section('工具与协作　/　现场英语','怎么向技术团队回报？');language.id='english';
 const copy=button('复制英文示例',async()=>{try{await navigator.clipboard.writeText(hint.textContent);copy.textContent='已复制'}catch{copy.textContent='请选中上方文字手动复制'}});copy.className='copy';hint.lang='en';language.append(hint,copy);
 const choose=i=>{[...buttons.children].forEach((b,j)=>b.setAttribute('aria-pressed',String(j===i)));out.textContent='$ '+l.cmd+'\n\n'+l.samples[i];hint.textContent=l.english[i];copy.textContent='复制英文示例';explain.textContent='';opts.replaceChildren();l.choices.forEach((c,j)=>{const btn=button(c,()=>{[...opts.children].forEach(b=>b.setAttribute('aria-pressed',String(btn===b)));explain.textContent=(i===j?'判断正确。':'再核对一下输出。')+l.notes[i]});opts.append(btn)})};
 buttons.append(button('现场 A',()=>choose(0)),button('现场 B',()=>choose(1)));explain.setAttribute('role','status');out.setAttribute('aria-live','polite');
 box.append(make('small','模拟终端　·　只读教学示例'),out);board.append(buttons,box,make('h3','哪一种判断符合这份输出？'),opts,explain);choose(l.first);
 const details=make('details');details.append(make('summary','看懂命令和判断依据'),make('p',l.why),sources(external('命令参考',l.ref)));
 pane.append(board,details,sources(external('参考手册',l.ref),external(l.video.includes('learnlinux')?'视频 · Linux 网络基础':l.video.includes('yFSDB')?'视频 · 机房探访':'视频 · 网卡状态',l.video)));return [pane,language]
}
function draw(i){
 if(!valid(i))throw Error('data');
 const starter=i.date===start;
 const blocks=i.stories.map((s,n)=>story(s,n,i));if(!starter)blocks.push(...practice(i.lab));
 daily.replaceChildren(...blocks);view=i.date;
 document.querySelectorAll('.original').forEach(a=>a.hidden=!starter);
 el('autoLinks').hidden=starter;
 el('edition').textContent='FIELD NOTES　/　'+String(i.number).padStart(3,'0');
 el('stamp').textContent=i.date+'　·　悉尼早刊　·　约 '+(starter?9:6)+' 分钟';
 document.title='IWANTN · '+titleOf(i)+' · '+i.stories[0].headline;
 if(starter){hero.replaceChildren(...original.cloneNode(true).childNodes)}
 else{
   const cover=make('div'),lead=i.stories[0];cover.append(make('div','AI INFRASTRUCTURE　/　'+lead.topic,'k'),make('h1',lead.headline),make('p','今天的现场练习　'+i.lab.title));
   for(const [title,id] of [['开始阅读 ↓','#daily'],['直接做练习 ↘','#exercise']]){const a=make('a',title,id==='#daily'?'':'alt');a.href=id;cover.append(a)}
   const desk=make('div','','lab coverLab');desk.append(make('small','FIELD LAB　/　模拟终端'),make('pre','$ '+i.lab.cmd+'\n\n'+i.lab.samples[i.lab.first]),make('small','先找一条能支持判断的证据。'));
   hero.replaceChildren(cover,desk);
 }
 refresh()
}
function refresh(){
 const end=document.documentElement.scrollHeight-innerHeight;
 el('meter').style.width=(end>0?Math.min(100,100*scrollY/end):0)+'%';
 const links=[...document.querySelectorAll('aside a')].filter(a=>a.getClientRects().length);
 let index=0;links.forEach((a,i)=>{if(document.querySelector(a.hash)?.getBoundingClientRect().top<150)index=i});
 if(scrollY>=end-3)index=links.length-1;links.forEach((a,i)=>a.classList.toggle('active',i===index))
}
async function update(manual=false){
 const id=++sequence;
 let offline=false;
 if(!selected){
   try{const feed=await get('feed.json');if(id!==sequence)return;if(!Array.isArray(feed.recent)||!feed.recent.every(valid))throw Error('format');include(feed);save('daily.feed',feed)}
   catch{offline=true}
 }
 if(id!==sequence)return;
 menu();
 latest=[...all.keys()].filter(d=>d<=cutoff()).sort().pop()||start;
 const d=selected||latest;
 try{
   const item=all.get(d)||await get('editions/'+d+'.json');
   if(id!==sequence)return;
   if(item.date!==d||d>cutoff()||!valid(item))throw Error('date');
   if(view!==d||manual||(!offline&&view===start&&item.stories[0].headline!==seed.stories[0].headline))draw(item);
   all.set(d,item);
   status.textContent=selected?'正在阅读往期':offline?'暂时无法连接，保留已加载内容':d<cutoff()?'新一期尚未就绪，保留上期':'已更新 · 每天 08:00 悉尼时间';
   if(manual)window.scrollTo(0,0)
 }catch{status.textContent='本期暂时无法读取，已保留原内容';selected='';dates.value=''}
}
dates.onchange=()=>{if(dates.value==='001'){switchView('#001');return}selected=dates.value;update(true)};
el('refresh').onclick=()=>{selected='';update(true)};
try{include(read('daily.feed',{}))}catch{}
menu();draw(all.get([...all.keys()].filter(x=>x<=cutoff()).sort().pop())||seed);
update();
let last=cutoff();
function tick(){if(document.hidden||selected)return;const now=cutoff();if(now!==last||view<now){last=now;update()}}
setInterval(tick,60000);document.addEventListener('visibilitychange',tick);
addEventListener('scroll',refresh,{passive:true});addEventListener('resize',refresh);document.addEventListener('toggle',refresh,true);
})();
