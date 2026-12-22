import json, html, subprocess, os, sys
V = '/home/claude/tiktok-studio/episodes/001-hawaiian-pizza/video'
words = json.load(open('/home/claude/ep001/words.json'))['words']
T = lambda i: words[i]['s']
END = 64.5
# ---------- SFX schedule (name, time, gain) ----------
SFX = [('whoosh',0.05,.5),('buzzer',5.3,.35),('pop',6.25,.5),('stamp',9.3,.7),('boom',10.6,.45),
       ('dundun',11.3,.35),('boom',14.75,.6),('sparkle',14.9,.35),('whoosh',16.2,.45),('horn',21.1,.35),
       ('pop',22.7,.5),('whoosh',23.6,.4),('ding',26.2,.45),('pop',27.95,.5),('whoosh',30.1,.4),('pop',31.25,.5),
       ('whoosh',34.1,.35),('pop',36.6,.5),('pop',36.8,.45),('pop',37.0,.45),('dundun',37.9,.35),('stamp',39.95,.6),
       ('stamp',41.75,.6),('buzzer',41.8,.25),('kaching',43.4,.45),('pop',45.35,.45),('scratch',46.45,.45),
       ('pop',49.6,.4),('ding',52.05,.4),('whoosh',54.6,.35),('stamp',56.2,.6),('trombone',56.4,.4),
       ('whoosh',57.7,.4),('rimshot',62.1,.6)]
def mix(sfxdir, out):
    ins = ['-i', '/home/claude/ep001/vo.wav']; flt = []; labels = ['[v]']
    flt.append('[0:a]aresample=44100,apad=whole_dur=%s,volume=1.0[v]' % END)
    for k,(n,t,g) in enumerate(SFX):
        f = f'{sfxdir}/{n}.mp3' if os.path.exists(f'{sfxdir}/{n}.mp3') else f'{sfxdir}/{n}.wav'
        ins += ['-i', f]
        flt.append(f'[{k+1}:a]aresample=44100,aformat=channel_layouts=mono,volume={g},adelay={int(t*1000)}[s{k}]'); labels.append(f'[s{k}]')
    flt.append(''.join(labels) + f'amix=inputs={len(labels)}:normalize=0:duration=first,atrim=0:{END},loudnorm=I=-14:TP=-1.5:LRA=11[out]')
    subprocess.run(['ffmpeg','-y','-hide_banner','-loglevel','error',*ins,'-filter_complex',';'.join(flt),'-map','[out]','-ar','48000','-ac','2',out], check=True)
# ---------- captions ----------
chunks = []; cur = []
def flush():
    global cur
    if cur: chunks.append(cur); cur = []
for i,w in enumerate(words):
    txt = w['w']
    if cur and (len(cur) >= 3 or len(' '.join(x[1] for x in cur)+' '+txt) > 17 or (i>0 and w['s'] - words[i-1]['e'] > 0.35)):
        flush()
    cur.append((i, txt))
    if txt[-1] in '.?!' or txt.endswith('...'): flush()
flush()
cap_html = []; cap_js = []
for c, ch in enumerate(chunks):
    s = words[ch[0][0]]['s'] - 0.05
    nxt = words[chunks[c+1][0][0]]['s'] - 0.05 if c+1 < len(chunks) else END - 1.5
    e = min(nxt, max(words[ch[-1][0]]['e'] + 0.9, s + 0.5 + 0.3*len(ch)))
    spans = ''.join(f'<span id="w{i}">{html.escape(t.upper().replace("...", "…"))}</span> ' for i,t in ch)
    cap_html.append(f'<div class="cap clip" id="c{c}" data-start="{s:.2f}" data-duration="{e-s:.2f}"><div class="box">{spans.strip()}</div></div>')
    cap_js.append(f'tl.from("#c{c} .box",{{scale:.85,opacity:0,duration:.12,ease:"back.out(3)"}},{s:.2f});')
    for i,_ in ch:
        cap_js.append(f'tl.set("#w{i}",{{color:"#D96B43"}},{words[i]["s"]:.2f});tl.set("#w{i}",{{color:"#1A1A1A"}},{words[i]["e"]+0.02:.2f});')
