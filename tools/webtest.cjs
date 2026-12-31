const fs=require('fs'),vm=require('vm'),assert=require('node:assert/strict');
const html=fs.readFileSync('compare.html','utf8'),code=html.split('<script>')[1].split('</script>')[0];
class Element{
 constructor(){this.style={};this.items=[]}
 add(v){this.items.push(v)}
 append(v){this.add(v)}
 replaceChildren(){this.items=[]}
 scrollTo(){}
}
const map={};
const sandbox={location:{hash:''},document:{getElementById:k=>map[k]??=new Element,createElement:()=>new Element,documentElement:{style:{setProperty(){}}}},Option:class {constructor(label,value){this.label=label;this.value=value}},window:{}};
vm.runInNewContext(code,sandbox);
function go(value){
 sandbox.document.getElementById('tag').value=value;
 map.search.onsubmit({preventDefault(){}});
 if(map.error.items.length>0)return map.error.items.length;
 sandbox.window.onhashchange();
 return sandbox.location.hash
}
for(let i=1;i<=647;i++){
 sandbox.location.hash='#'+i;
 sandbox.window.onhashchange();
 assert(fs.existsSync(map.old.src)&&fs.existsSync(map.new.src));
 assert.equal(map.scan.value,i)
}
for (const [x,expected] of Object.entries({'頁 382':'#391','7.32′':2,'圖 11.8':2,'圖 11.8(c)':'#510','圖 11.10(a)':'#512','圖 11.10b':'#513','表 B.3':'#619','題 8.19':'#373','題圖 12.5':'#565','頁 ix':'#7','9.14':'#381','節 7.2':'#289','圖 5.11':'#230','式 (12.81c)':'#555','頁 622':'#631','頁 638':'#647'})) {
 map.error.items=[]; map.error.textContent='';
 const result=go(x);
 assert(!map.error.textContent.includes('查無'),x);
 assert.equal(typeof result==='string'?result.split('/')[0]:result,expected,x);
}
assert.equal(map.graph.items.length,165);
assert.equal(map.section.items.length,22);
for (const opt of map.graph.items.slice(1)) {
 map.graph.onchange({target:opt});
 sandbox.window.onhashchange();
 assert.equal(sandbox.location.hash,'#'+opt.value);
 assert(fs.existsSync(map.old.src)&&fs.existsSync(map.new.src));
}
console.log('OK: 647 scans, 164 illustration and table entries, 22 navigation entries, 16 queries.');
