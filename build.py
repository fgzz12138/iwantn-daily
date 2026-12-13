"""Build a self-contained index with the approved fallback and legacy routes."""
from pathlib import Path
import json
def read(path):return Path(path).read_text(encoding='utf8')
page=read('issue002.html')
page=page.replace('<title>', '<link rel="icon" href="/mark.svg"><meta name="referrer" content="no-referrer"><title>',1)
page=page.replace('每日简报 · 试读','每日简报</span><a href="#sop">SOP 知识库</a><a href="#skills">个人能力</a><span hidden>')
page=page.replace('class="k">FIELD NOTES','class="k" id="edition">FIELD NOTES').replace('class="meta">2026','class="meta" id="stamp">2026')
page=page.replace('<div class="hero">','''<div class="picker"><label>往期简报 <select id="editions" aria-label="选择早刊日期"></select></label><small role="status" id="state">核对最新一期…</small><button id="refresh">刷新</button></div><div class="hero">''')
page=page.replace('#brief','#team').replace('id="brief"','id="team"').replace('#news">开始阅读','#daily">开始阅读')
page=page.replace('<a class="active" href="#news">','''<a href="#daily"><small>每日动态</small>技术快读</a><div id="autoLinks" hidden><a href="#exercise"><small>Linux 与机房</small>现场练习</a><a href="#english"><small>交接</small>英文回报</a></div><div class="original"><a href="#news">''').replace('</aside>','</div></aside>')
page=page.replace('<article>','<article><div id="daily"></div><div class="original">').replace('</article>','</div></article>')
page=page.replace('IWANTN　/　002　·　教学示例，不计入个人 SOP 或能力评估','IWANTN　·　AI 辅助整理，事实以原文为准。模拟练习不计入个人评估。')
page=page.replace('</style>','''
[hidden]{display:none!important}.bar a:not(.brand){font-size:14px}.bar span{color:var(--g)}
.picker,.srow{display:flex;align-items:center;gap:10px;flex-wrap:wrap;justify-content:space-between}
.picker{font-size:14px;margin-bottom:20px}.picker button,.srow button{padding:4px 10px;font-size:14px}.picker small{margin-left:auto}
select{font:inherit;background:var(--panel);color:var(--fg);border:1px solid var(--line);padding:5px;border-radius:7px}
.coverLab{min-width:0;overflow-wrap:anywhere;border:1px solid #334844}
#daily,#exercise,#english{scroll-margin-top:6px}
article,.hero{overflow-wrap:anywhere}.hero>div{min-width:0}article a{overflow-wrap:anywhere}
@media(max-width:850px){aside>div:not(.k){display:contents}.bar{gap:16px}}@media(max-width:640px){.picker{gap:7px}.picker small{order:4;width:100%;margin-left:0}.bar span{display:none}.bar{gap:12px}.bar a:not(.brand),.bar button{font-size:13px}.bar button{padding:5px}.hero a{font-size:14px}.brand{font-size:16px}.row{margin-top:14px;margin-bottom:10px}.srow{gap:6px}.srow .k{font-size:12px}}
@media(max-width:390px){.bar{gap:8px}.brand svg{width:21px}.bar a:not(.brand),.bar button{font-size:12px}.brand{font-size:15px}.bar button{padding:4px}.bar{height:auto;min-height:55px;flex-wrap:wrap}}
</style>''')
page=page.split("const links=[...document.querySelectorAll('aside a')]")[0]
page=page.replace('<script>', '<script id="starter" type="application/json">'+read('editions/2026-12-13.json').replace('<',r'\u003c')+'</script><script>',1)
page+= '\n'+read('reader.js')+'\n</script></body></html>\n'
Path('index.html').write_text(page,encoding='utf8',newline='\n')
