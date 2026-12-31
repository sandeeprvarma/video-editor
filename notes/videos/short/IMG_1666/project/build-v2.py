"""Writes index.html. Edit the timings and copy here, then run: python3 build.py"""
DUR=18.73
# text, start, end, style, y (centre). *word* = accent, _word_ = bold
CAPS=[("to make sure",2.3,3.2,"pill",862),("I'm posting _daily_",3.22,4.14,"pill",862),
("So I'm posting",4.46,5.48,"big",1450),("this after a",5.5,6.22,"big",1450),("*long time*",6.24,6.76,"big",1450),
("I know",7.06,7.29,"pill",862),("_consistency_",7.3,8.56,"pill",862),("is very _difficult_",8.58,9.52,"pill",862),("but it is _important_",9.54,10.42,"pill",862),
("I'll be posting about",10.89,11.77,"pill",1068),("_AI updates_",11.79,13.03,"pill",1068),("and _new tools_",13.05,14.07,"pill",1068),("and exploring",14.09,15.03,"pill",1068),("the _plugins_",15.05,15.49,"pill",1068),
("And I'll be",15.89,16.55,"pill",862),("_documenting_",16.57,16.83,"pill",862),
("whatever I'm",17.19,17.69,"big",1450),("*learning*",17.71,18.73,"big",1450)]
import re
def fmt(t): return re.sub(r"_(.+?)_",r"<b>\1</b>",re.sub(r"\*(.+?)\*",r"<em>\1</em>",t))
caps="\n".join(f'<div id="cap{i}" class="clip cap {s}" data-start="{a}" data-duration="{b-a:.2f}" data-track-index="{20+i%2}" data-track-kind="captions" style="top:{y-90}px"><span>{fmt(t)}</span></div>' for i,(t,a,b,s,y) in enumerate(CAPS))
MON="January February March April May June July August September October November December".split()
pages="\n".join(f'<div class="page" id="pg{i}" style="z-index:{20-i}"><i></i><strong data-layout-allow-overlap data-layout-allow-occlusion>{m}</strong><div class="dots">{"<u></u>"*21}</div></div>' for i,m in enumerate(MON))
strip="".join(f'<i class="sq{" on" if i==0 else ""}"></i>' for i in range(20))
days="".join(f'<div class="day" id="d{i}"><small>{d}</small><div class="tick"><svg viewBox="0 0 48 48"><path pathLength="1" d="M13 25l8 8 15-17"/></svg></div></div>' for i,d in enumerate(["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]))
IC=['<path d="M27 5L10 28h12l-3 15 19-25H25z"/>','<path d="M30 8a10 10 0 0 0-9 14L7 36l6 6 14-14a10 10 0 0 0 13-13l-6 6-6-2-2-6z"/>','<path d="M17 6v11M31 6v11M11 17h26v7a13 13 0 0 1-26 0zM24 37v7"/>']
items="".join(f'<div class="item" id="it{i}"><b class="num">{i+1}</b><span>{t}</span><svg viewBox="0 0 48 48">{IC[i]}</svg></div>' for i,t in enumerate(["AI updates","New tools","Plugins"]))
NOTE=["AI update I found","New tool I tried","Plugin I explored"]
lines="".join(f'<div class="ln" id="ln{i}"><q></q><span>{"".join(f"<s>{c if c!=chr(32) else chr(160)}</s>" for c in t)}</span></div>' for i,t in enumerate(NOTE))
# sound, moment its loudest point must land on, volume
SFX=[("tick",.04+.62*(k/8)**.8,.16) for k in range(8)]+[("hit",.68,.62),("sub",.70,.34),("whoosh1",2.16,.30)]
SFX+=[("click",2.60+k*.215,.20) for k in range(7)]
SFX+=[("whoosh2",4.28,.28),("page",4.75,.30),("page",5.35,.26),("page",5.95,.22),("whoosh1",6.88,.26),("thud",9.0,.34),("ding",10.1,.20),("whoosh2",10.66,.28),
("pop",11.84,.30),("pop",13.08,.30),("pop",15.08,.30),("whoosh2",15.6,.24),("keys",15.9,.17),("whoosh1",17.02,.26),("done",17.76,.24)]
import wave,array
def peak(n):
    w=wave.open(f"assets/sfx2/{n}.wav");a=array.array("h",w.readframes(w.getnframes()));r=w.getframerate();c=w.getnchannels()
    return max(range(len(a)),key=lambda i:abs(a[i]))/c/r,w.getnframes()/r
def tag(i,n,t,v):
    p,d=peak(n);p=0 if n=="keys" else p;st=max(0,t-p);off=max(0,p-t)
    return f'<audio id="s{i}" src="assets/sfx2/{n}.wav" data-start="{st:.3f}" data-media-start="{off:.3f}" data-duration="{min(d-off,DUR-st):.3f}" data-volume="{v}" data-track-index="{40+i}"></audio>'
sfx="\n".join(tag(i,*x) for i,x in enumerate(SFX))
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
.dim{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,10,16,.80),rgba(8,10,16,.62))}}
#big{{position:absolute;left:0;width:1080px;top:178px;text-align:center;font-size:560px;line-height:.8;font-weight:900;letter-spacing:-.075em;padding-right:.09em;color:#F6916C;font-variant-numeric:tabular-nums;text-shadow:0 0 90px rgba(240,120,80,.45);transform-origin:50% 60%}}
#zoom2{{position:absolute;inset:0;transform-origin:540px 1000px}} #zoom2 video{{position:absolute;left:0;top:0;width:1080px;height:1920px}}
#hook{{left:0;top:1408px;width:1080px;text-align:center;z-index:30;color:#fff;text-shadow:0 4px 26px rgba(0,0,0,.7),0 2px 5px rgba(0,0,0,.5)}} #hook p{{font-size:88px;font-weight:800;letter-spacing:-.045em;line-height:1.05}} #hook em{{display:block;font-family:"PlayfairV";font-weight:700;font-size:142px;line-height:1.08;color:#FFA684;letter-spacing:-.02em;font-feature-settings:"lnum"}}
/* 1 calendar */
#cal{{left:350px;top:182px;width:380px;height:312px;perspective:900px;z-index:8;border-radius:26px;box-shadow:0 18px 44px rgba(0,0,0,.35)}}
.page{{position:absolute;inset:0;background:#fff;border-radius:26px;overflow:hidden;transform-origin:50% 0;text-align:center;backface-visibility:hidden}}
.page>i{{display:block;height:58px;background:var(--terra)}} .page strong{{display:block;font-size:52px;font-weight:800;margin:16px 0 12px}}
.dots{{display:grid;grid-template-columns:repeat(7,26px);gap:14px 18px;justify-content:center}} .dots u{{height:26px;border-radius:8px;background:#ECE5DA}}
/* 2 chart */
#chart{{left:80px;top:182px;width:920px;height:590px;padding:40px 46px}} h3{{font-size:46px;font-weight:800}} .sub{{font-size:30px;color:#77706A;font-weight:500;margin-top:4px;letter-spacing:-.02em}}
#chart svg{{position:absolute;left:46px;top:170px;width:828px;height:380px;overflow:visible}} #chart path{{fill:none;stroke-width:11;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1 1;stroke-dashoffset:1}}
.tag{{position:absolute;color:#fff;font-weight:700;font-size:34px;padding:11px 26px 13px;border-radius:40px;letter-spacing:-.02em}}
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
<div id="face"><div id="zoom" class="zm"><video id="talk" class="clip" src="assets/base-v2.mp4" data-start="0" data-duration="{DUR}" data-track-index="0" data-has-audio="true" playsinline></video></div>
<div id="hk" class="clip" data-start="0" data-duration="2.3" data-track-index="3"><div class="dim" id="dim"></div><div id="big" data-layout-allow-occlusion data-layout-allow-overlap>1</div></div>
<div id="zoom2" class="zm"><video id="cut" class="clip" src="assets/hook-cutout-v2.webm" data-start="0" data-duration="2.3" data-track-index="4" muted playsinline></video></div><div id="shade"></div></div>
<div id="sc0" class="clip" data-start="0" data-duration="2.16" data-track-index="1"><div class="abs" id="hook"><p>Can I post every day</p><em>for 100 days?</em></div></div>
<div id="sc1" class="clip" data-start="4.3" data-duration="2.7" data-track-index="1"><div class="abs" id="cal">{pages}</div></div>
<div id="sc2" class="clip" data-start="6.8" data-duration="3.95" data-track-index="2"><div class="card" id="chart"><h3>Staying consistent</h3><p class="sub">How it usually goes</p>
<svg viewBox="0 0 828 380"><g stroke="#EFE9DF" stroke-width="3"><line x1="0" y1="40" x2="828" y2="40"/><line x1="0" y1="150" x2="828" y2="150"/><line x1="0" y1="260" x2="828" y2="260"/><line x1="0" y1="370" x2="828" y2="370"/></g>
<path id="p1" pathLength="1" stroke="#3C424E" d="M6 300 L90 250 L170 265 L255 160 L330 95"/><path id="p2" pathLength="1" stroke="#DE423C" d="M330 95 L400 170 L450 200 L520 335"/><path id="p3" pathLength="1" stroke="#D27054" d="M520 335 L600 245 L680 175 L810 40"/>
<circle id="k1" cx="520" cy="335" r="17" fill="#DE423C"/><circle id="k2" cx="810" cy="40" r="19" fill="#D27054"/></svg>
<div class="tag" id="t1" style="background:var(--red);left:330px;top:478px">Difficult</div><div class="tag" id="t2" style="background:var(--terra);left:596px;top:166px">Important</div></div></div>
<div id="sc4" class="clip" data-start="2.08" data-duration="2.2" data-track-index="2"><div class="card" id="week"><h3>Posting daily</h3><div class="row">{days}</div></div></div>
<div id="sc5" class="clip" data-start="10.58" data-duration="5.3" data-track-index="1"><div class="abs" id="head"><p>What I'll be posting</p><h2>All about AI</h2></div><div class="abs" id="list">{items}</div></div>
<div id="sc6" class="clip" data-start="15.58" data-duration="1.75" data-track-index="2"><div class="card" id="note"><div id="bar"><i></i><i></i><i></i></div><div id="hl"></div><h3>What I'm learning</h3>{lines}</div></div>
<div id="sc7" class="clip" data-start="17.03" data-duration="1.7" data-track-index="1"><div class="card" id="end"><h3>100 days of AI</h3><div class="strip">{strip}</div></div></div>
{caps}
{sfx}
</div>
<script>
const main=gsap.timeline({{paused:true}}),M="power3.inOut",O="power3.out";
const T=d=>({{to:(e,v,t)=>main.to(e,v,t+d),fromTo:(e,a,b,t)=>main.fromTo(e,a,{{immediateRender:t+d<.01||!/^#zoom|^#face/.test(e),...b}},t+d),set:(e,v,t)=>main.set(e,v,t+d)}});let tl=T(0);
const FULL={{x:0,y:0,scale:1,"--t":"0px","--b":"0px","--r":"0px"}},SPLIT={{x:0,y:400,scale:1,"--t":"462px","--b":"0px","--r":"0px"}},SMALL={{x:290,y:254.8,scale:.46296,"--t":"400px","--b":"181px","--r":"65px"}};
const inn=(e,t)=>tl.fromTo(e,{{opacity:0,scale:.94,y:26,filter:"blur(14px)"}},{{opacity:1,scale:1,y:0,filter:"blur(0px)",duration:.38,ease:O}},t);
const out=(e,t)=>tl.to(e,{{opacity:0,filter:"blur(12px)",duration:.24,ease:"power2.in"}},t);
tl.set("#face",FULL,0);
// captions
document.querySelectorAll(".cap").forEach(c=>{{const s=+c.dataset.start;if(!s)return;tl.fromTo(c.firstChild,{{opacity:0,y:10,scale:.97}},{{opacity:1,y:0,scale:1,duration:.1,ease:O}},s)}});
// 0 hook: number counts up behind the head and lands on "hundred"
const n={{v:1}},el=document.getElementById("big");
tl.to(n,{{v:100,duration:.64,ease:"power1.in",onUpdate:()=>{{el.textContent=Math.round(n.v)}}}},.02);
tl.fromTo(".zm",{{scale:1.24}},{{scale:1.17,duration:.64,ease:"none"}},0);tl.to(".zm",{{scale:1.035,duration:.26,ease:"expo.out"}},.66);tl.to(".zm",{{scale:1.08,duration:1.1,ease:"none"}},.94);
tl.fromTo("#big",{{scale:.8,opacity:.75}},{{scale:.86,opacity:.75,duration:.64,ease:"none"}},0);tl.to("#big",{{scale:1.1,opacity:1,duration:.1,ease:O}},.66);tl.to("#big",{{scale:1,duration:.3,ease:"power2.out"}},.76);tl.to("#big",{{scale:1.05,duration:1,ease:"none"}},1.06);
[[-14,8],[11,-7],[-6,4],[0,0]].forEach(([x,y],i)=>tl.to(".zm",{{x,y,duration:.045,ease:"none"}},.68+i*.045));
tl.fromTo("#hook p",{{y:0}},{{y:-6,duration:.6,ease:"none"}},0);tl.fromTo("#hook em",{{opacity:0,scale:1.5}},{{opacity:1,scale:1,duration:.16,ease:"power3.in"}},.54);
tl.to("#hook",{{opacity:0,filter:"blur(12px)",duration:.16}},1.97);tl.to("#hk",{{opacity:0,duration:.18}},1.98);
// 1 full face, calendar runs through the year
tl=T(4.4);tl.to("#face",{{...FULL,duration:.4,ease:M}},-.3);tl.to("#shade",{{opacity:1,duration:.3}},-.2);inn("#cal",-.08);
tl.to("#zoom",{{scale:1.07,duration:2.2,ease:"none"}},.12);
for(let i=0;i<11;i++)tl.to("#pg"+i,{{rotationX:92,duration:.15,ease:"power1.in"}},.12+i*.155);
out("#cal",2.28);
// 2 split
tl.to("#face",{{...SPLIT,duration:.5,ease:M}},2.3);tl.to("#zoom",{{scale:1,duration:.5,ease:M}},2.34);tl.to("#shade",{{opacity:0,duration:.4}},2.32);
inn("#chart",2.55);tl.to("#chart",{{scale:1.03,duration:3.2,ease:"none"}},2.95);
tl.to("#p1",{{strokeDashoffset:0,duration:1.05,ease:"power1.inOut"}},2.95);tl.to("#p2",{{strokeDashoffset:0,duration:.5,ease:"power2.in"}},4.12);
tl.fromTo("#k1",{{scale:0,transformOrigin:"50% 50%"}},{{scale:1,duration:.2,ease:O}},4.6);tl.fromTo("#t1",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.22,ease:O}},4.66);
tl.to("#p3",{{strokeDashoffset:0,duration:.55,ease:"power2.inOut"}},5.14);tl.fromTo("#k2",{{scale:0,transformOrigin:"50% 50%"}},{{scale:1,duration:.2,ease:O}},5.66);tl.fromTo("#t2",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.22,ease:O}},5.72);
tl.to("#zoom",{{scale:1.09,duration:.35,ease:O}},5.14);
out("#chart",6.06);
// 4 week
tl=T(-6.72);tl.to("#face",{{...SPLIT,duration:.44,ease:M}},8.72);tl.to(".zm",{{scale:1,duration:.4,ease:M}},8.72);tl.to("#shade",{{opacity:0,duration:.3}},8.72);inn("#week",8.94);
for(let i=0;i<7;i++){{const t=9.3+i*.215;tl.to("#d"+i+" .tick",{{"--o":1,duration:.12}},t);tl.fromTo("#d"+i+" .tick",{{scale:1}},{{scale:1.08,duration:.09,yoyo:true,repeat:1}},t);tl.to("#d"+i+" path",{{strokeDashoffset:0,duration:.18,ease:O}},t+.04)}}
tl.to("#zoom",{{scale:1.05,duration:1.6,ease:"none"}},9.2);out("#week",10.82);
// 5 shrunk face and list
tl=T(-.367);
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
window.__timelines=window.__timelines||{{}};window.__timelines["main"]=main;
</script></body></html>'''
open("index.html","w").write(html)