# ---------- illustrations ----------
PIZZA = '''<svg viewBox="-260 -260 520 520" class="pizza"><circle r="250" fill="#E2A75C"/><circle r="222" fill="#C8452F"/><circle r="214" fill="#F2CF6B"/>
<g fill="#E9B94F" opacity=".7"><circle cx="-80" cy="-60" r="40"/><circle cx="90" cy="70" r="46"/><circle cx="40" cy="-120" r="30"/><circle cx="-110" cy="100" r="34"/></g>
<g class="ham" fill="#E58A8A" stroke="#B85C5C" stroke-width="4">%s</g><g class="pine" fill="#FFD84A" stroke="#D9A400" stroke-width="4">%s</g></svg>'''
ham = ''.join(f'<rect class="h" x="{x}" y="{y}" width="58" height="50" rx="10" transform="rotate({r} {x+29} {y+25})"/>' for x,y,r in [(-150,-40,12),(-20,-170,-8),(90,-60,20),(10,60,-15),(-110,110,8),(110,110,-20),(-60,-130,30)])
pine = ''.join(f'<path class="p" d="M{x},{y} l50,0 l-10,44 l-30,0 z" transform="rotate({r} {x+25} {y+22})"/>' for x,y,r in [(-60,-20,10),(60,-150,-20),(140,10,35),(-170,30,-15),(30,150,5),(-40,160,40),(-140,-120,-30)])
PIZZA_FULL = PIZZA % (ham, pine)
PIZZA_PLAIN = PIZZA % ('', '')
TAKEOUT = '''<svg viewBox="0 0 400 420" class="takeout"><path d="M60 120 L340 120 L300 400 L100 400 Z" fill="#FFFFFF" stroke="#1A1A1A" stroke-width="8" stroke-linejoin="round"/>
<path d="M60 120 L130 40 L270 40 L340 120" fill="#F2F0EC" stroke="#1A1A1A" stroke-width="8" stroke-linejoin="round"/><path d="M150 40 Q200 -30 250 40" fill="none" stroke="#1A1A1A" stroke-width="8"/>
<circle cx="200" cy="260" r="62" fill="#C23B3B"/><text x="200" y="282" font-family="Playfair Display" font-weight="900" font-size="64" fill="#F2F0EC" text-anchor="middle">福</text></svg>'''
CAN = '''<svg viewBox="0 0 420 560" class="can"><ellipse cx="210" cy="60" rx="190" ry="44" fill="#BDB6A8" stroke="#1A1A1A" stroke-width="8"/>
<rect x="20" y="60" width="380" height="440" fill="#F7D046" stroke="#1A1A1A" stroke-width="8"/><ellipse cx="210" cy="500" rx="190" ry="44" fill="#F7D046" stroke="#1A1A1A" stroke-width="8"/>
<rect x="20" y="150" width="380" height="250" fill="#F2F0EC" stroke="#1A1A1A" stroke-width="6"/>
<rect id="hl" x="44" y="190" width="332" height="90" fill="#FFE34D"/>
<text x="210" y="262" font-family="Playfair Display" font-weight="900" font-size="60" fill="#1A1A1A" text-anchor="middle">HAWAIIAN</text>
<text x="210" y="330" font-family="Inter" font-weight="800" font-size="28" letter-spacing="3" fill="#D96B43" text-anchor="middle">SLICED PINEAPPLE</text>
<text x="210" y="372" font-family="Inter" font-weight="600" font-size="22" letter-spacing="1" data-layout-ignore="" fill="#1A1A1A" text-anchor="middle">IN HEAVY SYRUP · 1960s</text></svg>'''
SIGN = '''<svg viewBox="0 0 700 420" class="sign"><rect x="20" y="40" width="660" height="300" rx="40" fill="#D96B43" stroke="#1A1A1A" stroke-width="10"/>
<circle cx="600" cy="60" r="46" fill="#F2F0EC" stroke="#1A1A1A" stroke-width="8"/><ellipse cx="600" cy="60" rx="80" ry="18" fill="none" stroke="#1A1A1A" stroke-width="8"/>
<text x="350" y="185" font-family="Playfair Display" font-weight="900" font-size="104" fill="#F2F0EC" text-anchor="middle">Satellite</text>
<text x="350" y="275" font-family="Inter" font-weight="800" font-size="44" letter-spacing="14" fill="#1A1A1A" text-anchor="middle">RESTAURANT</text>
<rect x="320" y="340" width="20" height="80" fill="#1A1A1A"/><rect x="360" y="340" width="20" height="80" fill="#1A1A1A"/></svg>'''
def person(label, hue):
    return f'''<div class="person"><svg viewBox="0 0 160 220"><circle cx="80" cy="60" r="46" fill="{hue}"/><path d="M10 220 Q10 120 80 120 Q150 120 150 220 Z" fill="{hue}"/></svg><div class="plabel">{label}</div></div>'''
