import json
exec(open(__import__('os').path.join(__import__('os').path.dirname(__file__),'words.py')).read())
G = {"planet": ["Mercury","Venus","Earth","Mars","Jupiter","Saturn","Uranus","Neptune","Mercury and Venus","Uranus and Neptune"],
     "dwarf": ["Ceres","Eris","Haumea","Pluto","Makemake"], "person": ["Aristotle","Ptolemy","Copernicus","Kepler","Galileo"],
     "obj": ["meteorite","meteor","meteoroid","comet","star"], "shape": ["spiral","elliptical","irregular","square"],
     "num": ["13.7 billion","4.6 billion","100 billion","200 million"]}
def grp(a):
    for k,v in G.items():
        if a in v: return k
    raise Exception(a)
FF = [[q,a,grp(a)] for q,a in F]
DECOY = ["หลุมดำ","สุริยุปราคา","จันทรุปราคา","แสงเหนือ","ความเร็วแสง","กล้องจุลทรรศน์","ฤดูกาล","แรงเสียดทาน","พลังงานแสงอาทิตย์",
         "ดาวเทียมสื่อสาร","ปีแสง","ขั้วโลก","เส้นศูนย์สูตร","น้ำขึ้นน้ำลง","คลื่นแม่เหล็กไฟฟ้า"]
