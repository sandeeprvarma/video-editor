"""Writes index.html. Edit the timings and copy here, then run: python3 build.py"""
DUR=19.1
# text, start, end, style, y (centre). *word* = accent, _word_ = bold
CAPS=[("So I'm posting",0,1.08,"big",1450),("this after a",1.1,1.82,"big",1450),("*long time*",1.84,2.40,"big",1450),
("I know",2.52,2.89,"pill",862),("_consistency_",2.9,4.16,"pill",862),("is very _difficult_",4.18,5.12,"pill",862),("but it is _important_",5.14,6.28,"pill",862),
("so I'm taking a",6.48,7.36,"ed",1400),("*100-day*",7.38,7.81,"ed",1400),("challenge",7.82,8.72,"ed",1400),
("to make sure",8.98,9.92,"pill",862),("I'm posting _daily_",9.94,10.88,"pill",862),
("I'll be posting about",11.26,12.14,"pill",1068),("_AI updates_",12.16,13.4,"pill",1068),("and _new tools_",13.42,14.44,"pill",1068),("and exploring",14.46,15.4,"pill",1068),("the _plugins_",15.42,15.86,"pill",1068),
("And I'll be",16.26,16.92,"pill",862),("_documenting_",16.94,17.2,"pill",862),
("whatever I'm",17.56,18.06,"big",1450),("*learning*",18.08,19.1,"big",1450)]
import re
def fmt(t): return re.sub(r"_(.+?)_",r"<b>\1</b>",re.sub(r"\*(.+?)\*",r"<em>\1</em>",t))
caps="\n".join(f'<div id="cap{i}" class="clip cap {s}" data-start="{a}" data-duration="{b-a:.2f}" data-track-index="{20+i%2}" data-track-kind="captions" style="top:{y-90}px"><span>{fmt(t)}</span></div>' for i,(t,a,b,s,y) in enumerate(CAPS))
MON="January February March April May June July August September October November December".split()
pages="\n".join(f'<div class="page" id="pg{i}" style="z-index:{20-i}"><i></i><strong data-layout-allow-overlap data-layout-allow-occlusion>{m}</strong><div class="dots">{"<u></u>"*21}</div></div>' for i,m in enumerate(MON))
cells="".join(f'<i class="cell" id="c{i}"></i>' for i in range(100))
strip="".join(f'<i class="sq{" on" if i==0 else ""}"></i>' for i in range(20))
days="".join(f'<div class="day" id="d{i}"><small>{d}</small><div class="tick"><svg viewBox="0 0 48 48"><path pathLength="1" d="M13 25l8 8 15-17"/></svg></div></div>' for i,d in enumerate(["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]))
IC=['<path d="M27 5L10 28h12l-3 15 19-25H25z"/>','<path d="M30 8a10 10 0 0 0-9 14L7 36l6 6 14-14a10 10 0 0 0 13-13l-6 6-6-2-2-6z"/>','<path d="M17 6v11M31 6v11M11 17h26v7a13 13 0 0 1-26 0zM24 37v7"/>']
items="".join(f'<div class="item" id="it{i}"><b class="num">{i+1}</b><span>{t}</span><svg viewBox="0 0 48 48">{IC[i]}</svg></div>' for i,t in enumerate(["AI updates","New tools","Plugins"]))
NOTE=["AI update I found","New tool I tried","Plugin I explored"]
lines="".join(f'<div class="ln" id="ln{i}"><q></q><span>{"".join(f"<s>{c if c!=chr(32) else chr(160)}</s>" for c in t)}</span></div>' for i,t in enumerate(NOTE))
SFX=[("whoosh_soft",2.28,.30),("pop_3_low",5.16,.30),("whoosh_fast",6.22,.30),("whoosh_soft",8.72,.28),("ding_1",10.6,.16),("whoosh_soft",10.8,.24),("pop_1",12.2,.26),("pop_1",13.44,.26),("pop_1",15.44,.26),("whoosh_soft",15.8,.26)]
import wave
def ln(n):
    w=wave.open(f"assets/sfx/{n}.wav"); return w.getnframes()/w.getframerate()
sfx="\n".join(f'<audio id="s{i}" src="assets/sfx/{n}.wav" data-start="{t}" data-duration="{min(ln(n),DUR-t):.2f}" data-volume="{v}" data-track-index="{40+i%3}"></audio>' for i,(n,t,v) in enumerate(SFX))
html=f'''<!doctype html>
<html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face{{font-family:"InterV";src:url("assets/fonts/Inter.ttf");font-weight:100 900}}
@font-face{{font-family:"PlayfairV";src:url("assets/fonts/PlayfairItalic.ttf");font-weight:400 900;font-style:italic}}
:root{{--cream:#F2EDE5;--dark:#0A0E14;--ink:#0B0B0B;--terra:#D27054;--badge:#FFCD2D;--red:#DE423C;--slate:#3C424E;--blue:#ABCAEA}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:var(--cream)}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"InterV",sans-serif;color:var(--ink);letter-spacing:-.03em;background:var(--cream)}}
.abs,.bg,.cap,.card{{position:absolute}}
.bg{{inset:0}} #bgc{{background:radial-gradient(900px 700px at 50% 22%,#FBF8F3,var(--cream) 75%)}} #bgd{{background:radial-gradient(900px 800px at 50% 38%,#1B222D,var(--dark) 72%);opacity:0}}
#face{{--t:0px;--b:0px;--r:0px;clip-path:inset(var(--t) 0 var(--b) 0 round var(--r));position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:0 0;z-index:5;overflow:hidden}}
#zoom{{position:absolute;inset:0;transform-origin:540px 1000px}} #zoom video{{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}}
#shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.28),transparent 26%,transparent 62%,rgba(0,0,0,.42))}}
#fsh{{left:290px;top:440px;width:500px;height:620px;border-radius:30px;box-shadow:0 30px 70px rgba(70,45,25,.35);opacity:0;z-index:4}}
.card{{z-index:8;background:#fff;border-radius:28px;box-shadow:0 26px 60px rgba(70,45,25,.18),0 2px 6px rgba(70,45,25,.08)}}
.cap{{left:0;width:1080px;height:180px;display:flex;align-items:center;justify-content:center;z-index:30;white-space:nowrap}}
.pill span{{background:#fff;padding:15px 30px 17px;border-radius:18px;font-size:50px;font-weight:600;box-shadow:0 10px 30px rgba(40,25,10,.22)}} .pill b{{font-weight:800}}
.big span{{font-size:100px;font-weight:800;color:#fff;letter-spacing:-.045em;text-shadow:0 4px 26px rgba(0,0,0,.65),0 2px 5px rgba(0,0,0,.5)}} .big em{{font-family:"PlayfairV";font-weight:700;color:#FFA684;font-size:122px;letter-spacing:-.02em}}
.ed span{{font-family:"PlayfairV";font-style:italic;font-weight:700;font-size:108px;text-transform:uppercase;color:#fff;letter-spacing:-.03em;font-feature-settings:"lnum"}} .ed em{{color:#EE8A68}}
/* 1 calendar */
#cal{{left:350px;top:182px;width:380px;height:312px;perspective:900px;z-index:8;border-radius:26px;box-shadow:0 18px 44px rgba(0,0,0,.35)}}
.page{{position:absolute;inset:0;background:#fff;border-radius:26px;overflow:hidden;transform-origin:50% 0;text-align:center;backface-visibility:hidden}}
.page>i{{display:block;height:58px;background:var(--terra)}} .page strong{{display:block;font-size:52px;font-weight:800;margin:16px 0 12px}}
.dots{{display:grid;grid-template-columns:repeat(7,26px);gap:14px 18px;justify-content:center}} .dots u{{height:26px;border-radius:8px;background:#ECE5DA}}
/* 2 chart */
#chart{{left:80px;top:182px;width:920px;height:590px;padding:40px 46px}} h3{{font-size:46px;font-weight:800}} .sub{{font-size:30px;color:#77706A;font-weight:500;margin-top:4px;letter-spacing:-.02em}}
#chart svg{{position:absolute;left:46px;top:170px;width:828px;height:380px;overflow:visible}} #chart path{{fill:none;stroke-width:11;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1 1;stroke-dashoffset:1}}
.tag{{position:absolute;color:#fff;font-weight:700;font-size:34px;padding:11px 26px 13px;border-radius:40px;letter-spacing:-.02em}}
/* 3 grid */
#hund{{left:0;top:170px;width:1080px;text-align:center;z-index:8;color:#fff}} #count{{font-size:290px;font-weight:800;line-height:1;letter-spacing:-.06em;font-variant-numeric:tabular-nums}} #count+p{{font-size:42px;font-weight:600;color:#A9B2C0;letter-spacing:-.02em}}
#grid{{left:225px;top:590px;width:630px;display:grid;grid-template-columns:repeat(10,54px);gap:10px;z-index:8}} .cell{{width:54px;height:54px;border-radius:13px;background:#252D39;position:relative}} 
.cell::after{{content:"";position:absolute;inset:0;border-radius:13px;background:linear-gradient(140deg,#F0977A,var(--terra));opacity:var(--o,0)}}
/* 4 week */
#week{{left:60px;top:230px;width:960px;height:430px;padding:44px 44px}} .row{{display:flex;justify-content:space-between;margin-top:52px}} .day{{width:112px;text-align:center}} .day small{{font-size:32px;font-weight:600;color:#77706A;letter-spacing:-.02em}}
.tick{{position:relative;width:112px;height:150px;margin-top:18px;border-radius:24px;background:#F3EEE6}} .tick::before{{content:"";position:absolute;inset:0;border-radius:24px;background:var(--terra);opacity:var(--o,0)}} .tick svg{{position:absolute;left:14px;top:33px;width:84px;height:84px}} .tick path{{fill:none;stroke:#fff;stroke-width:6;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1 1;stroke-dashoffset:1}}
/* 5 list */
#head{{left:0;top:190px;width:1080px;text-align:center;z-index:8}} #head p{{font-size:46px;font-weight:500;color:#5E5751}} #head h2{{font-size:112px;font-weight:800;letter-spacing:-.05em;line-height:1.12}}
#list{{left:190px;top:1140px;width:700px;z-index:8}} .item{{display:flex;align-items:center;gap:26px;height:104px;margin-bottom:18px;padding:0 34px 0 26px;background:#fff;border-radius:24px;box-shadow:0 12px 30px rgba(70,45,25,.12);font-size:46px;font-weight:700}} .item span{{flex:1}}
.num{{width:58px;height:58px;border-radius:50%;background:var(--badge);display:grid;place-items:center;font-size:32px;font-weight:800}} .item svg{{width:54px;height:54px;fill:none;stroke:var(--terra);stroke-width:3.6;stroke-linejoin:round;stroke-linecap:round}}
/* 6 notes */
#note{{left:80px;top:182px;width:920px;height:590px;overflow:hidden}} #bar{{height:74px;background:#F6F2EB;display:flex;align-items:center;gap:14px;padding-left:30px}} #bar i{{width:20px;height:20px;border-radius:50%;background:#DDD5C8}} #note h3{{margin:34px 46px 20px;font-size:56px}}
.ln{{position:relative;margin:0 46px;height:102px;display:flex;align-items:center;gap:24px;font-size:46px;font-weight:600}} .ln q{{quotes:none;width:18px;height:18px;border-radius:50%;background:var(--terra)}} .ln s{{text-decoration:none;opacity:0}} #hl{{position:absolute;left:84px;top:226px;width:376px;height:62px;background:var(--blue);border-radius:8px;transform-origin:0 50%}}
/* 7 end */
#end{{left:150px;top:172px;width:780px;height:222px;padding:22px 38px;box-shadow:0 18px 50px rgba(0,0,0,.35)}} #end h3{{font-size:56px;letter-spacing:-.045em}} .strip{{display:grid;grid-template-columns:repeat(10,1fr);gap:10px;margin-top:14px}} .sq{{height:42px;border-radius:12px;background:#EDE6DB}} .sq.on{{background:var(--terra)}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
<div class="bg" id="bgc"></div><div class="bg" id="bgd"></div>
<div class="abs" id="fsh"></div>
<div id="face"><div id="zoom"><video id="talk" class="clip" src="assets/base.mp4" data-start="0" data-duration="{DUR}" data-track-index="0" data-has-audio="true" playsinline></video></div><div id="shade"></div></div>
<div id="sc1" class="clip" data-start="0" data-duration="2.75" data-track-index="1"><div class="abs" id="cal">{pages}</div></div>
<div id="sc2" class="clip" data-start="2.4" data-duration="4.3" data-track-index="2"><div class="card" id="chart"><h3>Staying consistent</h3><p class="sub">How it usually goes</p>
<svg viewBox="0 0 828 380"><g stroke="#EFE9DF" stroke-width="3"><line x1="0" y1="40" x2="828" y2="40"/><line x1="0" y1="150" x2="828" y2="150"/><line x1="0" y1="260" x2="828" y2="260"/><line x1="0" y1="370" x2="828" y2="370"/></g>
<path id="p1" pathLength="1" stroke="#3C424E" d="M6 300 L90 250 L170 265 L255 160 L330 95"/><path id="p2" pathLength="1" stroke="#DE423C" d="M330 95 L400 170 L450 200 L520 335"/><path id="p3" pathLength="1" stroke="#D27054" d="M520 335 L600 245 L680 175 L810 40"/>
<circle id="k1" cx="520" cy="335" r="17" fill="#DE423C"/><circle id="k2" cx="810" cy="40" r="19" fill="#D27054"/></svg>
<div class="tag" id="t1" style="background:var(--red);left:330px;top:478px">Difficult</div><div class="tag" id="t2" style="background:var(--terra);left:596px;top:166px">Important</div></div></div>
<div id="sc3" class="clip" data-start="6.3" data-duration="2.75" data-track-index="1"><div class="abs" id="hund"><div id="count">0</div><p>days of posting</p></div><div class="abs" id="grid">{cells}</div></div>
<div id="sc4" class="clip" data-start="8.8" data-duration="2.55" data-track-index="2"><div class="card" id="week"><h3>Posting daily</h3><div class="row">{days}</div></div></div>
<div id="sc5" class="clip" data-start="10.95" data-duration="5.3" data-track-index="1"><div class="abs" id="head"><p>What I'll be posting</p><h2>All about AI</h2></div><div class="abs" id="list">{items}</div></div>
<div id="sc6" class="clip" data-start="15.95" data-duration="1.75" data-track-index="2"><div class="card" id="note"><div id="bar"><i></i><i></i><i></i></div><div id="hl"></div><h3>What I'm learning</h3>{lines}</div></div>
<div id="sc7" class="clip" data-start="17.4" data-duration="1.7" data-track-index="1"><div class="card" id="end"><h3>100 days of AI</h3><div class="strip">{strip}</div></div></div>
{caps}
{sfx}
</div>
<script>
const tl=gsap.timeline({{paused:true}}),M="power3.inOut",O="power3.out";
const FULL={{x:0,y:0,scale:1,"--t":"0px","--b":"0px","--r":"0px"}},SPLIT={{x:0,y:400,scale:1,"--t":"462px","--b":"0px","--r":"0px"}},SMALL={{x:290,y:254.8,scale:.46296,"--t":"400px","--b":"181px","--r":"65px"}};
const inn=(e,t)=>tl.fromTo(e,{{opacity:0,scale:.94,y:26,filter:"blur(14px)"}},{{opacity:1,scale:1,y:0,filter:"blur(0px)",duration:.38,ease:O}},t);
const out=(e,t)=>tl.to(e,{{opacity:0,filter:"blur(12px)",duration:.24,ease:"power2.in"}},t);
tl.set("#face",FULL,0);
// captions
document.querySelectorAll(".cap").forEach(c=>{{const s=+c.dataset.start;if(!s)return;tl.fromTo(c.firstChild,{{opacity:0,y:10,scale:.97}},{{opacity:1,y:0,scale:1,duration:.1,ease:O}},s)}});
// 1 full face, calendar runs through the year
tl.fromTo("#zoom",{{scale:1.0}},{{scale:1.07,duration:2.4,ease:"none"}},0);
for(let i=0;i<11;i++)tl.to("#pg"+i,{{rotationX:92,duration:.15,ease:"power1.in"}},.12+i*.155);
out("#cal",2.28);
// 2 split
tl.to("#face",{{...SPLIT,duration:.5,ease:M}},2.32);tl.to("#zoom",{{scale:1,duration:.5,ease:M}},2.4);tl.to("#shade",{{opacity:0,duration:.4}},2.32);
inn("#chart",2.55);tl.to("#chart",{{scale:1.03,duration:3.2,ease:"none"}},2.95);
tl.to("#p1",{{strokeDashoffset:0,duration:1.05,ease:"power1.inOut"}},2.95);tl.to("#p2",{{strokeDashoffset:0,duration:.5,ease:"power2.in"}},4.12);
tl.fromTo("#k1",{{scale:0,transformOrigin:"50% 50%"}},{{scale:1,duration:.2,ease:O}},4.6);tl.fromTo("#t1",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.22,ease:O}},4.66);
tl.to("#p3",{{strokeDashoffset:0,duration:.55,ease:"power2.inOut"}},5.14);tl.fromTo("#k2",{{scale:0,transformOrigin:"50% 50%"}},{{scale:1,duration:.2,ease:O}},5.66);tl.fromTo("#t2",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.22,ease:O}},5.72);
tl.to("#zoom",{{scale:1.09,duration:.35,ease:O}},5.14);
// 3 dark card
out("#chart",6.22);tl.to("#face",{{y:1500,duration:.42,ease:"power3.in"}},6.1);tl.to("#bgd",{{opacity:1,duration:.3}},6.24);
inn("#hund",6.4);inn("#grid",6.5);
const n={{v:0}},el=document.getElementById("count");tl.to(n,{{v:100,duration:1.35,ease:"power2.inOut",onUpdate:()=>{{el.textContent=Math.round(n.v)}}}},6.62);
for(let i=0;i<100;i++)tl.to("#c"+i,{{"--o":1,duration:.12}},6.68+1.25*Math.pow(i/99,.62));
tl.fromTo("#count",{{color:"#ffffff"}},{{color:"#EE8A68",duration:.15}},7.95);tl.to("#grid",{{scale:1.04,duration:.9,ease:"none"}},7.8);
out("#hund",8.68);out("#grid",8.68);tl.to("#bgd",{{opacity:0,duration:.3}},8.74);
// 4 week
tl.set("#zoom",{{scale:1}},8.6);tl.to("#face",{{y:400,duration:.45,ease:O}},8.76);inn("#week",8.9);
for(let i=0;i<7;i++){{const t=9.3+i*.215;tl.to("#d"+i+" .tick",{{"--o":1,duration:.12}},t);tl.fromTo("#d"+i+" .tick",{{scale:1}},{{scale:1.08,duration:.09,yoyo:true,repeat:1}},t);tl.to("#d"+i+" path",{{strokeDashoffset:0,duration:.18,ease:O}},t+.04)}}
tl.to("#zoom",{{scale:1.05,duration:1.6,ease:"none"}},9.2);out("#week",10.82);
// 5 shrunk face and list
tl.to("#zoom",{{scale:1,duration:.42,ease:M}},10.86);tl.to("#face",{{...SMALL,duration:.44,ease:M}},10.86);tl.to("#fsh",{{opacity:1,duration:.25}},11.2);
inn("#head",11.1);
[0,1,2].forEach(i=>tl.fromTo("#it"+i,{{opacity:0,y:20}},{{opacity:.28,y:0,duration:.25,ease:O}},11.5+i*.08));
[12.2,13.44,15.44].forEach((t,i)=>{{tl.to("#it"+i,{{opacity:1,scale:1.05,duration:.16,ease:O}},t);tl.to("#it"+i,{{scale:1,duration:.2}},t+.18)}});
tl.to("#zoom",{{scale:1.1,duration:4.2,ease:"none"}},11.6);
out("#head",15.8);out("#list",15.8);tl.to("#fsh",{{opacity:0,duration:.12}},15.84);
// 6 notes
tl.to("#zoom",{{scale:1,duration:.4,ease:M}},15.86);tl.to("#face",{{...SPLIT,duration:.4,ease:M}},15.86);inn("#note",15.98);
let k=0;document.querySelectorAll(".ln").forEach((l,r)=>{{l.querySelectorAll("s").forEach((c,j)=>tl.set(c,{{opacity:1}},16.2+(k++)*.0185));tl.fromTo(l.querySelector("q"),{{scale:0}},{{scale:1,duration:.12}},16.18+r*.31)}});
tl.fromTo("#hl",{{scaleX:0}},{{scaleX:1,duration:.3,ease:"power2.inOut"}},16.94);out("#note",17.12);
// 7 full face
tl.to("#face",{{...FULL,duration:.38,ease:M}},17.18);tl.to("#shade",{{opacity:1,duration:.3}},17.4);inn("#end",17.5);
tl.fromTo(".sq.on",{{scale:0}},{{scale:1,duration:.25,ease:O}},18.08);
window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;
</script></body></html>'''
open("index.html","w").write(html)