SHIPS = '<svg viewBox="0 0 200 120" class="ship"><path d="M10 70 L190 70 L160 110 L40 110 Z" fill="#1A1A1A"/><rect x="60" y="35" width="80" height="35" fill="#F2F0EC" stroke="#1A1A1A" stroke-width="6"/><rect x="95" y="5" width="20" height="30" fill="#D96B43" stroke="#1A1A1A" stroke-width="6"/></svg>'
# ---------- scenes ----------
S = []  # (id, start, end, inner)
def sc(i, a, b, inner): S.append((i, a, b, inner))
sc('s1', 0, 4.45, f'<h1 class="head" id="h1">Where does<br><em>Hawaiian pizza</em><br>come from?</h1><div class="center" id="pz1">{PIZZA_FULL}</div>')
sc('s2', 4.45, 6.15, '<h1 class="head small" id="h2">Hawaii?</h1><img class="map" src="assets/maps/map-hawaii.svg"/><div class="xmark" id="x2">✕</div>')
sc('s3', 6.15, 11.05, '<h1 class="head small" id="h3">Italy?</h1><img class="map" id="it" src="assets/maps/map-italy.svg"/><div class="xmark" id="x3">✕</div><div class="sticker" id="st3">ABSOLUTELY<br>NOT.</div>')
sc('s4', 11.05, 16.2, '<h1 class="head" id="h4">It was<br>invented in…</h1><div class="dots" id="dots"><span>.</span><span>.</span><span>.</span></div><img class="map" id="ca" src="assets/maps/map-canada.svg"/><div class="banner" id="b4">CANADA 🇨🇦</div><div class="sticker big" id="st4">WAIT,<br>WHAT?!</div>')
sc('s5', 16.2, 23.55, f'<div class="card" id="k5"><div class="yr">1954</div><div class="who">Sam Panopoulos, 20</div></div><img class="map globe" id="gl" src="assets/maps/map-route.svg"/><div class="tag" id="t5a" style="left:820px;top:1020px">GREECE</div><div class="tag" id="t5b" style="left:640px;top:1110px">NAPLES</div><div class="tag" id="t5c" style="left:120px;top:880px">CANADA</div><div id="shp" style="position:absolute;left:470px;top:760px;width:180px">{SHIPS}</div>')
sc('s6', 23.55, 30.1, f'<h1 class="head small" id="h6">Years later…</h1><div id="sg" style="position:absolute;left:190px;top:420px;width:700px">{SIGN}</div><div class="people" id="pp">{person("SAM","#1A1A1A")}{person("ELIAS","#3a3a3a")}{person("NIKITAS","#555")}</div><div class="pin" id="pn6">📍 CHATHAM, ONTARIO</div>')
sc('s7', 30.1, 34.1, f'<div id="tk" style="position:absolute;left:290px;top:470px;width:500px">{TAKEOUT}</div><div class="hlword" id="hw7"><span>SWEET</span> &amp; <span>SOUR</span></div>')
sc('s8', 34.1, 40.6, f'<h1 class="head small" id="h8">So one day…</h1><div class="center" id="pz8">{PIZZA_FULL}</div><div class="banner" id="b8">ON A PIZZA?!</div>')
sc('s9', 40.6, 42.35, '<div class="bub" id="bb1" style="left:80px;top:420px;transform:rotate(-8deg)">CRAZY!</div><div class="bub" id="bb2" style="left:520px;top:620px;transform:rotate(7deg)">PINEAPPLE?!</div><div class="bub" id="bb3" style="left:140px;top:860px;transform:rotate(4deg)">NO.</div><div class="bub" id="bb4" style="left:560px;top:1020px;transform:rotate(-5deg)">WHY?!</div>')
tickets = ''.join(f'<div class="ticket" data-layout-ignore id="tk{i}" style="left:{80+(i*173)%760}px;top:{360+(i*97)%640}px;transform:rotate({(i*37)%30-15}deg)">ORDER #{100+i*7}<br><b>1× HAWAIIAN</b></div>' for i in range(14))
sc('s10', 42.35, 45.3, f'{tickets}<div class="counter" id="cnt">ORDERS: <span id="cn">0</span></div>')
sc('s11', 45.3, 54.6, f'<h1 class="head small" id="h11">And the name?</h1><img class="map mini" id="hm" src="assets/maps/map-hawaii.svg"/><div class="xmark" id="x11">✕</div><div id="cn11" style="position:absolute;left:330px;top:440px;width:420px">{CAN}</div>')
sc('s12', 54.6, 57.65, '<div class="tm" id="tm">™</div><div class="strike" id="sk"></div><div class="sub" id="sb12">NEVER TRADEMARKED</div>')
sc('s13', 57.65, END, f'<div class="center" id="pz13">{PIZZA_FULL}</div><div class="endcard clip" id="ec" data-start="61.9" data-duration="{END-61.9:.2f}"><div class="fn">Footnoted</div><div class="fns">the stuff history left in the footnotes</div></div>')
scene_html = '\n'.join(f'<div class="scene clip" id="{i}" data-start="{a}" data-duration="{b-a:.2f}">{inner}</div>' for i,a,b,inner in S)
A = []
def a(s): A.append(s)
# s1
a('tl.from("#pz1",{y:-1400,rotation:-90,duration:.55,ease:"back.out(1.4)"},0.05);')
a('tl.from("#h1",{opacity:0,y:40,duration:.3},0.5);')
a('tl.to("#pz1",{rotation:25,duration:3.6,ease:"none"},0.6);')
# s2
a('tl.from("#s2 .map",{scale:1.25,duration:1.6,ease:"power2.out"},4.45);')
a(f'tl.from("#x2",{{scale:3,opacity:0,duration:.18,ease:"power4.in"}},{T(11)-0.05});')
# s3
a('tl.from("#it",{scale:1.2,duration:4.6,ease:"power1.out"},6.15);')
a(f'tl.from("#st3",{{scale:0,rotation:-20,duration:.25,ease:"back.out(3)"}},{T(13)});')
a(f'tl.from("#x3",{{scale:3,opacity:0,duration:.18,ease:"power4.in"}},9.25);')
# s4
a('tl.from("#h4",{opacity:0,y:40,duration:.3},11.1);')
a('tl.from("#dots span",{opacity:0,stagger:.6,duration:.1},12.0);')
a(f'tl.from("#ca",{{scale:2.4,opacity:0,duration:.25,ease:"power4.out"}},{T(19)-0.05});')
a(f'tl.to(["#h4","#dots"],{{opacity:0,duration:.1}},{T(19)-0.05});')
a(f'tl.from("#b4",{{y:200,opacity:0,duration:.25,ease:"back.out(2)"}},{T(19)+0.05});')
a(f'tl.from("#st4",{{scale:0,rotation:15,duration:.25,ease:"back.out(3)"}},{T(19)+0.25});')
a('tl.to("#s4",{x:"+=14",yoyo:true,repeat:5,duration:.04},14.78);')
# s5
a('tl.from("#k5",{y:-300,opacity:0,duration:.35,ease:"back.out(1.6)"},16.3);')
a('tl.from("#gl",{scale:.6,rotation:-25,opacity:0,duration:.8,ease:"power3.out"},16.25);')
a(f'tl.from("#t5a",{{scale:0,duration:.2,ease:"back.out(3)"}},{T(24)});')
a(f'tl.from("#t5b",{{scale:0,duration:.2,ease:"back.out(3)"}},{T(31)});')
a(f'tl.from("#t5c",{{scale:0,duration:.2,ease:"back.out(3)"}},{T(36)});')
a(f'tl.fromTo("#shp",{{x:420,y:330,opacity:0}},{{x:-260,y:110,opacity:1,duration:{T(36)-T(29)+.3:.2f},ease:"power1.inOut"}},{T(29)});')
# s6
a('tl.from("#h6",{opacity:0,y:30,duration:.3},23.6);')
a(f'tl.from("#pp .person",{{y:400,opacity:0,stagger:.15,duration:.35,ease:"back.out(1.6)"}},{T(42)-0.2});')
a(f'tl.from("#sg",{{scale:0,rotation:-8,duration:.35,ease:"back.out(2)"}},{T(45)-0.05});')
a(f'tl.from("#pn6",{{y:80,opacity:0,duration:.25}},{T(48)});')
# s7
a('tl.from("#tk",{y:900,rotation:20,duration:.45,ease:"back.out(1.4)"},30.15);')
a(f'tl.from("#hw7",{{opacity:0,y:30,duration:.2}},{T(53)});')
a(f'tl.fromTo("#hw7 span",{{backgroundSize:"0% 100%"}},{{backgroundSize:"100% 100%",duration:.35,stagger:.25}},{T(53)+.1});')
# s8
a('tl.from("#h8",{opacity:0,y:30,duration:.3},34.15);')
a('tl.from("#pz8",{scale:.2,opacity:0,duration:.4,ease:"back.out(1.5)"},34.6);')
a(f'tl.from("#pz8 .ham .h",{{y:-700,opacity:0,stagger:.06,duration:.25,ease:"power3.in"}},{T(63)-0.1});')
a(f'tl.from("#pz8 .pine .p",{{y:-700,opacity:0,stagger:.12,duration:.3,ease:"power3.in"}},{T(66)-0.1});')
a(f'tl.from("#b8",{{scale:0,duration:.2,ease:"back.out(3)"}},{T(67)});')
# s9
a('tl.from("#s9 .bub",{scale:0,stagger:.3,duration:.18,ease:"back.out(3)"},40.65);')
# s10
a('tl.from("#s10 .ticket",{y:-1500,stagger:.15,duration:.3,ease:"power2.in"},42.6);')
a('tl.from("#cnt",{opacity:0,duration:.2},42.4);')
a('const cobj={v:0};tl.to(cobj,{v:9999,duration:2.4,ease:"power2.in",onUpdate:()=>{document.getElementById("cn").textContent=Math.round(cobj.v).toLocaleString("en-US")}},42.6);')
# s11
a('tl.from("#h11",{opacity:0,y:30,duration:.3},45.35);')
a(f'tl.from("#hm",{{opacity:0,scale:.8,duration:.3}},{T(83)-0.1});')
a(f'tl.from("#x11",{{scale:3,opacity:0,duration:.18,ease:"power4.in"}},{T(88)});')
a(f'tl.to(["#hm","#x11","#h11"],{{opacity:0,duration:.2}},{T(89)-0.2});')
a(f'tl.from("#cn11",{{y:1200,rotation:-15,duration:.45,ease:"back.out(1.3)"}},{T(89)-0.05});')
a(f'tl.fromTo("#hl",{{attr:{{width:0}}}},{{attr:{{width:332}},duration:.4,ease:"power2.out"}},{T(94)});')
a(f'tl.to("#cn11",{{scale:1.15,duration:.4,ease:"power2.out"}},{T(97)});')
# s12
a('tl.from("#tm",{scale:0,duration:.3,ease:"back.out(2)"},54.65);')
a(f'tl.fromTo("#sk",{{scaleX:0}},{{scaleX:1,duration:.2,ease:"power4.out"}},{T(102)});')
a(f'tl.from("#sb12",{{opacity:0,y:30,duration:.25}},{T(102)+.15});')
# s13
a('tl.from("#pz13",{scale:.2,rotation:-120,opacity:0,duration:.5,ease:"back.out(1.4)"},57.7);')
a('tl.to("#pz13",{rotation:40,duration:4.5,ease:"none"},58.2);')
a('tl.from("#ec",{y:1920,duration:.35,ease:"power3.out"},61.9);')
page = f'''<!doctype html>
<html lang="en" data-resolution="portrait"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:"Playfair Display";font-weight:700;src:url(assets/fonts/playfair-display-latin-700-normal.woff2)}}
@font-face{{font-family:"Playfair Display";font-weight:900;src:url(assets/fonts/playfair-display-latin-900-normal.woff2)}}
@font-face{{font-family:"Inter";font-weight:600;src:url(assets/fonts/inter-latin-600-normal.woff2)}}
@font-face{{font-family:"Inter";font-weight:800;src:url(assets/fonts/inter-latin-800-normal.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#F2F0EC}}
#root{{position:relative;width:1080px;height:1920px;background:#F2F0EC;color:#1A1A1A;font-family:Inter}}
.scene{{position:absolute;inset:0}}
.grain{{position:absolute;inset:0;background:url(assets/grain.png);pointer-events:none;z-index:50}}
.head{{position:absolute;left:70px;right:70px;top:190px;font-family:"Playfair Display";font-weight:900;font-size:104px;line-height:1.02;text-align:center;letter-spacing:-1px}}
.head.small{{font-size:120px}}
.head em{{font-style:normal;color:#D96B43}}
.center{{position:absolute;left:190px;top:600px;width:700px;height:700px}}
.center svg{{width:100%;height:100%}}
.map{{position:absolute;left:0;top:380px;width:1080px;height:1080px}}
.map.mini{{left:240px;top:560px;width:600px;height:600px}}
.globe{{left:40px;top:420px;width:1000px;height:1000px}}
.xmark{{position:absolute;left:0;right:0;top:520px;text-align:center;font-family:Inter;font-weight:800;font-size:640px;line-height:1;color:#C23B3B;text-shadow:0 8px 0 rgba(0,0,0,.15)}}
.sticker{{position:absolute;right:70px;top:1120px;background:#FFE34D;border:7px solid #1A1A1A;padding:18px 30px;font-family:Inter;font-weight:800;font-size:56px;line-height:1.05;transform:rotate(6deg);box-shadow:10px 10px 0 #1A1A1A}}
.sticker.big{{left:90px;right:auto;top:470px;font-size:84px;transform:rotate(-7deg);background:#F2F0EC}}
.banner{{position:absolute;left:0;right:0;top:1150px;margin:auto;width:max-content;background:#1A1A1A;color:#F2F0EC;font-family:"Playfair Display";font-weight:900;font-size:110px;padding:6px 40px}}
.dots{{position:absolute;left:0;right:0;top:700px;text-align:center;font-family:"Playfair Display";font-weight:900;font-size:300px;color:#D96B43}}
.card{{position:absolute;left:150px;right:150px;top:170px;background:#fff;border:6px solid #1A1A1A;box-shadow:12px 12px 0 rgba(0,0,0,.15);padding:24px;text-align:center;transform:rotate(-2deg)}}
.card .yr{{font-family:"Playfair Display";font-weight:900;font-size:150px;line-height:1;color:#D96B43}}
.card .who{{font-family:Inter;font-weight:800;font-size:52px;letter-spacing:1px}}
.tag{{position:absolute;background:#1A1A1A;color:#F2F0EC;font-family:Inter;font-weight:800;font-size:42px;padding:8px 18px;letter-spacing:3px}}
.people{{position:absolute;left:120px;right:120px;top:820px;display:flex;justify-content:space-around}}
.person{{width:240px;text-align:center}}.person svg{{width:200px;height:275px}}
.plabel{{font-family:Inter;font-weight:800;font-size:42px;letter-spacing:4px;margin-top:6px}}
.pin{{position:absolute;left:0;right:0;top:1200px;text-align:center;font-family:Inter;font-weight:800;font-size:48px;letter-spacing:3px}}
.hlword{{position:absolute;left:0;right:0;top:220px;text-align:center;font-family:"Playfair Display";font-weight:900;font-size:120px}}
.hlword span{{background:linear-gradient(#FFE34D,#FFE34D) no-repeat 0 85%/0% 100%;padding:0 10px}}
.bub{{position:absolute;background:#fff;border:7px solid #1A1A1A;border-radius:40px;padding:20px 40px;font-family:"Playfair Display";font-weight:900;font-size:100px;box-shadow:10px 10px 0 #1A1A1A}}
.ticket{{position:absolute;width:300px;background:#fff;border:4px solid #1A1A1A;padding:20px;font-family:Inter;font-weight:600;font-size:30px;line-height:1.3;box-shadow:6px 6px 0 rgba(0,0,0,.2)}}
.ticket b{{font-weight:800;color:#D96B43;font-size:36px}}
.counter{{position:absolute;left:0;right:0;top:170px;margin:auto;width:max-content;background:#1A1A1A;color:#F2F0EC;font-family:Inter;font-weight:800;font-size:72px;padding:10px 40px;z-index:5}}
.tm{{position:absolute;left:0;right:0;top:420px;text-align:center;font-family:"Playfair Display";font-weight:900;font-size:620px;line-height:1}}
.strike{{position:absolute;left:170px;width:740px;top:700px;height:46px;background:#C23B3B;transform-origin:left center;transform:rotate(-20deg)}}
.sub{{position:absolute;left:0;right:0;top:1170px;text-align:center;font-family:Inter;font-weight:800;font-size:66px;letter-spacing:4px}}
.endcard{{position:absolute;inset:0;background:#1A1A1A;color:#F2F0EC;display:flex;flex-direction:column;align-items:center;justify-content:center;z-index:40}}
.fn{{font-family:"Playfair Display";font-weight:900;font-size:170px}}
.fns{{font-family:Inter;font-weight:600;font-size:40px;letter-spacing:2px;color:#D96B43;margin-top:10px}}
.cap{{position:absolute;left:0;right:0;top:1440px;display:flex;justify-content:center;z-index:45}}
.cap .box{{background:#fff;border:5px solid #1A1A1A;padding:12px 26px;max-width:920px;text-align:center;font-family:Inter;font-weight:800;font-size:76px;line-height:1.08;letter-spacing:-.5px;box-shadow:8px 8px 0 rgba(0,0,0,.18)}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
<audio id="mix" class="clip" src="assets/audio/mix.wav" data-start="0" data-duration="{END}" data-track-index="9"></audio>
{scene_html}
{"".join(cap_html)}
<div class="grain"></div>
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{paused:true}});
{chr(10).join(A)}
{chr(10).join(cap_js)}
window.__timelines["main"] = tl;
tl.seek(0);
</script></body></html>'''
open(f'{V}/index.html','w').write(page)
if len(sys.argv) > 1: mix(sys.argv[1], f'{V}/assets/audio/mix.wav')
print('scenes', len(S), 'captions', len(chunks))