html = r'''<!DOCTYPE html>
<html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="ศัพท์วิทย์สากล">
<title>ศัพท์วิทย์สากล</title>
<style>
:root{--bg:#f7f5f0;--card:#fff;--ink:#222;--mute:#6b6b6b;--line:#ddd6c8;--acc:#5b4bb7;--ok:#1e8449;--okbg:#e6f4ea;--bad:#b03a2e;--badbg:#fbe9e7;--mainfg:#fff;--tile:#f1ece2}
@media (prefers-color-scheme:dark){:root{--bg:#15171a;--card:#212428;--ink:#eee;--mute:#a7a7a7;--line:#3a3e44;--acc:#a99cff;--ok:#6fd38f;--okbg:#1d3326;--bad:#ff8a7a;--badbg:#3a2220;--mainfg:#15121f;--tile:#2a2d31}}
*{box-sizing:border-box} body{margin:0;background:var(--bg);color:var(--ink);font-family:-apple-system,"Sarabun","Noto Sans Thai",sans-serif;font-size:18px;line-height:1.55;-webkit-text-size-adjust:100%}
main{max-width:640px;margin:0 auto;padding:16px 16px 60px} h1{font-size:24px;margin:8px 0 4px}
.mute{color:var(--mute);font-size:15px} .card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px;margin:12px 0}
button{font:inherit;color:inherit;cursor:pointer}
.btn{display:block;width:100%;padding:14px;border-radius:12px;border:1px solid var(--line);background:var(--card);margin:8px 0;text-align:left}
.btn.main{background:var(--acc);color:var(--mainfg);border-color:var(--acc);text-align:center;font-weight:600} .btn small{display:block;color:var(--mute);font-size:14px}
.top{display:flex;justify-content:space-between;align-items:center} .chip{padding:6px 12px;border-radius:20px;border:1px solid var(--line);background:var(--card);font-size:16px}
.bar{height:6px;background:var(--line);border-radius:3px;overflow:hidden;margin:6px 0} .bar i{display:block;height:100%;background:var(--acc)}
.big{font-size:30px;font-weight:700;text-align:center;margin:10px 0 2px} .rd{text-align:center;color:var(--mute)}
.q{font-size:19px;margin:6px 0 10px}
.opt{display:block;width:100%;text-align:left;padding:12px 14px;margin:8px 0;border-radius:12px;border:2px solid var(--line);background:var(--card);font-size:18px}
.opt.right{border-color:var(--ok);background:var(--okbg)} .opt.wrong{border-color:var(--bad);background:var(--badbg)}
.fb{border-radius:12px;padding:10px 14px;margin:10px 0} .fb.ok{background:var(--okbg)} .fb.no{background:var(--badbg)}
.say{border:none;background:none;font-size:24px;padding:0 6px;vertical-align:middle}
.flip{min-height:190px;display:flex;flex-direction:column;justify-content:center;text-align:center;cursor:pointer}
.score{font-size:40px;font-weight:700;text-align:center}
</style></head><body><main id="app"></main><script>
"use strict";
/* ศัพท์วิทย์สากล (Thu 17 Dec 2026 exam, Basic Science Unit 3 "The Solar System" + who proposed each model).
   Words and fact cues are our own summary of the class sheets (blind-checked 16 Dec). Separate page, localStorage only. */
const W=__W__;
const F=__F__;
const G=__G__;
const DECOY=__D__;
const SIM=[["satellite","moon"],["orbit","revolution"],["gas giant","Jovian"],["ellipse","elliptical","elongated"],["mass","massive","density","dense"],
 ["debris","remains"],["crater","meteorite","meteor","meteoroid"],["asteroid","dwarf planet","asteroid belt"]];
const near=(a,b)=>SIM.some(g=>g.includes(a)&&g.includes(b));
const KEY="isciword.v1";
const load=()=>{try{return JSON.parse(localStorage.getItem(KEY))||{}}catch(e){return {}}};
const DB=Object.assign({w:{},last:null},load()); const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(DB))}catch(e){}};
const app=document.getElementById("app");
const shuffle=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;};
const esc=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const st=k=>DB.w[k]||(DB.w[k]={r:0,w:0});
let VOICE=null; function pickVoice(){ const v=(speechSynthesis.getVoices&&speechSynthesis.getVoices())||[]; VOICE=v.find(x=>/en[-_]US/i.test(x.lang))||v.find(x=>/^en/i.test(x.lang))||null; }
if(window.speechSynthesis){ pickVoice(); speechSynthesis.onvoiceschanged=pickVoice; }
function say(t){ if(!window.speechSynthesis) return; speechSynthesis.cancel(); const u=new SpeechSynthesisUtterance(t.replace(/\(.*?\)/g,"")); u.lang="en-US"; u.rate=0.85; if(VOICE) u.voice=VOICE; speechSynthesis.speak(u); }
const sayBtn=t=>window.speechSynthesis?`<button class="say" data-say="${esc(t)}">🔊</button>`:"";
document.addEventListener("click",e=>{ const b=e.target.closest("[data-say]"); if(b){ e.stopPropagation(); say(b.dataset.say); } },true);
const seen=k=>{const s=DB.w[k];return s&&(s.r||s.w);};
function pick(keys,n){ const nw=shuffle(keys.filter(k=>!seen(k))), miss=shuffle(keys.filter(k=>seen(k)&&DB.w[k].w>DB.w[k].r*0.5)), rest=shuffle(keys.filter(k=>seen(k)&&!miss.includes(k)));
 const out=nw.slice(0,n-Math.min(3,miss.length)); for(const k of miss.concat(nw,rest)){ if(out.length>=n) break; if(!out.includes(k)) out.push(k); } return shuffle(out); }
const wi=w=>W.findIndex(x=>x[0]===w);
function mkWord(i,dir){ const [en,th,rd]=W[i]; const others=shuffle(W.filter((x,j)=>j!==i&&!near(x[0],en))).slice(0,3);
 return dir? {key:"w:"+en,q:`<div class="big">${esc(en)} ${sayBtn(en)}</div><div class="rd">อ่านว่า ${esc(rd)}</div><div class="q">แปลว่าอะไร</div>`,o:[th].concat(others.map(x=>x[1])),after:""}
            : {key:"w:"+en,q:`<div class="big" style="font-size:24px">${esc(th)}</div><div class="q">ภาษาอังกฤษคือคำไหน</div>`,o:[en].concat(others.map(x=>x[0])),after:`${esc(en)} ${sayBtn(en)} · อ่านว่า ${esc(rd)}`}; }
function mkFact(i){ const [q,a,g]=F[i]; const pool=G[g].filter(x=>x!==a&&!(a.includes(" and ")&&x.includes(" and ")&&false)); const o=[a].concat(shuffle(pool).slice(0,3));
 return {key:"f:"+i,q:`<div class="q"><b>${esc(q)}</b></div><div class="mute">ข้อนี้พูดถึงอะไร</div>`,o,after:""}; }
let R=null;
function home(){ const nW=W.filter(w=>seen("w:"+w[0])).length, nF=F.filter((f,i)=>seen("f:"+i)).length;
 const miss=Object.keys(DB.w).filter(k=>DB.w[k].w>DB.w[k].r*0.5&&DB.w[k].w>0).length;
 app.innerHTML=`<h1>ศัพท์วิทย์สากล</h1><p class="mute">สอบพฤหัส 17 ธ.ค. · The Solar System + ใครเสนอแบบจำลอง · รอบละ 2–4 นาที คำใหม่มาก่อน ข้อที่ผิดจะกลับมาท้ายรอบ</p>
 <div class="card"><b>👀 เจอแล้ว ${nW}/${W.length} คำ · ข้อดาว/คน ${nF}/${F.length}</b><br><span class="mute">ทำ "ฝึกเร็ว" ซ้ำหลายรอบจนครบทุกคำ แล้วค่อยทำ "ดาวไหน ใครเสนอ"</span></div>
 <button class="btn main" data-go="quick">⚡ ฝึกเร็ว 15 คำ<small style="color:inherit;opacity:.85">อังกฤษ→ไทย และ ไทย→อังกฤษ สลับกัน</small></button>
 <button class="btn" data-go="guess">🎯 ทายคำ รอบละ 10 คำ<small>เห็นคำอังกฤษ เลือกคำแปลจากคลังคำไทย 13 คำของรอบนั้น (มีคำหลอกปน) · พิมพ์ตัวอักษรไทยเพื่อกรองได้</small></button>
 <button class="btn" data-go="fact">🪐 ดาวไหน · ใครเสนอ · วัตถุอะไร (12 ข้อ)<small>อ่านคำใบ้ภาษาอังกฤษแบบข้อสอบ แล้วเลือกคำตอบ</small></button>
 <button class="btn" data-go="cards">🃏 บัตรคำ ${W.length} คำ<small>แตะบัตรเพื่อพลิก · 🔊 ฟังเสียง</small></button>
 ${miss?`<button class="btn" data-go="miss">🔁 ข้อที่เคยพลาด (${miss})</button>`:""}
 ${DB.last?`<p class="mute">ครั้งล่าสุด: ${esc(DB.last)}</p>`:""}
 <button class="btn" id="copy" style="text-align:center">📋 คัดลอกผลส่งพ่อ</button>`;
 app.querySelectorAll("[data-go]").forEach(b=>b.onclick=()=>start(b.dataset.go));
 app.querySelector("#copy").onclick=()=>{ const t=`ศัพท์วิทย์สากล · เจอแล้ว ${nW}/${W.length} คำ · ข้อดาว/คน ${nF}/${F.length}`+(DB.last?` · ล่าสุด ${DB.last}`:"")+(miss?`\nยังพลาด: `+Object.keys(DB.w).filter(k=>DB.w[k].w>DB.w[k].r*0.5&&DB.w[k].w>0).map(k=>k[0]==="w"?k.slice(2):F[+k.slice(2)][1]).join(", "):"");
  (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(()=>alert("คัดลอกแล้ว ไปวางในแชทให้พ่อได้เลย"),()=>prompt("คัดลอกข้อความนี้",t)); }; }
function start(m){ let it=[];
 if(m==="cards") return cards(0,shuffle(W.map((w,i)=>i)));
 if(m==="guess"){ const ks=pick(W.map(w=>"w:"+w[0]),10); const its=ks.map(k=>({i:wi(k.slice(2))}));
  const bank=its.map(x=>W[x.i][1]).concat(shuffle(DECOY).slice(0,3)).sort((a,b)=>a.localeCompare(b,"th"));
  R={m,it:its,i:0,ok:0,n:ks.length,bank}; return guess(); }
 if(m==="quick") it=pick(W.map(w=>"w:"+w[0]),15).map((k,j)=>mkWord(wi(k.slice(2)),j%2===0));
 if(m==="fact") it=pick(F.map((f,i)=>"f:"+i),12).map(k=>mkFact(+k.slice(2)));
 if(m==="miss") it=shuffle(Object.keys(DB.w).filter(k=>DB.w[k].w>DB.w[k].r*0.5&&DB.w[k].w>0)).slice(0,15).map((k,j)=>k[0]==="w"?mkWord(wi(k.slice(2)),j%2===0):mkFact(+k.slice(2)));
 R={m,it,i:0,ok:0,n:it.length,first:{}}; show(); }
function show(){ const x=R.it[R.i]; window.scrollTo(0,0); const opts=shuffle(x.o.map((t,k)=>({t,k})));
 app.innerHTML=`<div class="top"><button class="chip" id="q">← ออก</button><span class="mute">${R.i+1}/${R.it.length}${x.again?" · ลองอีกครั้ง":""}</span></div><div class="bar"><i style="width:${Math.round(R.i/R.it.length*100)}%"></i></div>
 <div class="card">${x.q}${opts.map((o,j)=>`<button class="opt" data-j="${j}">${esc(o.t)}</button>`).join("")}<div id="fb"></div></div>`;
 app.querySelector("#q").onclick=home;
 app.querySelectorAll(".opt").forEach(b=>b.onclick=()=>{ const o=opts[+b.dataset.j]; const ok=o.k===0;
  app.querySelectorAll(".opt").forEach((y,j)=>{ y.disabled=true; if(opts[j].k===0) y.classList.add("right"); }); if(!ok) b.classList.add("wrong");
  if(!x.again){ const s=st(x.key); ok?s.r++:s.w++; if(ok) R.ok++; } save();
  if(!ok && !x.again) R.it.push(Object.assign({},x,{again:true}));
  app.querySelector("#fb").innerHTML=`<div class="fb ${ok?"ok":"no"}">${ok?"✅ ถูก":"❌ คำตอบ: <b>"+esc(x.o[0])+"</b>"}${x.after?"<br>"+x.after:""}</div><button class="btn main" id="nx">ต่อไป →</button>`;
  app.querySelector("#nx").onclick=()=>{ R.i++; R.i<R.it.length?show():done(); }; app.querySelector("#nx").scrollIntoView({block:"end",behavior:"smooth"}); }); }
const BANK=W.map(w=>w[1]).concat(DECOY).sort((a,b)=>a.localeCompare(b,"th"));
function guess(){ const x=R.it[R.i]; const [en,th,rd]=W[x.i]; window.scrollTo(0,0);
 app.innerHTML=`<div class="top"><button class="chip" id="q">← ออก</button><span class="mute">${R.i+1}/${R.it.length}${x.again?" · ลองอีกครั้ง":""}</span></div><div class="bar"><i style="width:${Math.round(R.i/R.it.length*100)}%"></i></div>
 <div class="card"><div class="big">${esc(en)} ${sayBtn(en)}</div><div class="rd">อ่านว่า ${esc(rd)}</div>
 <input id="flt" placeholder="พิมพ์ตัวอักษรไทยเพื่อกรอง เช่น ดาว" autocomplete="off" style="width:100%;font:inherit;padding:10px 12px;margin:10px 0 4px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--ink)">
 <div class="mute" id="cnt"></div><div id="fb"></div><div id="bank"></div></div>`;
 app.querySelector("#q").onclick=home;
 const bank=app.querySelector("#bank"), flt=app.querySelector("#flt");
 const draw=()=>{ const t=flt.value.trim(); const L=(R.bank||BANK).filter(m=>!t||m.includes(t));
  app.querySelector("#cnt").textContent=t?`พบ ${L.length} คำ`:`คำแปลของรอบนี้ ${L.length} คำ (คำศัพท์ 10 คำ + คำหลอก 3 คำ)`;
  bank.innerHTML=L.map(m=>`<button class="opt" data-m="${esc(m)}" style="display:inline-block;width:auto;padding:8px 12px;margin:4px 3px;font-size:17px">${esc(m)}</button>`).join("")||'<p class="mute">ไม่มีคำที่ตรง ลองพิมพ์ใหม่</p>';
  bank.querySelectorAll("[data-m]").forEach(b=>b.onclick=()=>answer(b.dataset.m)); };
 const answer=m=>{ const ok=m===th; if(!x.again){ const s=st("w:"+en); ok?s.r++:s.w++; if(ok) R.ok++; } save();
  if(!ok&&!x.again) R.it.push({i:x.i,again:true});
  bank.innerHTML=""; flt.disabled=true; app.querySelector("#cnt").textContent="";
  app.querySelector("#fb").innerHTML=`<div class="fb ${ok?"ok":"no"}">${ok?"✅ ถูก":"❌ เลือก \""+esc(m)+"\""}<br><b>${esc(en)}</b> = ${esc(th)}</div><button class="btn main" id="nx">ต่อไป →</button>`;
  app.querySelector("#nx").onclick=()=>{ R.i++; R.i<R.it.length?guess():done(); }; };
 flt.oninput=draw; draw(); }
function stamp(){ const d=new Date(); return `${d.getDate()}/${d.getMonth()+1} ${String(d.getHours()).padStart(2,"0")}:${String(d.getMinutes()).padStart(2,"0")}`; }
function done(){ DB.last=`${stamp()} ${R.m==="fact"?"ดาว/คน":R.m==="guess"?"ทายคำ":"ศัพท์"} ถูกรอบแรก ${R.ok}/${R.n}`; save();
 app.innerHTML=`<h1>จบรอบ</h1><div class="card"><div class="score">${R.ok}/${R.n}</div><p class="mute" style="text-align:center">ตอบถูกในครั้งแรก · ข้อที่ผิดได้ทำซ้ำท้ายรอบแล้ว</p></div>
 <button class="btn main" id="again">ทำอีกรอบ</button><button class="btn" id="home">กลับหน้าแรก</button>`;
 app.querySelector("#again").onclick=()=>start(R.m); app.querySelector("#home").onclick=home; }
function cards(i,ord){ const [en,th,rd]=W[ord[i]]; let back=false; window.scrollTo(0,0);
 const draw=()=>{ app.innerHTML=`<div class="top"><button class="chip" id="q">← ออก</button><span class="mute">${i+1}/${ord.length}</span></div>
  <div class="card flip" id="f">${back?`<div class="big" style="font-size:24px">${esc(th)}</div><div class="rd">${esc(en)} · อ่านว่า ${esc(rd)}</div>`:`<div class="big">${esc(en)} ${sayBtn(en)}</div><div class="mute">แตะเพื่อดูความหมาย</div>`}</div>
  <div style="display:flex;gap:8px"><button class="btn" id="p" style="text-align:center">← ก่อนหน้า</button><button class="btn main" id="n">ถัดไป →</button></div>`;
  app.querySelector("#q").onclick=home; app.querySelector("#f").onclick=()=>{ back=!back; draw(); };
  app.querySelector("#p").onclick=()=>{ if(i>0) cards(i-1,ord); }; app.querySelector("#n").onclick=()=>{ i+1<ord.length?cards(i+1,ord):home(); }; };
 draw(); }
home();
</script></body></html>'''
html = html.replace('__W__', json.dumps(W, ensure_ascii=False)).replace('__F__', json.dumps(FF, ensure_ascii=False)).replace('__G__', json.dumps(G, ensure_ascii=False)).replace('__D__', json.dumps(DECOY, ensure_ascii=False))
open(__import__('os').path.join(__import__('os').path.dirname(__file__), '../../scienceword.html'), 'w').write(html)
# blind payloads
import random; random.seed(5)
out=[]; key={}
for i,(q,a,g) in enumerate(FF):
    o=[a]+random.sample([x for x in G[g] if x!=a],3); random.shuffle(o); out.append({'n':i+1,'clue':q,'options':o}); key[i+1]=a
json.dump({'facts':out,'words':[[e,t] for e,t,r in W]},open('/tmp/isci_blind.json','w'),ensure_ascii=False,indent=1); json.dump(key,open('/tmp/isci_key.json','w'),ensure_ascii=False)
print('ok')
