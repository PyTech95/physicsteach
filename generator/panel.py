"""Pages panel: one searchable list of every page the build wrote.

Written to site/panel/ (kept out of Google with noindex + robots.txt) and as a
stand-alone file, pages-panel.html, that opens anywhere.
"""
import json

TYPES = ["core", "course", "notes", "city", "city-course", "locality", "locality-course"]
TYPE_LABEL = ["Main page", "Course", "Chapter notes", "City", "City + course", "Area", "Area + course"]

TEMPLATE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>PhysicsTeach pages panel</title>
<style>
:root{--ink:#152040;--soft:#4A5573;--rule:#D3DEEA;--paper:#F5F7F4;--navy:#131F4A;--yellow:#F5D54A;--pen:#1D3FB0}
*{box-sizing:border-box}body{margin:0;font:16px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--ink);background:var(--paper)}
header{background:var(--navy);color:#fff;padding:1.4rem 1.25rem}
header h1{margin:0;font-size:1.6rem}header p{margin:.3rem 0 0;color:#CBD6F5}
main{max-width:1200px;margin:0 auto;padding:1.25rem}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(9.5rem,1fr));gap:.75rem;margin-bottom:1.25rem}
.tile{background:#fff;border:1.5px solid var(--rule);border-radius:12px;padding:.8rem .9rem;text-align:left;font:inherit;color:inherit;cursor:pointer}
.tile[aria-pressed=true]{border-color:var(--ink);background:var(--yellow)}
.tile b{display:block;font-size:1.6rem;line-height:1.1}.tile span{font-size:.9rem;color:var(--soft)}
.tile[aria-pressed=true] span{color:var(--ink)}
.bar{display:grid;grid-template-columns:1fr;gap:.6rem;margin-bottom:.9rem}
@media(min-width:760px){.bar{grid-template-columns:2fr 1fr 1fr}}
label{font-weight:600;font-size:.9rem;display:block;margin-bottom:.2rem}
input,select{width:100%;min-height:2.75rem;padding:.4rem .7rem;font:inherit;border:1.5px solid #8C99AE;border-radius:8px;background:#fff;color:var(--ink)}
input:focus,select:focus,button:focus-visible,a:focus-visible{outline:3px solid var(--pen);outline-offset:2px}
.meta{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:.6rem;margin:.4rem 0 .6rem;color:var(--soft)}
.pg button{min-height:2.5rem;padding:.3rem .9rem;border:1.5px solid var(--ink);border-radius:8px;background:#fff;font:inherit;font-weight:600;cursor:pointer;color:var(--ink)}
.pg button:disabled{opacity:.4;cursor:default}
.tw{overflow-x:auto;background:#fff;border:1.5px solid var(--rule);border-radius:12px}
table{width:100%;border-collapse:collapse;min-width:720px}
th,td{text-align:left;padding:.55rem .7rem;border-bottom:1px solid var(--rule);vertical-align:top;font-size:.95rem}
th{background:#EEF2F8;position:sticky;top:0}td.n,th.n{text-align:right;white-space:nowrap}
td a{color:var(--pen);word-break:break-all}td small{color:var(--soft)}
.empty{padding:1.5rem;text-align:center;color:var(--soft)}
</style></head><body>
<header><h1>PhysicsTeach pages panel</h1><p>Every page in the website, as a real file. __NOTE__</p></header>
<main>
<div class="tiles" id="tiles"></div>
<div class="bar">
<div><label for="q">Search title or address</label><input id="q" type="search" placeholder="e.g. koramangala neet"></div>
<div><label for="city">City</label><select id="city"><option value="">All cities</option></select></div>
<div><label for="sort">Sort</label><select id="sort"><option value="0">Site order</option><option value="1">Most words first</option><option value="2">Fewest words first</option></select></div>
</div>
<div class="meta"><span id="count"></span><span class="pg"><button id="prev" type="button">Previous</button> <span id="pos"></span> <button id="next" type="button">Next</button></span></div>
<div class="tw"><table><thead><tr><th class="n">#</th><th>Page</th><th>Type</th><th>City</th><th class="n">Words</th></tr></thead><tbody id="rows"></tbody></table><div class="empty" id="empty" hidden>No pages match. Clear the search or pick another type.</div></div>
</main>
<script>
var BASE="__BASE__",TYPES=__TYPES__,CITIES=__CITIES__,D=__DATA__;
var state={type:-1,city:"",q:"",sort:0,page:0},PER=100;
function $(id){return document.getElementById(id)}
function esc(s){return s.replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
var counts=TYPES.map(function(){return 0});D.forEach(function(r){counts[r[2]]++});
function tiles(){var h='<button class="tile" type="button" data-t="-1" aria-pressed="'+(state.type<0)+'"><b>'+D.length.toLocaleString()+'</b><span>All pages</span></button>';
TYPES.forEach(function(t,i){h+='<button class="tile" type="button" data-t="'+i+'" aria-pressed="'+(state.type===i)+'"><b>'+counts[i].toLocaleString()+'</b><span>'+t+'</span></button>'});$("tiles").innerHTML=h}
CITIES.forEach(function(c,i){if(!i)return;var o=document.createElement("option");o.value=i;o.textContent=c;$("city").appendChild(o)});
function rows(){var words=state.q.toLowerCase().split(/\s+/).filter(Boolean);
var r=D.filter(function(x){if(state.type>=0&&x[2]!==state.type)return false;if(state.city!==""&&x[3]!==+state.city)return false;
var hay=(x[0]+" "+x[1]).toLowerCase();for(var i=0;i<words.length;i++){if(hay.indexOf(words[i])<0)return false}return true});
if(state.sort===1)r=r.slice().sort(function(a,b){return b[4]-a[4]});if(state.sort===2)r=r.slice().sort(function(a,b){return a[4]-b[4]});return r}
function draw(){tiles();var r=rows(),pages=Math.max(1,Math.ceil(r.length/PER));if(state.page>=pages)state.page=pages-1;
var from=state.page*PER,h="";r.slice(from,from+PER).forEach(function(x,i){
h+='<tr><td class="n">'+(from+i+1)+'</td><td><a href="'+BASE+x[0]+'" target="_blank" rel="noopener">'+esc(x[1])+'</a><br><small>'+esc(x[0])+'</small></td><td>'+TYPES[x[2]]+'</td><td>'+(CITIES[x[3]]||"")+'</td><td class="n">'+x[4].toLocaleString()+'</td></tr>'});
$("rows").innerHTML=h;$("empty").hidden=r.length>0;$("count").textContent=r.length.toLocaleString()+" of "+D.length.toLocaleString()+" pages";
$("pos").textContent="Page "+(state.page+1)+" of "+pages;$("prev").disabled=state.page<=0;$("next").disabled=state.page>=pages-1}
$("tiles").addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;state.type=+b.getAttribute("data-t");state.page=0;draw()});
$("q").addEventListener("input",function(){state.q=this.value;state.page=0;draw()});
$("city").addEventListener("change",function(){state.city=this.value;state.page=0;draw()});
$("sort").addEventListener("change",function(){state.sort=+this.value;state.page=0;draw()});
$("prev").addEventListener("click",function(){state.page--;draw();window.scrollTo(0,0)});
$("next").addEventListener("click",function(){state.page++;draw();window.scrollTo(0,0)});
draw();
</script></body></html>
"""


def render(rows, cities, base, note):
    """rows: [path, title, type index, city index, words]"""
    return (TEMPLATE.replace("__DATA__", json.dumps(rows, ensure_ascii=False, separators=(",", ":")))
            .replace("__TYPES__", json.dumps(TYPE_LABEL)).replace("__CITIES__", json.dumps(cities, ensure_ascii=False))
            .replace("__BASE__", base).replace("__NOTE__", note))
