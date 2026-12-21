import json,re
def make(S,title,out):
    tpl=open('qudrat-1-show.html').read()
    data='var Q='+json.dumps(S,ensure_ascii=False)+';'
    tpl=re.sub(r'var Q=\[.*?\];\n?',lambda m:data+'\n',tpl,count=1,flags=re.S)
    tpl=tpl.replace("var LET=['A','B','C','D']","var LET=['أ','ب','ج','د']")
    tpl=tpl.replace('<title>عرض اختبار القدرات الكمي الورقي ١</title>','<title>'+title+' — القدرات الكمي</title>').replace('<h1>اختبار القدرات الكمي الورقي ١</h1>','<h1>القدرات الكمي | '+title+'</h1>').replace('content="القدرات الورقي ١"','content="'+title+'"')
    tpl=tpl.replace('<h2>انتهت الأسئلة 🌟</h2><p>أحسنتنّ يا موهوبات! راجعن الأسئلة التي أخطأتنّ فيها.</p>','<h2>انتهى درس '+title+' 🌟</h2><p>أحسنتنّ يا موهوبات!</p>')
    extra_css='''#dots{flex-wrap:wrap;gap:5px}#dots i{width:11px;height:11px}#dots i.sk{border-radius:3px;background:#f0b429}
    #f img{max-width:100%;max-height:calc(var(--s,1)*42vh);display:block;margin:0 auto;background:#fff;border-radius:16px;padding:8px}
    #lay.side #f img{max-height:calc(var(--s,1)*55vh)}
    .op{cursor:pointer}.op.bad{border-color:#d33;background:#fdeaea;animation:shk .4s}.op.bad b{background:#d33;color:#fff}
    @keyframes shk{20%,60%{transform:translateX(-10px)}40%,80%{transform:translateX(10px)}}
    .op.ok{animation:pop .45s}@keyframes pop{50%{transform:scale(1.06)}}
    #sk{display:none;max-width:1100px;margin:6vh auto 0;background:#fff;border-radius:34px;padding:1.2em 1.4em;box-shadow:0 20px 60px rgba(91,47,176,.18);border-top:14px solid var(--pri)}
    #sk h2{margin:0 0 .4em;color:var(--pri);font-size:clamp(30px,3.4vw,56px)}#sk div{font-size:clamp(24px,2.5vw,40px);font-weight:700;line-height:1.8}#sk b{color:#c2185b}
    #tag:empty{display:none}
.m.fx>span{margin:0 .14em}.exq{text-align:center;margin:.25em 0;color:#4a22a3;background:#fff;border-radius:18px;padding:.15em .4em}
    '''
    tpl=tpl.replace('</style>',extra_css+'</style>',1)
    tpl=tpl.replace('<div id="end">','<div id="sk"><h2></h2><div></div></div><div id="end">')
    # go(): handle skill slides; tag text; click to answer
    tpl=tpl.replace("i=k;$('qa').style.display='';$('end').style.display='none';var q=Q[i];",
     "i=k;$('end').style.display='none';var q=Q[i];if(q.s){$('qa').style.display='none';$('sk').style.display='block';$('sk').querySelector('h2').innerHTML=q.s;$('sk').querySelector('div').innerHTML=q.r;$('cnt').textContent=q.s.split(':')[0];$('show').disabled=true;$('nx').disabled=false;$('pv').disabled=i===0;dots();window.scrollTo(0,0);return}$('sk').style.display='none';$('qa').style.display='';")
    tpl=tpl.replace("$('cnt').textContent='السؤال '+(i+1)+' من '+N;$('tag').textContent='';","$('cnt').textContent='السؤال '+AN(QN[i])+' من '+AN(QT);$('tag').textContent=q.t||'';")
    tpl=tpl.replace("if(shown[i])reveal();dots();fit();","[].forEach.call(document.querySelectorAll('.op'),function(e){e.onclick=function(){if(shown[i])return;if(+e.dataset.j===q.a)reveal();else e.className='op bad'}});if(shown[i])reveal();dots();fit();")
    tpl=tpl.replace("$('qa').style.display='none';$('end').style.display='block';","$('qa').style.display='none';$('sk').style.display='none';$('end').style.display='block';")
    tpl=tpl.replace("var LET=['أ','ب','ج','د'],i=0,shown=[],N=Q.length;","var LET=['أ','ب','ج','د'],i=0,shown=[],N=Q.length,QN=[],QT=0;Q.forEach(function(q,k){if(!q.s)QN[k]=++QT});function AN(x){return String(x).replace(/[0-9]/g,function(d){return '٠١٢٣٤٥٦٧٨٩'[d]})}")
    tpl=tpl.replace("e.className=(k===i?'on':(shown[k]?'seen':''));","e.className=(k===i?'on':(shown[k]?'seen':(Q[k].s?'sk':'')));")
    # skill slides in keyboard: space goes next
    tpl=tpl.replace("if(i<N&&!shown[i])reveal();else go(i+1)","if(i<N&&!shown[i]&&!Q[i].s)reveal();else go(i+1)")
    key='kammi-pos-'+out
    tpl=tpl.replace("go(0);\n</script>","var KEY="+json.dumps(key)+";var st=0;try{st=+localStorage.getItem(KEY)||0}catch(e){}if(/[?&]start/.test(location.search))st=0;if(st>=N)st=0;go(st);\n</script>")
    tpl=tpl.replace("i=k;$('end').style.display='none';","i=k;try{localStorage.setItem(KEY,k)}catch(e){}$('end').style.display='none';")
    tpl=tpl.replace('<div id="top"><h1>','<div id="top"><a href="kammi.html" style="color:#fff;text-decoration:none;font-size:1.6em;margin-left:14px" title="لوحة الأقسام">⌂</a><h1>')
    tpl=re.sub(r"document\.addEventListener\('keydown',function\(ev\)\{if\(ev\.key==='ArrowLeft'.*?\}\}\);",lambda m:"document.addEventListener('keydown',function(ev){var k=ev.key;var fwd=function(){if(i<N&&!shown[i]&&!Q[i].s)reveal();else go(i+1)};if(k==='PageDown'||k===' '||k==='Enter'||k==='ArrowDown'){ev.preventDefault();fwd()}else if(k==='PageUp'||k==='ArrowUp'){ev.preventDefault();go(i-1)}else if(k==='ArrowLeft'){ev.preventDefault();go(i+1)}else if(k==='ArrowRight'){ev.preventDefault();go(i-1)}else if(k==='F5'||(k==='Escape'&&false)){ev.preventDefault();$('fs').click()}else if(k==='b'||k==='B'||k==='.'||k==='ب'){ev.preventDefault();var d=document.getElementById('blk');if(!d){d=document.createElement('div');d.id='blk';d.style.cssText='position:fixed;inset:0;background:#000;z-index:99';d.onclick=function(){d.remove()};document.body.appendChild(d)}else d.remove()}});",tpl,count=1,flags=re.S)
    tpl=tpl.replace("function dots(){","function dots(){try{localStorage.setItem(KEY+'-l',$('cnt').textContent)}catch(e){}",1)
    open(out,'w').write(tpl)
    print(out,len(S),sum(1 for s in S if 'q' in s))

