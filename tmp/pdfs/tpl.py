from pathlib import Path
import re,sys
s=(Path(sys.argv[1])/'tools/compare.tpl').read_text()
for sep in [' ','%20']:
 s=s.replace('An Introduction to the Finite Element Method'.replace(' ',sep),'Classical Mechanics'.replace(' ',sep))
s=s.replace('圖 13.4.7','圖 11.8')
s=re.sub(r'可輸入「頁.*?</div>',"可輸入「頁 382」「7.32′」「圖 11.8」「表 B.3」「題 8.19」。目錄頁次依新版更新，索引保留原書頁碼。點選索引數字可在新版 PDF 跳到相應段落。</div>",s)
s=re.sub('const chapters=.*','const chapters=data.sections;',s)
s=s.replace("if(!/^(Problem|Example|Box)/.test(label))","if(!label.startsWith('Problem'))").replace("if(n===1){","if(n===2)hit('留白',4);if(n===1){").replace(".value.replace(/[()",'''.value.replace(/[′’]/g,"'").replace(/[()''')
s=s.replace("原頁|例|題","原頁|題").replace("|box|example","").replace(",例:'example'","")
s=s.replace(".toLowerCase()===id).map(r=>r.slice(1));", """.toLowerCase()===id).map(r=>r.slice(1));
  if(!a.length)a=data.eqs.filter(r=>r[0].toLowerCase()===id+'a').map(r=>r.slice(1));""")
s=s[:s.index('  const key=')]+r'''  const key=type+id;
  a=data.figures.filter(r=>{
   const caption=r[0].toLowerCase().replace(/[()\s]/g,'');
   return caption===key || (type==='fig.' && (caption.replace(/[a-c]+$/,'')===key ||
     (caption==='fig.11.8bc' && ['11.8b','11.8c'].includes(id))));
  }).map(r=>[r[1],r[3]]);
'''+s[s.index(' }\n err.replaceChildren();'):]
s=s.replace("const h='#'+v","const h='#'+v").replace("Math.max(0,Number(q)||0)","Math.max(1,Math.floor(Number(q)||1))")
Path('tools/compare.tpl').write_text(s)
