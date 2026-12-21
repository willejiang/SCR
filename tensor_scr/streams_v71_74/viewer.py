import csv,json
from pathlib import Path
data={}
for k in ['repeat','dense','swap']:
    with open(k+'.tsv',encoding='utf-8-sig') as f:data[k]=list(csv.DictReader(f,delimiter='\t'))
assert all(len(v)==513 for v in data.values())
Path('VIEW.html').write_text("""<!doctype html><html lang=zh><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>双箱记忆回放</title>
<style>body{background:#f5f6f4;color:#183238;font:16px/1.6 system-ui;margin:4vh auto;padding:0 5%;max-width:940px}section{border-radius:15px;padding:16px 24px;background:white;margin:15px auto}button,select{padding:8px 12px;border:1px solid #b7c9c7;border-radius:8px;background:white;font:inherit;cursor:pointer}input{width:100%;accent-color:#086962}small{color:#547077}article{padding:12px;border-bottom:1px solid #eee;display:grid;grid-template-columns:minmax(125px,31%) auto;gap:6px}.bad{color:#993729;background:#fff2eb}.good{color:#156457}strong{font-size:20px}p{margin:6px 0}</style>
<small>SCR　/　v71–74　·　固定留出第 1 题　·　种子 7001</small><h1>同一条观测，记忆发生了什么？</h1>
<section><select id="flow"><option value=repeat>重复正确旧事实</option><option value=dense>重量持续变化</option><option value=swap>交换传感器后称重</option></select>
<button onclick="go(0)">初态</button> <button onclick="go(first())">查看首组首次出错</button> <button onclick="go(512)">终点</button>
<input id="step" type=range min=0 max=512 value=89>
<button onclick="go(+bar.value-1)">上一步</button> <strong id="tick"></strong> <button onclick="go(+bar.value+1)">下一步</button>
<p id="fact"></p></section><section id="cards"></section>
<small>每行依次为传感器编号、重量、轻重判断、优先方和行动。橙色表示至少一项不符。所有文字均来自保存的字段预测，未重新推理。单题不能代表总体效果。独立窗口与连续模型的历史和训练预算不同。</small>
<script>const db="""+json.dumps(data,ensure_ascii=False)+""",names={v70:'v70 原模型',cont:'继续短链训练',idem:'幂等约束',local:'局部更新',long:'12 步训练',combo:'三项组合',joint:'联合写入',split:'分离绑定',history:'历史 Z 注意力',tokens:'包内字段注意力',window:'独立 Token 窗口'};
const f=document.querySelector('#flow'),bar=document.querySelector('#step');function first(){let key=f.value=='swap'?'joint':'v70';let t=db[f.value].findIndex(r=>r[key]!=r['应有']);return t<0?512:t}
function go(i){bar.value=i;let r=db[f.value][bar.value];document.querySelector('#tick').textContent='第 '+bar.value+' / 512 步　'+r['输入'];document.querySelector('#fact').textContent='应有　'+r['应有'];document.querySelector('#cards').innerHTML=Object.keys(names).filter(k=>k in r).map(k=>'<article class="'+(r[k]==r['应有']?'good':'bad')+'"><b>'+names[k]+'</b><span>'+r[k]+'</span></article>').join('')}
bar.oninput=()=>go(bar.value);f.onchange=()=>go(f.value=='swap'?1:first());go(89)</script></html>""",encoding='utf8')
