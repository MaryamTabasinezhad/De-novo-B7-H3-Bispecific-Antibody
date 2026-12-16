"""Export the two 07_30 CSVs as a single offline results table."""
import csv,json
from pathlib import Path
out=Path('results/07_30_arm_a_rank')
tables=[list(csv.DictReader((out/f'07_30_{name}.csv').open())) for name in ('models','antibodies')]
for r in tables[0]:
    del r['Source']
html="""<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Arm A | AlphaFold 3 rankings</title>
<style>
body{font:16px system-ui;color:#143049;margin:3vw}h1{margin:0}p{max-width:95ch;line-height:1.5}
select,input{font:inherit;padding:8px;border:1px solid #8ca7b7;border-radius:5px;margin:0 10px 10px 0}
section{overflow:auto;max-height:63vh}table{border-spacing:0;white-space:nowrap;font:14px system-ui;font-variant-numeric:tabular-nums}
td,th{padding:9px 12px;text-align:right;border-bottom:1px solid #dae6ee}
thead th{position:sticky;top:0;background:#143049;color:white;z-index:2;cursor:pointer}
tbody th{text-align:left;position:sticky;left:0;background:#f1f6fa}
tr.good td,tr.good th{background:#dbf4e9}tbody tr:hover td{background:#fff2cf}
</style>
<h1>Arm A · AlphaFold 3</h1>
<p>Green indicates at least one clean hit in the row. Site rank prioritizes intended contacts. Metric rank averages ranks for Fv pLDDT, pTM, target ipTM, contact PAE and cross-seed RMSD. Lower ranks are better.</p>
<select id="mode"><option value="0">240 structures</option><option value="1">60 antibodies · medians</option></select>
<select id="filter"><option>All</option><option>Site hits</option><option>Clean hits</option></select>
<input id="query" placeholder="Find candidate"><b id="count"></b>
<section><table><thead id="head"></thead><tbody id="body"></tbody></table></section>
<p>Click a column heading to sort. Target ipTM is the higher chain-to-target score. PAE and RMSD are in Å. RMSD compares poses across seeds. These scores do not establish affinity.</p>
<script>
const tables=DATA, el=id=>document.getElementById(id);
let key='Site_rank',direction=1;
function draw(){
 const m=+el('mode').value,f=el('filter').selectedIndex,q=el('query').value.toLowerCase();
 const rows=tables[m].filter(r=>r.Candidate.toLowerCase().includes(q)&&(!f||+r[(f===1?'Hit':'Clean_hit')+(m?'s':'')]>0));
 const keys=Object.keys(tables[m][0]).filter(k=>k!=='Candidate'); keys.unshift('Candidate');
 rows.sort((a,b)=>direction*(isNaN(+a[key])||isNaN(+b[key])?a[key].localeCompare(b[key]):a[key]-b[key]));
 el('count').textContent=rows.length+' rows';
 el('head').innerHTML='<tr>'+keys.map(k=>'<th>'+k.replaceAll('_',' ')+(key===k?(direction===1?' ↑':' ↓'):'')+'</th>').join('')+'</tr>';
 Array.from(el('head').querySelectorAll('th')).forEach((t,i)=>t.onclick=()=>{direction=key===keys[i]?-direction:1;key=keys[i];draw()});
 el('body').innerHTML=rows.map(r=>'<tr class="'+(+(r.Clean_hit||r.Clean_hits)?'good':'')+'"><th>'+r.Candidate+'</th>'+keys.slice(1).map(k=>'<td>'+r[k]+'</td>').join('')+'</tr>').join('');
 document.querySelector('section').scrollTop=0;
}
el('mode').onchange=()=>{key='Site_rank';direction=1;draw()};
el('filter').onchange=el('query').oninput=draw;draw();
</script>"""
(out/'07_30_rankings.html').write_text(html.replace('DATA',json.dumps(tables,separators=(',',':'))))
