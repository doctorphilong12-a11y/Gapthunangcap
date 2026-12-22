import streamlit as st

st.set_page_config(page_title="Gắp thú bông", page_icon="🧸", layout="wide")

# Ẩn khung mặc định của Streamlit để game chiếm trọn màn hình
st.markdown("""
<style>
header[data-testid="stHeader"], footer {display: none;}
[data-testid="stMainBlockContainer"] {padding: 0 !important; max-width: 100% !important;}
[data-testid="stAppViewContainer"], .stApp {background: #ff9a8f;}
iframe {display: block; position: fixed; inset: 0; z-index: 1; width: 100% !important; height: 100dvh !important; border: 0;}
[data-testid="stMain"] {overflow: hidden;}
</style>
""", unsafe_allow_html=True)

# Toàn bộ game (HTML, CSS, JavaScript)
GAME = r'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<title>Gắp thú bông</title>
<meta name="claude:search" content="A playable 3D claw machine arcade game in Vietnamese (game gắp thú, UFO catcher, crane game) with a blind box gift shop. The player swings a physical claw with a joystick over piles of round plush animals in a coral cabinet, or pays more for a hard gold and teal VIP cabinet with a turning floor, then trades plush for mystery boxes and opens them in 3D. 55 items to collect, coins, camera angles, difficulty levels, touch and keyboard controls.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@500;700;800&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light;--ink:#4a1430;--room:#ff9a8f;--pink:#f2476a;--sun:#ffc935;--teal:#0b7f8c;--soft:#fff1ec}
*{box-sizing:border-box;min-width:0}
[hidden]{display:none!important}
html,body{height:100%}
body{margin:0;overflow:hidden;background:var(--room);color:var(--ink);font:500 16px/1.35 "Baloo 2",system-ui,sans-serif;-webkit-user-select:none;user-select:none}
button{font:700 16px/1.1 "Baloo 2",system-ui,sans-serif;color:var(--ink);background:#fff;border:0;cursor:pointer;touch-action:manipulation}
button:disabled{cursor:default;opacity:.55}
:focus-visible{outline:3px solid var(--teal);outline-offset:2px}
h1,h2,h3,p{margin:0}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
</head>
<body>
<style>
#cv{position:fixed;inset:0;width:100%;height:100%;display:block;touch-action:none;cursor:grab}
#cv:active{cursor:grabbing}
header{position:fixed;inset:0 0 auto;padding:10px 12px;display:flex;flex-wrap:wrap;align-items:center;justify-content:flex-end;gap:8px;pointer-events:none}
header>*{pointer-events:auto}
h1{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
.pill{min-height:44px;padding:0 14px;border-radius:22px;background:#fff;font-weight:700;display:flex;align-items:center;gap:7px;box-shadow:0 3px 0 #0002;white-space:nowrap}
.pill svg{width:22px;height:22px;flex:none}
.seg{display:flex;background:#fff;border-radius:22px;padding:4px;box-shadow:0 3px 0 #0002}
.seg button{min-height:44px;padding:0 12px;border-radius:18px;background:none;white-space:nowrap}
.seg button[aria-pressed=true]{background:var(--teal);color:#fff}
#nav{order:3;flex:1 0 100%}#nav button{flex:1 1 auto}
#nav button[aria-pressed=true]{background:var(--pink)}
@media(min-width:760px){#nav{order:0;flex:none;margin-right:auto}#nav button{padding:0 20px}}
#load{position:fixed;inset:0;display:grid;place-items:center;text-align:center;padding:30px;font-weight:700;font-size:20px;pointer-events:none}
</style>
<canvas id="cv" role="img" aria-label="Khung cảnh 3D của máy gắp thú và gian hàng. Kéo để xoay góc nhìn."></canvas>
<p id="load">Đang xếp thú vào tủ...</p>
<header>
  <h1>Gắp thú bông</h1>
  <div id="nav" class="seg" role="group" aria-label="Khu vực"><button data-t="0" aria-pressed="true">Máy thường</button><button data-t="1" aria-pressed="false">Máy VIP</button><button data-t="2" aria-pressed="false">Blind box</button></div>
  <span class="pill" aria-label="Số xu"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="#e39a00"/><circle cx="12" cy="11" r="9.5" fill="#ffc935"/><path d="M12 5.5l1.7 3.6 3.9.5-2.9 2.7.8 3.9-3.5-1.9-3.5 1.9.8-3.9-2.9-2.7 3.9-.5z" fill="#e39a00"/></svg><b id="xu">15</b></span>
  <button class="pill" id="bs"><svg viewBox="0 0 24 24"><path d="M3 3h8v8H3zM13 3h8v8h-8zM3 13h8v8H3zM13 13h8v8h-8z" fill="#f2476a"/></svg><span id="cnt">0/55</span></button>
  <button class="pill" id="bo" aria-label="Cài đặt"><svg viewBox="0 0 24 24" fill="none" stroke="#4a1430" stroke-width="2.6" stroke-linecap="round"><path d="M4 7h16M4 17h16"/><circle cx="9" cy="7" r="2.6" fill="#fff"/><circle cx="15" cy="17" r="2.6" fill="#fff"/></svg></button>
</header>
<style>
#ctl{position:fixed;inset:auto 0 0;padding:0 18px 16px;display:grid;grid-template-columns:auto minmax(0,1fr) auto;grid-template-areas:"m m m" "j . g";gap:10px;align-items:end;pointer-events:none}
#ctl>*{pointer-events:auto}
#mid{grid-area:m;display:grid;gap:8px;justify-items:center;pointer-events:none}
#mid button{pointer-events:auto}
#msg{background:#4a1430;color:#fff;border-radius:18px;padding:7px 16px;text-align:center;line-height:1.25;font-size:15px;max-width:520px}
#rw{display:flex;gap:8px}#rw .seg button{padding:0 11px}
#nud{min-height:52px;padding:0 13px;background:var(--sun)}
#joy{grid-area:j;width:124px;height:124px;border-radius:50%;background:radial-gradient(circle,#c22b4e 0 26%,#fff 27% 60%,#ffe0da 61%);box-shadow:0 6px 0 #0003;position:relative;touch-action:none;cursor:pointer}
#joy svg{position:absolute;inset:0;fill:#f2476a}
#nub{position:absolute;left:50%;top:50%;width:62px;height:62px;margin:-34px 0 0 -31px;border-radius:50%;background:radial-gradient(circle at 35% 28%,#ffd0d8 0 9%,#ff6d89 22%,#e02d55 70%,#b81b43);box-shadow:0 7px 0 #8f1230}
#go{grid-area:g;width:104px;height:104px;margin-bottom:10px;border-radius:50%;background:radial-gradient(circle at 40% 28%,#ffe48f,var(--sun) 55%);font-size:25px;font-weight:800;box-shadow:0 9px 0 #c98500,0 9px 0 6px #fff}
#go small{display:block;font-size:14px;font-weight:700}
#go:active{transform:translateY(6px);box-shadow:0 3px 0 #c98500,0 3px 0 6px #fff}
#go:disabled{background:#f3d5cf;color:#93646f;opacity:1;box-shadow:0 9px 0 #cda59f,0 9px 0 6px #fff}
@media(min-width:760px){#ctl{grid-template-areas:"j m g";padding:0 34px 26px}#rw .seg button{padding:0 15px}#joy{width:150px;height:150px}#nub{width:74px;height:74px;margin:-41px 0 0 -37px}#go{width:124px;height:124px}}
@media(max-height:520px){#msg{font-size:13px;padding:4px 12px}}
</style>
<div id="ctl">
  <div id="mid"><p id="msg" role="status">Gạt cần cho càng đung đưa tới con thú bạn thích rồi bấm Gắp.</p>
    <div id="rw"><div id="vw" class="seg" role="group" aria-label="Góc nhìn"><button data-v="0" aria-pressed="true">Trước</button><button data-v="1" aria-pressed="false">Trái</button><button data-v="2" aria-pressed="false">Phải</button><button data-v="3" aria-pressed="false">Trên</button></div><button id="nud" class="pill">Huých</button></div></div>
  <div id="joy" role="application" aria-label="Cần gạt. Dùng phím mũi tên để di chuyển."><svg viewBox="0 0 100 100"><path d="M50 4l6 8H44zM50 96l6-8H44zM4 50l8-6v12zM96 50l-8-6v12z"/></svg><div id="nub"></div></div>
  <button id="go">Gắp</button>
</div>
<style>
.sheet{position:fixed;left:50%;bottom:0;transform:translateX(-50%);width:min(640px,100%);background:#fff;border-radius:28px 28px 0 0;padding:14px 16px 18px;text-align:center}
.sr{display:grid;grid-template-columns:52px minmax(0,1fr) 52px;align-items:center;gap:8px}
.sr>button{width:52px;height:52px;border-radius:50%;background:var(--soft);display:grid;place-items:center}.sr svg{width:24px;fill:var(--ink)}
.sheet h2{font-size:26px;font-weight:800;line-height:1.1}
.figs{display:flex;justify-content:center;gap:6px;margin:6px 0}
.figs span{width:62px;height:62px;border-radius:16px;background:var(--soft)}.figs img{width:100%;display:block}
.no img{filter:brightness(0);opacity:.16}
.chips{display:flex;flex-wrap:wrap;justify-content:center;gap:6px;margin-bottom:10px}
.chips span{background:var(--soft);border-radius:14px;padding:5px 11px;font-weight:700;font-size:15px}
.chips .ok{background:#c9f0dc;color:#0c5436}
.bt{display:flex;flex-wrap:wrap;gap:8px}
.bt button{flex:1 1 auto;min-height:50px;border-radius:18px;background:var(--soft);padding:0 14px}
.bt .pri,.pri{background:var(--pink)!important;color:#fff!important}
#tk{background:var(--sun)}
</style>
<section id="sp" class="sheet" hidden aria-label="Gian hàng blind box">
  <div class="sr"><button id="pv" aria-label="Hộp trước"><svg viewBox="0 0 24 24"><path d="M16 3v18L5 12z"/></svg></button><div><h2 id="sn"></h2><p id="sd"></p></div><button id="nx" aria-label="Hộp sau"><svg viewBox="0 0 24 24"><path d="M8 3v18l11-9z"/></svg></button></div>
  <div class="figs" id="sf"></div><div class="chips" id="sc"></div>
  <div class="bt"><button id="tr" class="pri">Đổi thú lấy hộp</button><button id="tk"></button><button id="sl">Bán thú lấy xu</button></div>
</section>
<section id="ub" class="sheet" hidden aria-live="polite"><h2 id="un"></h2><p id="ut" style="margin:4px 0 12px"></p><div class="bt"><button id="uo" class="pri"></button></div></section>
<style>
#win{position:fixed;left:50%;top:40%;width:250px;margin:-150px 0 0 -125px;background:#fff;border-radius:30px;padding:16px 18px 20px;text-align:center;box-shadow:0 10px 0 #0002;transform:scale(0);visibility:hidden;transition:transform .3s cubic-bezier(.3,1.6,.5,1),visibility .3s;pointer-events:none}
#win.on{transform:none;visibility:visible}
#win img{width:170px;height:170px;display:block;margin:auto}
#win b{display:block;font-size:27px;font-weight:800;line-height:1.1}
#win.sec{background:var(--sun)}
dialog{border:0;padding:20px;margin:0 0 0 auto;width:min(440px,100%);height:100%;max-height:none;max-width:none;background:var(--soft);color:var(--ink);overflow-y:auto}
dialog::backdrop{background:#4a143099}
dialog h2{font-size:28px;font-weight:800;line-height:1.1}
dialog h3{font-size:20px;font-weight:800;margin:20px 0 8px}
.hd{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-bottom:10px}
.hd button{min-height:44px;padding:0 18px;border-radius:22px;flex:none}
.gr{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.gr li{position:relative;background:#fff;border-radius:18px;padding:6px 4px 10px;text-align:center;line-height:1.15;font-weight:700;font-size:15px}
.gr li.s{background:var(--sun)}
.gr img{display:block;width:min(100%,96px);margin:auto}
.gr small{display:block;font-size:13px;font-weight:500}
.gr i{position:absolute;top:6px;right:6px;background:var(--teal);color:#fff;border-radius:12px;padding:4px 8px;font:700 13px/1 "Baloo 2",sans-serif}
.gr li.on{box-shadow:inset 0 0 0 4px var(--pink)}
.gr .st{display:flex;justify-content:center;align-items:center;gap:6px;margin-top:6px}
.gr .st button{width:44px;height:44px;border-radius:14px;background:var(--soft);font-size:24px}
.ft{position:sticky;bottom:-20px;margin:14px -20px -20px;padding:12px 20px 18px;background:var(--soft);box-shadow:0 -3px 0 #0001}
fieldset{border:0;margin:0 0 18px;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
legend{padding:0 0 6px;font-weight:700}
fieldset label{position:relative;min-height:48px;display:grid;place-items:center;background:#fff;border-radius:16px;font-weight:700}
fieldset input{position:absolute;inset:0;width:100%;height:100%;margin:0;opacity:0;cursor:pointer}
fieldset label:has(:checked){background:var(--teal);color:#fff}
fieldset label:has(:focus-visible){outline:3px solid var(--ink)}
.act{display:grid;gap:8px}.act button{min-height:48px;border-radius:16px}
.tip{margin-top:16px;line-height:1.45}
</style>
<div id="win"><img id="wi" alt=""><b id="wn"></b><span id="wt"></span></div>
<dialog id="ds" aria-labelledby="h2s"><div class="hd"><h2 id="h2s">Bộ sưu tập</h2><button data-x>Đóng</button></div><p id="sum"></p><div id="shelf"></div></dialog>
<dialog id="dt" aria-labelledby="h2t"><div class="hd"><h2 id="h2t"></h2><button data-x>Đóng</button></div><p id="tp"></p><ul id="tg" class="gr" style="margin-top:12px"></ul><div class="ft"><div class="chips" id="tc"></div><div class="bt"><button id="ta">Chọn giúp tui</button><button id="tb" class="pri"></button></div></div></dialog>
<dialog id="do" aria-labelledby="h2o"><div class="hd"><h2 id="h2o">Cài đặt</h2><button data-x>Đóng</button></div>
  <fieldset id="lv"><legend>Độ khó của máy thường</legend><label><input type="radio" name="lv" id="lv0">Dễ</label><label><input type="radio" name="lv" id="lv1">Vừa</label><label><input type="radio" name="lv" id="lv2">Khó</label></fieldset>
  <div class="act"><button id="mix">Xáo thú trong tủ</button><button id="neu">Đổi lứa thú mới (3 xu)</button><button id="snd"></button><button id="rst">Chơi lại từ đầu</button></div>
  <p class="tip"><b>Càng gắp:</b> càng đung đưa theo tay gạt và đụng vào thú thật. Kẹp lệch thì thú trượt ra, may thì dính hai con một lúc.</p>
  <p class="tip"><b>Huých máy:</b> mỗi lượt được huých một lần. Thú sắp rớt có khi lăn vào máng, mà cũng có khi đang kẹp lại văng ra.</p>
  <p class="tip"><b>Hụt nhiều lần liên tiếp</b> thì càng sẽ "sung", lượt kế kẹp chắc hơn hẳn.</p>
  <p class="tip"><b>Thưởng xu:</b> thường 2, hiếm 4, siêu hiếm 10, secret 30, thú VIP 8. Dính hai con một lượt được thêm 5.</p>
  <p class="tip"><b>Bàn phím:</b> mũi tên hoặc WASD để gạt cần, phím cách để gắp, H để huých, 1 đến 4 để đổi góc nhìn.</p></dialog>

<script src="https://cdn.jsdelivr.net/npm/three@0.158.0/build/three.min.js"></script>
<script>
if(!window.THREE)document.getElementById('load').textContent='Không tải được phần đồ hoạ 3D. Bạn kiểm tra mạng rồi tải lại trang nhé.';
else{
const $=i=>document.getElementById(i),TAU=Math.PI*2,rnd=(a,b)=>a+Math.random()*(b-a),clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),lerp=(a,b,k)=>a+(b-a)*k;
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,V3=THREE.Vector3;

/* ================= Khuôn thú bông: mọi con là một quả cầu bán kính 1 ================= */
const D='#35161f',ball=new THREE.SphereGeometry(1,40,28),bit=new THREE.SphereGeometry(1,18,14),cone=new THREE.ConeGeometry(1,1,20,3),disc=new THREE.RingGeometry(.001,1,26,5);
class Khuon{
  constructor(){this.p=[];this.n=[];this.c=[];this.i=[]}
  add(g,m,col){const o=this.p.length/3,c=new THREE.Color(col),P=g.attributes.position,N=g.attributes.normal,v=new V3(),nm=new THREE.Matrix3().getNormalMatrix(m);
    for(let k=0;k<P.count;k++){v.fromBufferAttribute(P,k).applyMatrix4(m);this.p.push(v.x,v.y,v.z);v.fromBufferAttribute(N,k).applyMatrix3(nm).normalize();this.n.push(v.x,v.y,v.z);this.c.push(c.r,c.g,c.b)}
    for(const k of g.index.array)this.i.push(k+o)}
  body(c){this.add(ball,new THREE.Matrix4(),c)}
  m(x,y,z,a,b,c,rz=0,rx=0,ry=0){return new THREE.Matrix4().compose(new V3(x,y,z),new THREE.Quaternion().setFromEuler(new THREE.Euler(rx,ry,rz)),new V3(a,b,c))}
  s(x,y,z,a,b,c,col,rz,rx){this.add(bit,this.m(x,y,z,a,b,c,rz,rx),col)}
  s2(x,y,z,a,b,c,col,rz=0,rx){this.s(x,y,z,a,b,c,col,rz,rx);this.s(-x,y,z,a,b,c,col,-rz,rx)}
  k(x,y,z,r,h,col,rz,rx,flat=1){this.add(cone,this.m(x,y,z,r,h,r*flat,rz,rx),col)}
  k2(x,y,z,r,h,col,rz=0,rx,flat){this.k(x,y,z,r,h,col,rz,rx,flat);this.k(-x,y,z,r,h,col,-rz,rx,flat)}
  /* mảng màu ôm sát mặt cầu */
  d(x,y,a,b,col,rot=0,l=1,back=1){
    const c=new V3(x,y,back*Math.sqrt(Math.max(0,1-x*x-y*y))).normalize(),u=new V3(0,1,0).cross(c).normalize(),w=c.clone().cross(u),P=disc.attributes.position,o=this.p.length/3,q=new THREE.Color(col),v=new V3(),cs=Math.cos(rot),sn=Math.sin(rot);
    for(let k=0;k<P.count;k++){const e=P.getX(k)*a,f=P.getY(k)*b;v.copy(c).addScaledVector(u,e*cs-f*sn).addScaledVector(w,e*sn+f*cs).normalize();this.n.push(v.x,v.y,v.z);v.multiplyScalar(1+.009*l);this.p.push(v.x,v.y,v.z);this.c.push(q.r,q.g,q.b)}
    for(const k of disc.index.array)this.i.push(k+o)}
  d2(x,y,a,b,col,rot=0,l,back){this.d(x,y,a,b,col,rot,l,back);this.d(-x,y,a,b,col,-rot,l,back)}
  line(pts,w,col,z){const c=new THREE.CatmullRomCurve3(pts.map(([x,y])=>z?new V3(x,y,z):new V3(x,y,Math.sqrt(Math.max(0,1-x*x-y*y))).multiplyScalar(1.01)));this.add(new THREE.TubeGeometry(c,18,w,7),new THREE.Matrix4(),col)}
  smile(y,z,w=.13){this.line([[-w,y+.01],[-w*.55,y-.06],[0,y],[w*.55,y-.06],[w,y+.01]],.017,D,z)}
  eyes(y=.05,bl='#ff8fa0',x=.36){this.d2(x,y,.105,.135,D,0,2);for(const s of[-x,x]){this.d(s-.035,y+.05,.04,.045,'#fff',0,3);this.d(s+.035,y-.05,.02,.022,'#fff',0,3)}if(bl)this.d2(.62,y-.22,.13,.085,bl,0,1.5)}
  muz(col,nose=D,y=-.24,a=.34,b=.25){this.s(0,y,.86,a,b,.24,col);this.s(0,y+.1,1.07,.095,.07,.06,nose);this.smile(y-.06,1.095,.1)}
  t(x,y,z,R,r,col,rx=0,rz=0){this.add(new THREE.TorusGeometry(R,r,10,36),this.m(x,y,z,1,1,1,rz,rx),col)}
  y(x,y,z,a,b,h,col,rz=0){this.add(new THREE.CylinderGeometry(a,b,h,32),this.m(x,y,z,1,1,1,rz),col)}
  q(x,y,z,w,h,d,col){this.add(new THREE.BoxGeometry(w,h,d),this.m(x,y,z,1,1,1),col)}
  done(){const g=new THREE.BufferGeometry();for(const[n,a]of[['position',this.p],['normal',this.n],['color',this.c]])g.setAttribute(n,new THREE.Float32BufferAttribute(a,3));g.setIndex(this.i);return g}
}
const T=[
{n:'Gấu nâu',k:0,f(b){b.body('#b9713a');b.s2(.66,.74,0,.32,.32,.2,'#b9713a');b.s2(.67,.75,.14,.2,.2,.1,'#efbd87');b.muz('#f5d3a5');b.eyes()}},
{n:'Thỏ hồng',k:0,f(b){b.body('#ffb0c6');b.s2(.36,1.25,0,.21,.58,.15,'#ffb0c6',-.16);b.s2(.37,1.25,.1,.11,.42,.08,'#ffe1e9',-.16);b.s(0,-.12,1.02,.08,.055,.05,'#d6336c');b.smile(-.2);b.eyes(.05,'#ff7d9d')}},
{n:'Mèo mướp',k:0,f(b){b.body('#f2a848');b.k2(.58,.92,0,.32,.55,'#f2a848',-.42,0,.6);b.k2(.57,.9,.1,.2,.36,'#ffd3c2',-.42,0,.5);b.d(0,.8,.07,.22,'#c97a1c');b.d2(.24,.78,.055,.17,'#c97a1c');b.d2(.92,.02,.14,.04,'#c97a1c');b.d2(.9,-.16,.13,.04,'#c97a1c');b.muz('#fff3df','#d6496a',-.24,.28,.2);b.eyes(.06,0)}},
{n:'Gà con',k:0,f(b){b.body('#ffd83a');b.s(0,1.1,0,.07,.2,.07,'#ffb31a',.1);b.s(.12,1.06,0,.06,.16,.06,'#ffb31a',-.6);b.s2(1,-.1,0,.12,.4,.3,'#ffc71f',.3);b.k(0,-.1,1.08,.17,.3,'#f4771c',0,1.57,.8);b.eyes(.08)}},
{n:'Ếch xanh',k:0,f(b){b.body('#6ccb5f');b.s2(.46,.84,.28,.3,.3,.3,'#6ccb5f');b.s2(.47,.88,.42,.21,.21,.2,'#fff');b.s2(.46,.89,.55,.12,.13,.1,D);b.s2(.42,.95,.63,.035,.035,.03,'#fff');b.d(0,-.62,.62,.42,'#dcf6bb');b.line([[-.42,-.06],[-.2,-.2],[0,-.23],[.2,-.2],[.42,-.06]],.022,D);b.d2(.62,-.12,.12,.08,'#ff8fa0')}},
{n:'Heo hồng',k:0,f(b){b.body('#ff9fb3');b.k2(.6,.86,.1,.28,.46,'#f0809a',-.6,.5,.5);b.s(0,-.14,.98,.28,.21,.16,'#ffc4d0');b.s2(.1,-.14,1.13,.045,.075,.03,'#b33a58');b.smile(-.46,0,.1);b.eyes(.12,'#ff7089')}},
{n:'Cánh cụt',k:0,f(b){b.body('#35507a');b.d2(.3,.08,.42,.46,'#fff');b.d(0,-.42,.72,.55,'#fff');b.s2(1,-.1,0,.12,.42,.26,'#2a4166',.3);b.k(0,-.1,1.08,.13,.26,'#ff9a1f',0,1.57,.7);b.eyes(.08)}},
{n:'Bò sữa',k:0,f(b){b.body('#fffaf2');b.s2(1,.42,0,.3,.15,.12,'#3a2b35',-.25);b.k2(.4,1.02,0,.1,.3,'#f0cf96',-.25);b.d(.5,.42,.42,.36,'#3a2b35',.4);b.d(-.72,-.45,.3,.24,'#3a2b35',.3);b.d(.2,.3,.6,.5,'#3a2b35',0,1,-1);b.s(0,-.3,.84,.42,.27,.24,'#ffc0c8');b.s2(.15,-.24,1.06,.045,.06,.03,'#b9566b');b.eyes(.1,0);b.d(.36,.1,.15,.18,'#fffaf2',0,1.4)}},
{n:'Cừu bông',k:0,f(b){b.body('#fff6ea');for(let i=0;i<9;i++){const a=i/9*TAU;b.s(Math.sin(a)*.72,.62+Math.abs(Math.cos(a))*.1,Math.cos(a)*.72*.8,.33,.3,.33,'#fffdf7')}b.s(0,.95,0,.5,.3,.5,'#fffdf7');b.d(0,-.14,.68,.62,'#f3cdb0');b.s2(1.02,.1,.1,.3,.14,.12,'#f3cdb0',-.35);b.s(0,-.2,1,.07,.05,.05,'#b9566b');b.smile(-.28);b.eyes(0)}},
{n:'Gấu trúc',k:1,f(b){b.body('#fff');b.s2(.66,.74,0,.31,.31,.2,'#2b2430');b.d2(.38,.06,.22,.28,'#2b2430',-.5);b.d2(.35,.08,.095,.115,'#fff',0,2);b.d2(.34,.07,.065,.085,D,0,3);b.s(0,-.18,1.01,.1,.065,.05,D);b.smile(-.28);b.d2(.64,-.24,.13,.08,'#ff9fae')}},
{n:'Cáo cam',k:1,f(b){b.body('#f57c32');b.k2(.6,.98,0,.34,.68,'#f57c32',-.4,0,.6);b.k2(.6,.96,.1,.2,.42,'#3b1a22',-.4,0,.5);b.d2(.52,-.42,.5,.42,'#fff4e6',-.5);b.d(0,-.5,.4,.4,'#fff4e6');b.s(0,-.18,1.03,.1,.07,.06,D);b.smile(-.3);b.eyes(.1,0)}},
{n:'Bạch tuộc',k:1,f(b){b.body('#2fc4c4');for(let i=0;i<8;i++){const a=(i+.5)/8*TAU;b.s(Math.sin(a)*.72,-.78,Math.cos(a)*.72,.27,.27,.27,i%2?'#2fc4c4':'#1ca8ad')}b.d(.4,.74,.13,.1,'#9cefe8');b.d(.12,.88,.08,.07,'#9cefe8');b.d(-.55,.62,.1,.08,'#9cefe8');b.s(0,-.2,1,.1,.1,.06,'#0a6a73');b.eyes(.04)}},
{n:'Capybara',k:1,f(b){b.body('#bd8a57');b.s2(.62,.78,0,.17,.2,.12,'#8a5c36');b.s(0,-.2,.82,.46,.34,.32,'#96663c');b.s2(.15,-.06,1.09,.06,.04,.04,D);b.line([[-.14,-.29],[0,-.35],[.14,-.29]],.018,D,1.12);b.d2(.5,.16,.12,.05,D,0,2);b.s(0,1.17,0,.24,.21,.24,'#ff9a1f');b.s(.1,1.4,0,.13,.035,.07,'#3f9c45',.4)}},
{n:'Koala',k:1,f(b){b.body('#9fb0c0');b.s2(.92,.52,-.05,.42,.42,.2,'#9fb0c0');b.s2(.93,.52,.1,.28,.28,.12,'#f7d5dc');b.s(0,-.06,1,.15,.23,.13,'#38404d');b.smile(-.42);b.eyes(.1)}},
{n:'Hổ con',k:1,f(b){b.body('#ffa02e');b.s2(.66,.74,0,.3,.3,.2,'#ffa02e');b.s2(.67,.75,.13,.18,.18,.1,'#fff0d9');b.d(0,.72,.2,.05,D);b.d(0,.57,.16,.045,D);b.d(0,.85,.13,.045,D);b.d2(.92,.12,.13,.045,D,.2);b.d2(.94,-.08,.13,.045,D);b.muz('#fff6e6','#e0566f',-.26);b.eyes(.08,0)}},
{n:'Cá nóc',k:1,f(b){b.body('#ffd65c');b.d(0,-.6,.95,.65,'#fff8e2');for(const[x,y]of[[-.5,.75],[0,.95],[.5,.75],[-.85,.4],[.85,.4]]){const z=Math.sqrt(Math.max(0,1-x*x-y*y));b.k(x*1.06,y*1.06,z*1.06,.07,.22,'#f0a52a',-Math.atan2(x,y),z*.8)}b.s2(1.05,-.08,0,.26,.17,.07,'#ffb03a',-.4);b.s(0,-.22,1,.12,.09,.07,'#f0788a');b.s(0,-.22,1.06,.05,.035,.03,D);b.eyes(.08)}},
{n:'Nhím con',k:1,f(b){b.body('#8a6248');for(let i=0;i<46;i++){const y=1-(i+.5)/46*1.75,r=Math.sqrt(1-y*y),a=i*2.4,x=Math.cos(a)*r,z=Math.sin(a)*r;if(z>.35&&y<.72)continue;const g=new THREE.Matrix4().compose(new V3(x,y,z).multiplyScalar(1.08),new THREE.Quaternion().setFromUnitVectors(new V3(0,1,0),new V3(x,y,z).normalize()),new V3(.13,.34,.13));b.add(cone,g,i%2?'#6b4731':'#a37a5a')}b.d(0,-.12,.8,.66,'#f8dcbb');b.s(0,-.12,1.04,.1,.09,.1,D);b.smile(-.3);b.eyes(.08)}},
{n:'Kỳ lân',k:2,f(b){b.body('#fff');b.k2(.55,.94,0,.18,.42,'#fff',-.4);b.k(0,1.22,.22,.15,.72,'#ffc935',0,.2);for(const[x,y,z,c]of[[-.32,.86,.4,'#ff7796'],[.05,.93,.42,'#ffc935'],[.38,.82,.4,'#38c6c6'],[-.75,.6,.05,'#38c6c6'],[-.92,.25,0,'#ff7796'],[-.98,-.1,-.05,'#ffc935']])b.s(x,y,z,.24,.2,.22,c);b.s(0,-.32,.86,.36,.23,.2,'#ffd9e4');b.s2(.12,-.28,1.05,.03,.045,.02,'#c94f74');b.eyes(.04)}},
{n:'Rồng con',k:2,f(b){b.body('#ea3a56');b.k2(.45,1.05,0,.13,.55,'#ffc935',-.35);for(const z of[.35,0,-.35,-.7])b.k(0,1.02-Math.abs(z)*.32,z,.14,.32,'#ffc935',0,z,.7);b.s2(1.02,.12,0,.14,.32,.24,'#ffc935',-.5);b.s(0,-.3,.84,.42,.28,.26,'#ffdc90');b.s2(.14,-.2,1.07,.045,.04,.03,'#a9142f');b.k2(.17,-.5,1.0,.05,.13,'#fff',3.14);b.eyes(.1,'#ff9a5f')}},
{n:'Axolotl',k:2,f(b){b.body('#ffc2d6');for(const[y,r]of[[.5,.75],[.16,1.15],[-.18,1.55]]){b.s2(1.08,y+.12,-.08,.36,.085,.09,'#ef5a8a',1.57-r);b.s2(1.22,y+.2,-.08,.1,.1,.1,'#ff8db2')}b.line([[-.3,-.16],[-.15,-.25],[0,-.27],[.15,-.25],[.3,-.16]],.02,D);b.eyes(.04,'#ff86a8',.46);b.d(.2,.78,.06,.05,'#ff9dbd');b.d(-.1,.85,.05,.04,'#ff9dbd')}},
/* Ba bé secret: nhân vật tự thiết kế */
{n:'Bé Sao',k:3,f(b){b.body('#ffe3c9');b.s(0,.34,-.2,1.04,.86,.95,'#2a4a9c');for(const[x,y]of[[-.5,.8],[.45,.86],[0,1.02],[-.85,.45],[.86,.5]])b.s(x,y+.08,.32,.06,.06,.06,'#ffe27a');for(let i=0;i<5;i++)b.k(Math.sin(i/5*TAU)*.17,1.42+Math.cos(i/5*TAU)*.17,0,.11,.26,'#ffd23b',-i/5*TAU,0,.7);b.s(0,1.42,0,.15,.15,.1,'#ffd23b');for(const s of[-1,1])b.line([[s*.36-.12,-.02],[s*.36,.07],[s*.36+.12,-.02]],.026,D);b.line([[-.1,-.24],[0,-.31],[.1,-.24]],.02,D);b.d2(.58,-.2,.14,.09,'#ff9d8c')}},
{n:'Bé Mây',k:3,f(b){b.body('#ffe8d8');for(const[x,y,z,r]of[[0,.98,.1,.48],[-.55,.8,.12,.42],[.55,.8,.12,.42],[-.92,.35,0,.36],[.92,.35,0,.36],[-.5,.6,-.6,.5],[.5,.6,-.6,.5],[0,.2,-.75,.55],[0,1.3,-.1,.28]])b.s(x,y,z,r,r*.9,r,'#e4f3ff');b.s(.95,.72,.25,.1,.16,.08,'#ff7f8f',-.7);b.s(.68,.92,.4,.1,.16,.08,'#ffd23b',-.7);b.d2(.33,-.04,.075,.075,D,0,2);b.d2(.31,-.01,.026,.026,'#fff',0,3);b.d(0,-.27,.055,.065,'#e0607a',0,2);b.d2(.56,-.24,.15,.1,'#ffb0a8')}},
{n:'Bé Dâu',k:3,f(b){b.body('#ffdcc4');b.s(0,.36,-.18,1.05,.88,.96,'#f03a52');for(const[x,y,z]of[[-.45,.95,.42],[.1,1.02,.44],[.55,.85,.42],[-.85,.6,.3],[.88,.45,.32]])b.s(x,y,z,.045,.07,.045,'#ffe9a8');for(let i=0;i<6;i++){const a=i/6*TAU;b.s(Math.sin(a)*.32,1.2,Math.cos(a)*.32-.1,.3,.07,.14,'#49b04f',0,0);}b.s(0,1.36,-.1,.06,.2,.06,'#2f8f3a',.2);b.d(-.34,-.02,.075,.09,D,0,2);b.d(-.36,.02,.028,.03,'#fff',0,3);b.line([[.23,-.01],[.34,-.07],[.45,-.01]],.026,D);b.line([[-.13,-.22],[0,-.32],[.13,-.22]],.02,D);b.d(.05,-.35,.05,.045,'#ff6f86',0,1.5);b.d2(.58,-.22,.14,.09,'#ff8f8f')}}
];
/* ================= Quà của máy VIP ================= */
const VIP=[
{n:'Gấu vàng',k:4,w:1,f(b){const g='#ffc62e';b.body(g);b.s2(.66,.74,0,.32,.32,.2,g);b.s2(.67,.75,.14,.2,.2,.1,'#fff0b8');b.muz('#fff0b8');b.eyes(.05,'#ff9d5c');for(const x of[-.3,0,.3])b.k(x,1.08+(x?0:.08),.1,.13,.4,'#f2476a');b.s(0,.95,.1,.42,.1,.3,'#f2476a')}},
{n:'Mèo thần tài',k:4,w:1,f(b){b.body('#fffaf0');b.k2(.58,.92,0,.32,.55,'#fffaf0',-.42,0,.6);b.k2(.57,.9,.1,.2,.36,'#f2476a',-.42,0,.5);b.line([[-.75,-.6],[-.4,-.76],[0,-.82],[.4,-.76],[.75,-.6]],.075,'#e02d45');b.s(0,-.84,.62,.17,.17,.13,'#ffc62e');b.d(0,.6,.2,.26,'#ffc62e');b.d(0,.6,.1,.15,'#f2476a',0,2);b.s(0,-.12,1.02,.07,.05,.05,'#f2476a');b.smile(-.22);for(const s of[-1,1])b.line([[s*.36-.12,.02],[s*.36,.11],[s*.36+.12,.02]],.026,D);b.d2(.62,-.18,.13,.085,'#ff8fa0')}},
{n:'Thỏ ngọc',k:4,w:1,f(b){b.body('#c9f2df');b.s2(.36,1.25,0,.21,.58,.15,'#c9f2df',-.16);b.s2(.37,1.25,.1,.11,.42,.08,'#7fd6b0',-.16);b.t(0,.95,0,.2,.07,'#ffd34d',1.57);b.s(0,1.02,.1,.12,.12,.12,'#fff');b.s(0,-.12,1.02,.08,.055,.05,'#1d9a78');b.smile(-.2);b.eyes(.05,'#ffa5b5');b.d(0,.5,.16,.16,'#ffd34d');b.d(.06,.53,.12,.12,'#c9f2df',0,2)}},
{n:'Rồng ngọc',k:4,w:.8,f(b){b.body('#1fb58f');b.k2(.45,1.08,0,.13,.6,'#ffd34d',-.35);b.k2(.68,.95,-.05,.08,.35,'#ffd34d',-.9);for(const z of[.35,0,-.35,-.7])b.k(0,1.02-Math.abs(z)*.32,z,.15,.36,'#f2476a',0,z,.7);b.s2(1.02,.12,0,.14,.34,.26,'#ffd34d',-.5);b.s(0,-.3,.84,.42,.28,.26,'#d8ffe9');b.s2(.14,-.2,1.07,.045,.04,.03,'#0d6b55');b.line([[-.3,-.24],[-.55,-.2],[-.72,-.34]],.03,'#ffd34d');b.line([[.3,-.24],[.55,-.2],[.72,-.34]],.03,'#ffd34d');b.eyes(.12,'#ffb36b')}},
{n:'Phượng hoàng',k:4,w:.4,f(b){b.body('#ff6a2b');for(let i=-2;i<=2;i++)b.s(i*.17,1.15-Math.abs(i)*.1,-.1,.09,.36,.09,['#ffd34d','#f2476a','#ffe89a','#f2476a','#ffd34d'][i+2],-i*.3);for(const[y,c]of[[.2,'#ffd34d'],[-.05,'#f2476a'],[-.3,'#ffb02e']])b.s2(1.08,y,-.1,.42,.12,.16,c,.5-y);b.d(0,-.45,.6,.42,'#ffe1a0');b.k(0,-.1,1.08,.13,.28,'#ffd34d',0,1.57,.8);b.eyes(.1,'#ffd34d')}},
{n:'Cá koi',k:4,w:1,f(b){b.body('#fff7ee');b.d(-.35,.62,.45,.34,'#f2542d',.4);b.d(.6,.2,.26,.34,'#f2542d',.2);b.d(.1,.2,.7,.5,'#f2542d',0,1,-1);b.d(-.75,-.3,.2,.2,'#2b2430');b.s2(1.06,-.1,0,.34,.22,.07,'#ffb79a',-.45);b.s(0,1.05,-.15,.07,.3,.34,'#f2542d',0,-.3);b.s(0,-.24,.99,.13,.09,.07,'#ff9d8c');b.s(0,-.24,1.05,.06,.035,.03,D);b.line([[-.2,-.28],[-.34,-.42]],.02,'#e8a02e');b.line([[.2,-.28],[.34,-.42]],.02,'#e8a02e');b.eyes(.08)}},
{n:'Rùa pha lê',k:4,w:1,f(b){b.body('#8fe3f2');b.s(0,.36,-.22,1.06,.84,.95,'#3aa7d8');for(const[x,y]of[[0,1.12],[-.5,.92],[.5,.92],[-.86,.55],[.86,.55]])b.s(x,y,.12,.21,.16,.24,'#d3f6ff');b.d(0,-.16,.7,.55,'#c9f4fb');b.smile(-.22);b.eyes(.02,'#ff9fb8')}},
{n:'Kỳ lân cầu vồng',k:4,w:.4,f(b){b.body('#ffe9f4');b.k2(.55,.94,0,.18,.42,'#ffe9f4',-.4);b.k(0,1.28,.22,.17,.85,'#ffd34d',0,.2);const c=['#ff5f7f','#ff9a3d','#ffd34d','#55cf83','#3fb7ea'];for(let i=0;i<10;i++){const a=-1.1+i*.245;b.s(Math.sin(a)*.98,Math.cos(a)*.95,.12-(i%2)*.3,.25,.22,.26,c[i%5])}b.s(0,-.32,.86,.36,.23,.2,'#ffc9dd');b.s2(.12,-.28,1.05,.03,.045,.02,'#c94f74');b.eyes(.04);b.d(.62,-.18,.09,.09,'#ffd34d',0,2)}},
{n:'Vé vàng',k:5,w:.9,ve:1,f(b){b.body('#ffcf45');b.d(0,.05,.72,.42,'#fff6d8');b.d(0,.05,.64,.35,'#f2476a',0,1.6);for(let i=0;i<5;i++)b.d(Math.sin(i/5*TAU)*.13,.05+Math.cos(i/5*TAU)*.13,.09,.09,'#ffe27a',0,2.6);b.d(0,.05,.11,.11,'#ffe27a',0,3);b.t(0,0,0,1.01,.05,'#e39a00',1.57)}},
{n:'Túi xu',k:5,w:1.1,xu:1,f(b){b.body('#a8432f');b.s(0,1.0,0,.34,.2,.34,'#a8432f');b.t(0,.88,0,.38,.07,'#ffcf45',1.57);for(let i=0;i<7;i++)b.s(Math.sin(i*.9)*.3,1.18+(i%3)*.04,Math.cos(i*.9)*.22,.15,.15,.05,'#ffcf45',i,i*.4);b.d(0,-.05,.42,.42,'#ffcf45');b.d(0,-.05,.32,.32,'#ffe894',0,1.8);b.d(0,-.05,.12,.2,'#e39a00',0,2.6)}}
];
/* ================= Blind box: 6 bộ, mỗi bộ 3 bé thường và 1 bé secret ================= */
const SK=['#ffdcc4','#ffe8d8','#f3c7a2','#ffd3bd'];
const mat_=(b,e,m,c='#ff9d8c')=>{ // nét mặt: e kiểu mắt, m kiểu miệng
  for(const s of[-1,1]){const x=s*.35;if(e===1||(e===2&&s>0))b.line([[x-.12,-.04],[x,.05],[x+.12,-.04]],.026,D);else if(e===3)b.line([[x-.12,.03],[x,-.05],[x+.12,.03]],.026,D);else{b.d(x,0,.075,.09,D,0,2);b.d(x-.02,.035,.026,.028,'#fff',0,3)}}
  if(m===1)b.d(0,-.27,.06,.07,'#e0607a',0,2);else if(m===2)b.smile(-.24,0,.1);else b.line([[-.11,-.22],[0,-.3],[.11,-.22]],.02,D);b.d2(.58,-.2,.14,.09,c)};
const cap=(b,c,y=.36)=>b.s(0,y,-.2,1.05,.87,.96,c);
const BOX=[
{n:'Tiệm Kẹo',d:'Mấy bé ngọt xỉu từ tiệm kẹo đầu ngõ',c:'#ff7fa8',c2:'#ffe3ee',need:[3,0,0,0,0],v:2,f:[
 {n:'Bé Kẹo Mút',f(b){b.body(SK[0]);cap(b,'#ff6f9c');b.s(0,1.42,0,.36,.36,.1,'#fff');b.t(0,1.42,.06,.25,.05,'#ff4f86');b.t(0,1.42,.08,.1,.05,'#ff4f86');mat_(b,0,0)}},
 {n:'Bé Kẹo Bông',f(b){b.body(SK[1]);for(let i=0;i<13;i++){const a=i*2.4,r=.35+i*.05;b.s(Math.sin(a)*r,1.12-i*.055,Math.cos(a)*r*.8-.22,.42,.36,.42,i%2?'#ffc0de':'#bfe4ff')}mat_(b,1,1)}},
 {n:'Bé Donut',f(b){b.body(SK[3]);b.t(0,.86,-.05,.6,.3,'#d99a5b',1.57);b.t(0,.93,-.05,.6,.28,'#ff8fb7',1.57);for(let i=0;i<14;i++){const a=i/14*TAU;b.s(Math.sin(a)*(.5+(i%3)*.1),1.2,Math.cos(a)*(.5+(i%3)*.1)-.05,.07,.03,.03,['#fff','#ffd23b','#4bb8e8','#6ccb5f'][i%4],0,i)}mat_(b,2,0)}},
 {n:'Bé Kem Cầu Vồng',f(b){b.body(SK[1]);cap(b,'#fff0b8',.3);b.s(0,.98,0,.6,.42,.6,'#ff9dbd');b.s(0,1.38,0,.46,.36,.46,'#9fe3c8');b.s(0,1.72,0,.32,.28,.32,'#a9d4ff');b.s(0,2.0,0,.1,.1,.1,'#e8304f');for(let i=0;i<9;i++)b.s(Math.sin(i*2.1)*.5,1.02+(i%3)*.22,Math.cos(i*2.1)*.5,.05,.05,.05,'#ffd23b');mat_(b,1,1)}}]},
{n:'Vườn Rau Củ',d:'Hái ở vườn nhà nội, còn dính sương',c:'#5fb85a',c2:'#e9f8d6',need:[5,0,0,0,0],v:4,f:[
 {n:'Bé Cà Rốt',f(b){b.body(SK[0]);cap(b,'#ff8a2b');for(const[x,y,r]of[[-.3,1.35,.45],[0,1.5,0],[.3,1.35,-.45]])b.s(x,y,-.1,.11,.36,.11,'#4fae49',r);b.line([[-.3,.72],[-.05,.68]],.02,'#d9641a',.86);mat_(b,1,0)}},
 {n:'Bé Nấm',f(b){b.body('#fff1de');b.s(0,.66,0,1.3,.66,1.3,'#e8384f');for(const[x,y,z,r]of[[0,1.24,.4,.2],[-.65,.98,.7,.2],[.68,1.0,.62,.17],[.1,.82,1.18,.13],[-1.05,.8,.1,.16],[1.08,.78,0,.16]])b.s(x,y,z,r,r*.6,r,'#fff');mat_(b,0,1)}},
 {n:'Bé Bí Ngô',f(b){b.body(SK[2]);for(let i=0;i<9;i++){const a=Math.PI*.5+(i-4)*.42+Math.PI;b.s(Math.cos(a)*.52,.42,Math.sin(a)*.5-.12,.42,.72,.42,i%2?'#ff9a2e':'#f58220')}b.s(0,.72,.0,.75,.5,.7,'#ff9a2e');b.s(.04,1.32,-.05,.1,.22,.1,'#4c7f36',-.2);mat_(b,2,0)}},
 {n:'Bé Sen',f(b){b.body(SK[1]);for(let r=0;r<2;r++)for(let i=0;i<9;i++){const a=(i+r*.5)/9*TAU,R=.72-r*.28;b.s(Math.sin(a)*R,.88+r*.3,Math.cos(a)*R-.05,.2,.42,.12,r?'#ffc4dc':'#ff8fbb',-Math.sin(a)*.6,Math.cos(a)*.6)}b.s(0,1.12,-.05,.24,.16,.24,'#ffd84d');mat_(b,3,0)}}]},
{n:'Quán Việt Nam',d:'Đậm vị quê nhà, đói bụng ráng chịu',c:'#e0452f',c2:'#ffe9b8',need:[4,1,0,0,0],v:4,f:[
 {n:'Bé Nón Lá',f(b){b.body(SK[2]);b.s(0,.42,-.25,1.03,.74,.92,'#2b2028');b.k(0,1.02,0,1.35,.8,'#f0dba6');b.t(0,.63,0,1.33,.035,'#c9a85e',1.57);b.t(0,.95,0,.8,.02,'#d9bd78',1.57);b.t(0,1.16,0,.45,.02,'#d9bd78',1.57);mat_(b,1,0)}},
 {n:'Bé Bánh Chưng',f(b){b.body(SK[0]);b.q(0,1.05,0,1.15,.55,1.1,'#4a8f3c');b.q(0,1.05,0,.12,.58,1.13,'#f3e3a8');b.q(0,1.05,0,1.18,.58,.12,'#f3e3a8');b.s(.0,1.38,0,.14,.08,.14,'#e8304f');mat_(b,0,2)}},
 {n:'Bé Trà Sữa',f(b){b.body(SK[1]);b.y(0,1.05,-.05,.78,.6,.8,'#e8bd8c');b.y(0,1.5,-.05,.84,.84,.1,'#fff');b.y(.2,1.85,-.05,.09,.09,.85,'#f2476a',-.15);for(let i=0;i<9;i++)b.s(Math.sin(i*.72-2.9)*.66,.82+(i%2)*.14,Math.cos(i*.72-2.9)*-.66-.05,.1,.1,.1,'#4a2a20');mat_(b,2,1)}},
 {n:'Bé Phở',f(b){b.body(SK[3]);b.s(0,.95,0,1.02,.5,1.0,'#fff');b.t(0,1.1,0,.97,.06,'#2f6fc4',1.57);b.y(0,1.13,0,.94,.94,.06,'#f0b45c');for(let i=0;i<6;i++)b.t(rnd(-.35,.35),1.18,rnd(-.3,.3),.3,.045,'#fff6df',1.57);b.s(0,1.2,0,.82,.3,.8,'#ffeec2');b.s(-.32,1.42,.42,.32,.09,.2,'#b8604a',.25,.5);b.s(.34,1.4,.42,.3,.09,.2,'#a9523d',-.25,.5);b.y(.5,1.75,-.1,.035,.05,1.1,'#8a4a2a',-.45);b.y(.68,1.7,-.1,.035,.05,1.1,'#8a4a2a',-.55);for(let i=0;i<8;i++)b.s(Math.sin(i*2)*.5,1.42,Math.cos(i*2)*.45,.09,.05,.09,'#55b34f');mat_(b,1,1)}}]},
{n:'Đại Dương',d:'Lặn một hơi là gặp cả đám',c:'#1c9fc9',c2:'#d6f6ff',need:[4,3,0,0,0],v:5,f:[
 {n:'Bé Sứa',f(b){b.body(SK[1]);b.s(0,.62,-.08,1.16,.72,1.08,'#b8a4f5');for(let i=0;i<9;i++){const a=(i-4)*.42+Math.PI;b.s(Math.sin(a)*1.02,-.1-(i%2)*.15,Math.cos(a)*.95-.05,.1,.6,.1,i%2?'#d8caff':'#ff9fd0')}b.s(-.4,1.12,.5,.16,.09,.12,'#efe7ff',.4);mat_(b,3,1)}},
 {n:'Bé Vỏ Sò',f(b){b.body(SK[0]);for(let i=0;i<9;i++){const a=(i-4)*.36;b.s(Math.sin(a)*.82,.35+Math.cos(a)*.82,-.32,.2,.5,.2,i%2?'#ffd0c2':'#ff9f93',-a)}b.s(0,.4,-.3,.95,.8,.75,'#ffb7a8');b.s(.62,.72,.5,.13,.13,.13,'#fff');mat_(b,1,0)}},
 {n:'Bé Thuyền Trưởng',f(b){b.body(SK[2]);b.s(0,.42,-.28,1.02,.7,.9,'#6b3d24');b.y(0,.92,0,.86,.78,.24,'#1d3f73');b.s(0,1.12,0,1.0,.24,.95,'#fff');b.s(0,.8,.72,.6,.07,.32,'#142c52',0,.25);b.t(0,1.0,.86,.1,.035,'#ffd23b');b.k(0,.98,.88,.05,.26,'#ffd23b');mat_(b,2,0)}},
 {n:'Bé Ngọc Trai',f(b){b.body('#fff3f0');b.s(0,.42,-.25,1.05,.78,.93,'#7fd8d4');for(let i=0;i<9;i++){const a=(i-4)*.33;b.s(Math.sin(a)*.9,.62+Math.cos(a)*.34,.35*Math.cos(a)+.05,i===4?.22:.13,i===4?.22:.13,.14,i===4?'#ffe4f1':'#fff')}b.k(0,1.4,.2,.14,.4,'#ffd23b');b.s2(1.0,-.15,.1,.1,.1,.1,'#fff');mat_(b,1,1,'#ffa5c4')}}]},
{n:'Vũ Trụ',d:'Rớt xuống từ một ngôi sao băng',c:'#4a4fb0',c2:'#dfe2ff',need:[3,4,1,0,0],v:6,f:[
 {n:'Bé Phi Hành Gia',f(b){b.body(SK[0]);b.s(0,.16,-.3,1.16,1.12,.98,'#f4f7fb');b.t(0,.02,.42,.96,.13,'#cdd6e2');b.s2(1.12,0,.1,.16,.26,.26,'#ff7a45');b.y(.5,1.36,-.1,.03,.03,.45,'#8d97a5');b.s(.5,1.62,-.1,.09,.09,.09,'#ff4d5e');mat_(b,0,1)}},
 {n:'Bé Sao Thổ',f(b){b.body('#ffd9a0');b.s(0,.4,-.2,1.05,.84,.95,'#f0a04b');b.d(-.3,.78,.2,.06,'#ffd08a');b.t(0,.5,-.05,1.4,.09,'#b98cf0',1.32,.15);b.t(0,.5,-.05,1.2,.05,'#e3ccff',1.32,.15);mat_(b,1,0)}},
 {n:'Bé Trăng',f(b){b.body('#fff0c9');for(let i=0;i<15;i++){const a=-.5+i*.19;b.s(Math.cos(a+.5)*1.0,Math.sin(a+.5)*1.0+.1,-.2,.1+Math.sin(i/14*Math.PI)*.26,.1+Math.sin(i/14*Math.PI)*.26,.3,'#ffd84d')}b.k(-.95,.95,-.1,.1,.24,'#fff6b8');mat_(b,3,0)}},
 {n:'Bé Ngân Hà',f(b){b.body('#ffe0ee');cap(b,'#37307f',.32);for(let i=0;i<22;i++){const a=i*2.4,y=.35+(i/22)*.8,r=Math.sqrt(Math.max(.05,1.05-(y-.32)*(y-.32)*1.35));b.s(Math.sin(a)*r,y,Math.cos(a)*r*.92-.2,.05,.05,.05,['#fff','#ffd84d','#ff8fd0','#7fe6ff'][i%4])}b.t(0,1.25,-.1,.55,.05,'#ff8fd0',1.3);b.t(0,1.25,-.1,.42,.05,'#7fe6ff',1.3);b.s(0,1.3,-.1,.2,.2,.2,'#ffe27a');mat_(b,2,1,'#ff8fd0')}}]},
{n:'Xứ Cổ Tích',d:'Chỉ dành cho dân săn thú thứ thiệt',c:'#d99a1c',c2:'#fff0c4',need:[4,4,2,0,1],v:8,f:[
 {n:'Bé Hoàng Tử',f(b){b.body(SK[1]);b.s(0,.42,-.28,1.03,.72,.9,'#e8b04a');b.y(0,.98,0,.62,.6,.22,'#ffc62e');for(let i=0;i<7;i++){const a=i/7*TAU;b.k(Math.sin(a)*.58,1.24,Math.cos(a)*.58,.13,.36,'#ffc62e');b.s(Math.sin(a)*.58,1.44,Math.cos(a)*.58,.06,.06,.06,'#f2476a')}b.s(0,.98,.62,.09,.09,.05,'#2f8fe0');mat_(b,0,0)}},
 {n:'Bé Phù Thuỷ',f(b){b.body(SK[0]);b.s(0,.42,-.3,1.04,.75,.9,'#ff9a3d');b.y(0,.78,0,1.3,1.36,.08,'#5a3a8f');b.k(0,1.35,0,.72,1.15,'#5a3a8f',-.12);b.y(0,.9,0,.7,.74,.16,'#6ccb5f');b.q(0,.9,.72,.24,.2,.06,'#ffc62e');mat_(b,2,2)}},
 {n:'Bé Hiệp Sĩ',f(b){b.body(SK[2]);b.s(0,.26,-.22,1.1,1.02,.98,'#b9c4d2');b.s(0,.62,.4,.86,.2,.62,'#dfe6ef',0,-.25);for(let i=0;i<7;i++)b.s(0,1.3-i*.07+(i<2?0:.02),.25-i*.2,.12,.26,.18,'#e8304f');b.s2(1.02,.3,.1,.14,.14,.14,'#ffc62e');mat_(b,0,0)}},
 {n:'Bé Tiên Ánh Sáng',f(b){b.body('#fff0e2');b.s(0,.42,-.27,1.04,.75,.92,'#ffe48a');b.s2(.95,-.35,-.05,.3,.5,.3,'#ffe48a');b.t(0,1.45,0,.48,.06,'#ffd23b',1.45);b.s2(1.35,.45,-.35,.5,.24,.08,'#e3f6ff',.6);b.s2(1.3,.02,-.35,.36,.18,.08,'#ffdff0',-.3);for(let i=0;i<5;i++)b.s((i-2)*.32,.98-Math.abs(i-2)*.08,.35,.1,.1,.08,i%2?'#ff9fc4':'#fff');mat_(b,1,1,'#ffa5b5')}}]}
];
const FIG=BOX.flatMap((s,i)=>s.f.map((t,j)=>Object.assign(t,{k:j===3?7:6,box:i})));
const DEX=[...T,...VIP.filter(t=>t.k===4),...FIG],BY=Object.fromEntries([...DEX,...VIP].map(t=>[t.n,t]));
const KIND=['Thường','Hiếm','Siêu hiếm','Secret','VIP','Quà','Blind box','Blind box secret'],PAY=[2,4,10,30,8],SELL=[1,3,8,0,12],SECRET=.02;

/* ================= Lưu tiến trình ================= */
const KEY='gapthu1';let S={xu:15,got:{},lv:0,snd:true,ve:0};
try{Object.assign(S,JSON.parse(localStorage.getItem(KEY)||'{}'))}catch(e){}
if(!S.bag)S.bag={...S.got}; // got: đã từng có, bag: đang cầm để đổi hoặc bán
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}},say=t=>{$('msg').textContent=t};
const COST=[1,10];let tab=0,mc=0,nud=1;
function ui(){
  $('xu').textContent=S.xu;const c=COST[mc],poor=S.xu<c;
  $('go').innerHTML=mc===0&&poor?'+5 xu':`Gắp<small>${c} xu</small>`;$('go').disabled=claw.st!=='idle'||(mc===1&&poor);
  const u=DEX.filter(t=>S.got[t.n]).length;$('cnt').textContent=u+'/'+DEX.length;$('bs').setAttribute('aria-label',`Bộ sưu tập, có ${u} trên ${DEX.length} món`);
  $('nud').disabled=!nud;$('snd').textContent='Âm thanh: '+(S.snd?'bật':'tắt');
}
function shelf(){
  const u=DEX.filter(t=>S.got[t.n]).length,cell=t=>{const n=S.got[t.n]|0,h=(t.k===3||t.k===7)&&!n,g=t.k<6?S.bag[t.n]|0:n;return `<li class="${n?'':'no'}${t.k===3||t.k===7?' s':''}"><img src="${t.src}" alt="">${g?`<i>×${g}</i>`:''}${h?'???':t.n}<small>${KIND[t.k]}</small></li>`};
  $('sum').textContent=`Đã có ${u}/${DEX.length} món. Con số trên góc là số bạn đang giữ.`;
  $('shelf').innerHTML=[['Thú máy thường',T],['Thú máy VIP',VIP.filter(t=>t.k===4)],...BOX.map(b=>['Blind box '+b.n,b.f])].map(([h,l])=>`<h3>${h} (${l.filter(t=>S.got[t.n]).length}/${l.length})</h3><ul class="gr">${l.map(cell).join('')}</ul>`).join('');
}
/* ================= Âm thanh ================= */
let ac;
function beep(f,d=.1,type='square',v=.05,to=f,at=0){if(!S.snd)return;try{ac=ac||new (window.AudioContext||window.webkitAudioContext)();if(ac.state==='suspended')ac.resume();
  const o=ac.createOscillator(),g=ac.createGain(),t=ac.currentTime+at;o.type=type;o.frequency.setValueAtTime(f,t);o.frequency.exponentialRampToValueAtTime(to,t+d);g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(g).connect(ac.destination);o.start(t);o.stop(t+d)}catch(e){}}
const tune=(a,s=.1)=>a.forEach((f,i)=>beep(f,.2,'triangle',.12,f,i*s));

/* ================= Vật lý ================= */
const R=2,CH=-.76,CZ=.76,CW=.06,WH=.95,HOME=[-1.4,1.4],LIM=1.5,RAIL=4.42,TOP=3.5,GR=.0016,DISC=[.4,-.4,1.55];
const boxes=[[CH,CH+CW,CZ-CW,R],[-R,CH+CW,CZ-CW,CZ]];
/* G: lực khép càng, w: còn lại bao nhiêu lực khi lên tới đỉnh, f: độ bám, d: độ tắt dần của cú đung đưa */
const LV=[{G:.0009,w:.8,f:.05,d:1.8},{G:.00053,w:.65,f:.035,d:1.4},{G:.00032,w:.6,f:.03,d:1.1}],LX={G:.00038,w:.55,f:.03,d:1.1};
const claw={x:HOME[0],z:HOME[1],y:TOP,vx:0,vz:0,ax:0,az:0,wx:0,wz:0,st:'idle',t:0,th:[.42,.42,.42],tp:[.42,.42,.42],res:0,rc:0,luck:1,had:0,won:0};
const pit=[0,0];let lucky=false,toys=[],spawn=[],spin=.45,disca=0;const store=[null,null];
const cfg=()=>mc?LX:LV[S.lv];
function pick(){
  if(mc){let r=Math.random()*VIP.reduce((a,t)=>a+t.w,0);return VIP.find(t=>(r-=t.w)<0)||VIP[0]}
  const sec=toys.filter(t=>t.t.k===3).length;let r=Math.random(),k;if(r<SECRET&&sec<2)k=3;else{r=Math.random();k=r<.09?2:r<.38?1:0}const l=T.filter(t=>t.k===k);return l[Math.random()*l.length|0]}
const qv=new THREE.Quaternion(),ev=new THREE.Euler(),ax=new V3();
function make(x,y,z){const t=pick(),m=new THREE.Mesh(t.geo,t.k>2?shiny:plush),r=mc?(t.k===5?.42:rnd(.46,.54)):t.k===3?.47:rnd(.42,.48);m.scale.setScalar(r);m.castShadow=m.receiveShadow=true;
  if(t.k===3||t.k===5)m.add(sparks());scene.add(m);
  const o={t,m,r,x,y,z,px:x,py:y,pz:z,s:0,sv:0,ly:0,w:Math.pow(.45/r,2),tq:new THREE.Quaternion().setFromEuler(new THREE.Euler(rnd(-.6,-.2),rnd(-.55,.55),rnd(-.3,.3)))};
  m.quaternion.copy(o.tq);toys.push(o);return o}
const drop=t=>{scene.remove(t.m)};
/* các điểm va chạm trên 3 ngón càng và đầu càng */
const PT=[[.42,-.28,.06],[.52,-.54,.06],[.47,-.84,.06],[.34,-1.03,.07],[.18,-1.14,.085]],SPH=[];
for(let i=0;i<3;i++)for(const p of PT)SPH.push({i,p,r:p[2],x:0,y:0,z:0,ox:0,oy:0,oz:0,tx:0,ty:0,tz:0});
SPH.push({i:-1,p:[0,-.12],r:.2,x:0,y:0,z:0,ox:0,oy:0,oz:0,tx:0,ty:0,tz:0});
const len=()=>RAIL-claw.y,rq=new THREE.Quaternion(),vv=new V3();
const hx=()=>claw.x+Math.sin(claw.ax)*len(),hz=()=>claw.z+Math.sin(claw.az)*len();
function pose(){
  const c=claw,L=len();rq.setFromEuler(ev.set(-c.az,0,c.ax));
  for(const s of SPH){s.ox=s.x;s.oy=s.y;s.oz=s.z;
    if(s.i<0)vv.set(0,-L+s.p[1],0);
    else{const a=c.th[s.i],cs=Math.cos(a),sn=Math.sin(a),px=s.p[0]*cs-s.p[1]*sn,py=s.p[0]*sn+s.p[1]*cs,f=s.i*TAU/3+Math.PI/2,cf=Math.cos(f),sf=-Math.sin(f);
      vv.set(-py*cf,px,-py*sf).applyQuaternion(rq);s.tx=vv.x;s.ty=vv.y;s.tz=vv.z;vv.set((.12+px)*cf,-L-.1+py,(.12+px)*sf)}
    vv.applyQuaternion(rq);s.x=c.x+vv.x;s.y=RAIL+vv.y;s.z=c.z+vv.z}
}
function step(){
  const c=claw,gf=cfg().f*(lucky?1.6:1),wp=c.st==='close'||c.st==='lift'||c.st==='carry'||c.st==='wait'?.5:c.st==='drop'?.25:0;c.res=0;pose();
  const w=mc?spin/120:0;
  for(const t of toys){
    const vx=clamp((t.x-t.px)*.996,-.12,.12),vy=clamp((t.y-t.py)*.996,-.12,.12),vz=clamp((t.z-t.pz)*.996,-.12,.12),sp=Math.hypot(vx,vz);
    const hit=Math.abs(vy-t.ly);if(hit>.02)t.sv+=Math.min(.05,hit*.55);t.ly=vy-GR;t.sv+=-t.s*.05;t.sv*=.9;t.s+=t.sv;
    t.px=t.x;t.py=t.y;t.pz=t.z;t.x+=sp<.0002?0:vx;t.y+=vy-GR;t.z+=sp<.0002?0:vz;
    if(sp>.0008){ax.set(vz/sp,0,-vx/sp);t.m.quaternion.premultiply(qv.setFromAxisAngle(ax,sp/t.r*.75))}
    t.m.quaternion.slerp(t.tq,.005);t.nr=Math.hypot(t.x-SPH[15].x,t.y-SPH[15].y+.5,t.z-SPH[15].z)<1.5}
  for(let k=0;k<6;k++){
    for(let i=0;i<toys.length;i++)for(let j=i+1;j<toys.length;j++){
      const a=toys[i],b=toys[j],dx=b.x-a.x,dy=b.y-a.y,dz=b.z-a.z,m=a.r+b.r,q=dx*dx+dy*dy+dz*dz;if(q>=m*m)continue;
      const d=Math.sqrt(q)||.001,p=(m-d)/d*.4,u=a.w/(a.w+b.w),e=1-u;
      a.x-=dx*p*u;a.y-=dy*p*u;a.z-=dz*p*u;b.x+=dx*p*e;b.y+=dy*p*e;b.z+=dz*p*e;
      for(const t of[a,b]){t.px+=(t.x-t.px)*.025;t.py+=(t.y-t.py)*.025;t.pz+=(t.z-t.pz)*.025}}
    for(const t of toys){if(!t.nr)continue;
      for(const s of SPH){const dx=t.x-s.x,dy=t.y-s.y,dz=t.z-s.z,m=t.r+s.r,q=dx*dx+dy*dy+dz*dz;if(q>=m*m)continue;
        const d=Math.sqrt(q)||.001,nx=dx/d,ny=dy/d,nz=dz/d,nt=s.i<0?0:nx*s.tx+ny*s.ty+nz*s.tz,g=t.w+wp*nt*nt,l=Math.min(.05,(m-d)*.8)/g;
        t.x+=nx*l*t.w;t.y+=ny*l*t.w;t.z+=nz*l*t.w;
        if(wp&&nt){const da=-nt*l*wp;c.th[s.i]+=da;for(const o of SPH)if(o.i===s.i){o.x+=o.tx*da;o.y+=o.ty*da;o.z+=o.tz*da}}
        if(ny<0)c.res-=ny*l*(s.i<0?1:.08);
        const L=len();c.wx-=nx*l*14/L;c.wz-=nz*l*14/L; // thú đẩy ngược làm càng lắc
        t.px+=((t.x-t.px)-(s.x-s.ox))*gf;t.py+=((t.y-t.py)-(s.y-s.oy))*gf;t.pz+=((t.z-t.pz)-(s.z-s.oz))*gf}}
    for(const t of toys){const L=R-t.r;
      t.x=clamp(t.x,-L,L);t.z=clamp(t.z,-L,L);if(t.y>4.1)t.y=4.1;
      if(!(t.x<CH+CW/2&&t.z>CZ-CW/2)&&t.y<t.r&&t.y>-.2){t.y=t.r;let sx=0,sz=0;const ox=t.x-DISC[0],oz=t.z-DISC[1];if(w&&ox*ox+oz*oz<DISC[2]*DISC[2]){sx=oz*w;sz=-ox*w}t.px+=((t.x-t.px)-sx)*.07;t.pz+=((t.z-t.pz)-sz)*.07}
      for(const[x0,x1,z0,z1]of boxes){const dx=t.x-clamp(t.x,x0,x1),dy=t.y-Math.min(t.y,WH),dz=t.z-clamp(t.z,z0,z1),d=Math.hypot(dx,dy,dz);
        if(d<t.r&&d>.0001){const p=(t.r-d)/d;t.x+=dx*p;t.y+=dy*p;t.z+=dz*p}}}
  }
}
/* ================= Càng gắp ================= */
const joy={x:0,y:0},keys={};
const grabbed=()=>toys.filter(t=>t.y>2&&Math.hypot(t.x-hx(),t.y-claw.y+.8,t.z-hz())<.85);
function to(s){claw.st=s;claw.t=0;if(s==='idle'||s==='drop')ui()}
function moveClaw(dt){
  const c=claw,K=cfg();c.t+=dt;let wx=0,wz=0,acc=9;
  if(c.st==='idle'&&tab<2){let jx=(keys.r|0)-(keys.l|0)||joy.x,jy=(keys.u|0)-(keys.d|0)||joy.y;const m=Math.hypot(jx,jy);if(m>1){jx/=m;jy/=m}
    const s=Math.sin(cam.az),k=Math.cos(cam.az);wx=(jx*k-jy*s)*2.3;wz=(-jx*s-jy*k)*2.3;acc=17}
  if(c.st==='carry'){const dx=HOME[0]-c.x,dz=HOME[1]-c.z,d=Math.hypot(dx,dz)||1,v=1.7*clamp(d/.35,.12,1);wx=dx/d*v;wz=dz/d*v}
  const ox=c.vx,oz=c.vz,A=acc*dt;c.vx+=clamp(wx-c.vx,-A,A);c.vz+=clamp(wz-c.vz,-A,A);c.x+=c.vx*dt;c.z+=c.vz*dt;
  for(const[p,v]of[['x','vx'],['z','vz']])if(Math.abs(c[p])>LIM){c[p]=Math.sign(c[p])*LIM;c[v]*=-.15}
  const sw=.5/Math.sqrt(len()),kk=34/Math.sqrt(len());
  for(const[a,o,v,p]of[['ax','wx','vx',ox],['az','wz','vz',oz]]){c[o]+=(-kk*c[a]-K.d*c[o]-(c[v]-p)/dt*sw)*dt;c[o]=clamp(c[o],-3,3);c[a]=clamp(c[a]+c[o]*dt,-.5,.5)}
  // ngón càng: có lực khép hữu hạn nên thú nặng hoặc lệch sẽ banh càng ra
  const shut=c.st==='close'||c.st==='lift'||c.st==='carry'||c.st==='wait';
  let G=K.G*c.luck*(lucky?1.7:1);if((c.st==='carry'||c.st==='wait')&&!lucky)G*=K.w;
  for(let i=0;i<3;i++){const v=clamp((c.th[i]-c.tp[i])*.95,-.02,.02);c.tp[i]=c.th[i];
    if(shut)c.th[i]=clamp(c.th[i]+v-G,-.2,.62);else{c.th[i]+=(.42-c.th[i])*.09}}
  if(shut){const m=(c.th[0]+c.th[1]+c.th[2])/3;for(let i=0;i<3;i++)c.th[i]+=(m-c.th[i])*.06} // ba ngón nối chung một trục
  if(c.st==='drop'){c.y-=2*dt;if(c.res>.006){c.rc++;c.y+=Math.min(.013,c.res*.6)}
    if(c.y<=1.33||c.rc>9){to('close');beep(180,.12,'square',.05,90)}}
  else if(c.st==='close'){if(c.t>.85){to('lift');beep(420,.08,'square',.04,620)}}
  else if(c.st==='lift'){c.y+=1.5*Math.min(1,c.t*3)*dt;if(c.y>=TOP){c.y=TOP;c.wx+=rnd(-.7,.7);c.wz+=rnd(-.7,.7);c.had=grabbed().length;if(!c.had)say('Hụt rồi! Canh lúc càng bớt lắc rồi thả xem sao.');else if(c.had>1)say('Dính hai con một lúc kìa!');beep(150,.08,'square',.04);to('carry')}}
  else if(c.st==='carry'){if(c.had&&!grabbed().length){c.had=0;say('Ôi, tuột mất rồi!');beep(500,.35,'triangle',.1,140)}
    if(Math.hypot(c.x-HOME[0],c.z-HOME[1])<.02){[c.x,c.z]=HOME;c.vx=c.vz=0;to('wait')}}
  else if(c.st==='wait'){if(c.t>.6)to('open')}
  else if(c.st==='open'&&c.t>1.5){
    if(c.won){pit[mc]=0;if(c.won>1){S.xu+=5;save();say(`Quá may! ${c.won} con một lượt, thưởng thêm 5 xu.`)}}else pit[mc]++;
    lucky=false;to('idle');
    if(pit[mc]>=4)say('Càng đang sung! Lượt này kẹp chắc hơn hẳn.');
    else if(S.xu<COST[mc])say(mc?'Chưa đủ 10 xu. Qua máy thường kiếm thêm hoặc bán bớt thú nhé.':'Hết xu rồi! Bấm nút vàng để nhận 5 xu miễn phí.')}
}
let wt;
function pop(src,n,txt,sec,ms){$('wi').src=src;$('wn').textContent=n;$('wt').textContent=txt;$('win').className=sec?'on sec':'on';clearTimeout(wt);wt=setTimeout(()=>$('win').className=sec?'sec':'',ms)}
function win(t){
  claw.won++;const sec=t.k===3||t.k===4||t.k===5;let txt;
  if(t.ve){S.ve++;txt='Đổi được 1 blind box bất kỳ!'}
  else if(t.xu){const n=20+(Math.random()*31|0);S.xu+=n;txt=`Nổ hũ, +${n} xu!`}
  else{const first=!S.got[t.n];S.got[t.n]=(S.got[t.n]|0)+1;S.bag[t.n]=(S.bag[t.n]|0)+1;S.xu+=PAY[t.k];txt=(first?'Bạn mới! ':'')+KIND[t.k]+', +'+PAY[t.k]+' xu'}
  save();ui();pop(t.src,t.n,txt,sec,sec?3800:2100);
  say(t.k===3?`Trời ơi, trúng secret ${t.n} luôn!`:claw.t&&claw.st!=='open'?`${t.n} tự lăn vào máng, hên ghê!`:`Gắp được ${t.n} rồi!`);
  tune(sec?[523,659,784,1047,784,1047,1319,1568]:t.k===2?[523,659,784,1047,1319]:[523,659,784,1047]);
  if(!calm)party(sec?160:70);spawn.push(.9);
}
function hello(){if(toys.some(t=>t.t.k===3))say('Có bé secret lấp lánh trong tủ kìa!')}
function go(){
  if(claw.st!=='idle'||tab>1)return;const c=COST[mc];
  if(S.xu<c){if(mc){say('Máy VIP cần 10 xu một lượt.');return}S.xu+=5;save();ui();say('Tặng bạn 5 xu, chơi tiếp nào!');tune([660,880]);return}
  if(claw.x<CH+.2&&claw.z>CZ-.2){say('Càng đang ở trên máng ra quà. Gạt cần tới chỗ mấy con thú trước đã.');return}
  S.xu-=c;save();nud=1;lucky=pit[mc]>=4;Object.assign(claw,{luck:rnd(.8,1.25),had:0,won:0,rc:0});say(lucky?'Càng sung, kẹp chắc nè...':'Đang thả càng...');beep(700,.25,'sawtooth',.03,300);to('drop');
}
let shake=0;
function nudge(){if(!nud||tab>1)return;nud=0;const a=rnd(0,TAU),x=Math.sin(a)*.055,z=Math.cos(a)*.055;
  for(const t of toys){t.px=t.x-x-rnd(-.035,.035);t.pz=t.z-z-rnd(-.035,.035);t.py=t.y-rnd(.02,.075)}claw.wx+=x*28;claw.wz+=z*28;shake=1;beep(95,.25,'sawtooth',.09,45);say('Rầm! Coi có con nào lăn vô máng không.');ui()}

/* ================= Dựng cảnh ================= */
const cv=$('cv'),rd=new THREE.WebGLRenderer({canvas:cv,antialias:true,alpha:true});
rd.shadowMap.enabled=true;rd.shadowMap.type=THREE.PCFSoftShadowMap;
const scene=new THREE.Scene(),camera=new THREE.PerspectiveCamera(30,1,1,90);
const std=(c,r=.35,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:r,...o}),flat=(c,o={})=>new THREE.MeshBasicMaterial({color:c,...o});
const put=(g,m,x=0,y=0,z=0,p=scene,sh=1)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);if(sh)o.castShadow=o.receiveShadow=true;p.add(o);return o};
const box=(w,h,d)=>new THREE.BoxGeometry(w,h,d),cyl=(a,b,h,n=24)=>new THREE.CylinderGeometry(a,b,h,n);
function RB(w,h,d,r=.2,b=.06){const s=new THREE.Shape(),x=w/2-b,y=h/2-b;s.moveTo(-x+r,-y);s.lineTo(x-r,-y);s.quadraticCurveTo(x,-y,x,-y+r);s.lineTo(x,y-r);s.quadraticCurveTo(x,y,x-r,y);s.lineTo(-x+r,y);s.quadraticCurveTo(-x,y,-x,y-r);s.lineTo(-x,-y+r);s.quadraticCurveTo(-x,-y,-x+r,-y);
  const g=new THREE.ExtrudeGeometry(s,{depth:d-2*b,bevelSize:b,bevelThickness:b,bevelSegments:4,curveSegments:8});g.translate(0,0,-(d-2*b)/2);return g}
{ // ánh phản chiếu mềm cho kim loại và nhựa bóng
  const e=new THREE.Scene();put(box(20,20,20),flat('#d9b3ae',{side:THREE.BackSide}),0,0,0,e);const L=flat('#fff');L.color.setScalar(5);put(box(8,.2,8),L,0,9,0,e);put(box(.2,7,5),L,-9,2,3,e);put(box(5,7,.2),L,3,2,9,e);put(box(20,.2,20),flat('#a04c4c'),0,-9.5,0,e);
  const p=new THREE.PMREMGenerator(rd);scene.environment=p.fromScene(e,.03).texture;p.dispose()}
scene.add(new THREE.HemisphereLight('#fff6f0','#ffb8a8',.85));
const sun=new THREE.DirectionalLight('#fff4e4',1.55);sun.position.set(-3,11,7);sun.castShadow=true;sun.shadow.mapSize.set(1024,1024);Object.assign(sun.shadow.camera,{left:-4,right:4,top:4.5,bottom:-4.5,near:2,far:22});sun.shadow.bias=-.0006;sun.shadow.normalBias=.02;sun.target.position.set(0,1,0);scene.add(sun,sun.target);
const velvet=m=>{m.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <opaque_fragment>','outgoingLight+=diffuseColor.rgb*pow(1.-saturate(dot(normal,normalize(vViewPosition))),2.4)*.32;\n#include <opaque_fragment>')};return m};
const plush=velvet(new THREE.MeshStandardMaterial({vertexColors:true,roughness:.85,envMapIntensity:.3})),shiny=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.3,envMapIntensity:.45});
const tex=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;return t};

// phòng
const stripes=tex(512,64,(c,w,h)=>{c.fillStyle='#f3efef';c.fillRect(0,0,w,h);c.fillStyle='#fff';c.fillRect(0,0,w/2,h)});stripes.wrapS=THREE.RepeatWrapping;stripes.repeat.set(22,1);
const roomM=flat('#fff',{map:stripes,side:THREE.BackSide});put(new THREE.CylinderGeometry(42,42,60,60,1,true),roomM,0,10,0,scene,0);
const ground=put(new THREE.CircleGeometry(42,60),std('#f0705f',.9),0,-3.2,0);ground.rotation.x=-Math.PI/2;
const rug=put(new THREE.CircleGeometry(5.2,60),std('#d98a2b',.95),0,-3.18,0);rug.rotation.x=-Math.PI/2;

// thân máy
const white=std('#fff7f2',.22),coral=std('#f2476a',.25),chrome=std('#dfe5ee',.16,{metalness:1}),led=flat('#fff');
put(RB(4.9,3,4.9,.3),white,0,-1.62,0);put(RB(5,.24,5,.1),coral,0,-.2,0);put(RB(5,.3,5,.1),coral,0,-3,0);
const mat=tex(256,256,(c,w)=>{c.fillStyle='#8adfe0';c.fillRect(0,0,w,w);c.fillStyle='#a5eaea';for(let i=0;i<4;i++)for(let j=0;j<4;j++){c.beginPath();c.arc(32+i*64+(j%2)*32-16,32+j*64,13,0,TAU);c.fill()}});
const matM=std('#fff',.9,{map:mat}),wallM=std('#fff',.8);put(box(4.3,.1,4.3),matM,0,-.05,0);
const hole=put(new THREE.PlaneGeometry(1.24,1.24),flat('#541127'),-1.38,.008,1.38,scene,0);hole.rotation.x=-Math.PI/2;
for(const x of[-2.17,2.17])for(const z of[-2.17,2.17]){put(RB(.3,4.75,.3,.08,.04),white,x,2.3,z);put(box(.06,4.4,.06),led,x-Math.sign(x)*.17,2.3,z-Math.sign(z)*.17,scene,0)}
const wall=tex(512,560,(c,w,h)=>{const g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,'#8fdcec');g.addColorStop(1,'#dff7f4');c.fillStyle=g;c.fillRect(0,0,w,h);c.fillStyle='#ffffff30';for(let i=0;i<24;i+=2){c.beginPath();c.moveTo(w/2,h*.72);c.arc(w/2,h*.72,700,i*TAU/24,(i+1)*TAU/24);c.fill()}
  c.fillStyle='#fff';for(const[x,y,s]of[[110,150,1.2],[390,95,1],[330,260,.7],[60,330,.7]])for(const[a,b,r]of[[0,0,34],[-34,10,24],[34,10,26],[62,18,15],[-60,18,14]]){c.beginPath();c.arc(x+a*s,y+b*s,r*s,0,TAU);c.fill()}
  c.fillStyle='#8ed8c0';c.beginPath();c.ellipse(110,h+40,260,170,0,0,TAU);c.fill();c.fillStyle='#6fc9b3';c.beginPath();c.ellipse(430,h+50,270,150,0,0,TAU);c.fill()});
put(box(4.2,4.5,.06),wallM,0,2.25,-2.2);
const pane=new THREE.MeshStandardMaterial({color:'#fff',transparent:true,opacity:.07,roughness:.03,envMapIntensity:2.2,depthWrite:false,side:THREE.DoubleSide});
for(const[x,z,r]of[[0,2.24,0],[-2.24,0,1],[2.24,0,1]]){const p=put(new THREE.PlaneGeometry(4.1,4.5),pane,x,2.25,z,scene,0);p.rotation.y=r*Math.PI/2;p.renderOrder=5}
const shine=put(new THREE.PlaneGeometry(4.1,4.5),flat('#fff',{transparent:true,opacity:.16,depthWrite:false,map:tex(256,280,(c,w,h)=>{c.fillStyle='#fff';for(const[a,b]of[[170,34],[218,10]]){c.beginPath();c.moveTo(a,0);c.lineTo(a+b,0);c.lineTo(a+b-150,h);c.lineTo(a-150,h);c.fill()}})}),0,2.25,2.26,scene,0);shine.renderOrder=6;
// mái và bảng hiệu
const roof=new THREE.Group();scene.add(roof);put(RB(5,.95,5,.28),coral,0,5.1,0,roof);put(RB(5.06,.1,5.06,.04,.03),led,0,4.6,0,roof,0);
let sgT='Gắp thú bông';const sg=(c,w,h)=>{c.clearRect(0,0,w,h);c.fillStyle='#fff7f2';c.beginPath();c.roundRect(4,4,w-8,h-8,56);c.fill();c.fillStyle='#f2476a';c.font='800 104px "Baloo 2",system-ui,sans-serif';c.textAlign='center';c.textBaseline='middle';c.fillText(sgT,w/2,h/2+10)};
const sign=tex(1024,160,sg);put(new THREE.PlaneGeometry(4.2,.656),flat('#fff',{map:sign,transparent:true}),0,5.1,2.53,roof,0);
document.fonts?.load('800 104px "Baloo 2"','Gắp thú').then(()=>{sg(sign.image.getContext('2d'),1024,160);sign.needsUpdate=true}).catch(()=>{});
// máng ra quà
const acr=new THREE.MeshStandardMaterial({color:'#ff6d89',transparent:true,opacity:.5,roughness:.1,depthWrite:false});
put(box(CW,WH,R-CZ+CW),acr,CH+CW/2,WH/2,(R+CZ-CW)/2,scene,0);put(box(R+CH+CW,WH,CW),acr,(-R+CH+CW)/2,WH/2,CZ-CW/2,scene,0);
put(box(CW+.03,.06,R-CZ+CW),coral,CH+CW/2,WH,(R+CZ-CW)/2);put(box(R+CH+CW,.06,CW+.03),coral,(-R+CH+CW)/2,WH,CZ-CW/2);
// cửa lấy quà, cần gạt nhỏ trên thân máy
put(RB(1.5,1.1,.1,.18,.03),coral,-1.38,-1.05,2.47);put(RB(1.24,.84,.06,.14,.02),std('#541127',.6),-1.38,-1.05,2.52);
const desk=put(RB(2.7,.2,.95,.08),white,.85,-.82,2.72);desk.rotation.x=.2;
const stick=new THREE.Group();stick.position.set(.2,-.74,2.76);scene.add(stick);put(cyl(.045,.045,.42),chrome,0,.21,0,stick);put(bit,coral,0,.46,0,stick).scale.setScalar(.15);
const btn=put(cyl(.24,.24,.14),std('#ffc935',.3),1.5,-.68,2.78);btn.rotation.x=.2;

// giàn ray và càng
for(const z of[-1.98,1.98])put(box(4.2,.09,.09),chrome,0,RAIL+.04,z);
const bar=new THREE.Group(),cart=put(RB(.62,.24,.62,.1),coral,0,RAIL-.02,0),rig=new THREE.Group();scene.add(rig);
const cable=put(cyl(.028,.028,1,10),std('#59606e',.5,{metalness:.6}),0,0,0,rig),hub=new THREE.Group();rig.add(hub);
put(cyl(.17,.26,.2,32),chrome,0,.06,0,hub);put(cyl(.27,.27,.13,32),coral,0,-.09,0,hub);put(cyl(.24,.13,.13,32),chrome,0,-.21,0,hub);
const pg=new THREE.TubeGeometry(new THREE.CatmullRomCurve3([[0,0],[.3,-.12],[.52,-.5],[.47,-.84],[.18,-1.14]].map(([x,y])=>new V3(x,y,0))),28,.048,10),prongs=[];
for(let i=0;i<3;i++){const a=new THREE.Group(),p=new THREE.Group();a.rotation.y=i*TAU/3+Math.PI/2;p.position.set(.12,-.1,0);a.add(p);hub.add(a);put(pg,chrome,0,0,0,p);const s=put(bit,coral,.18,-1.14,0,p);s.scale.setScalar(.075);const j=put(bit,chrome,0,0,0,p);j.scale.setScalar(.085);prongs.push(p)}
scene.add(bar);for(const x of[-.25,.25])put(box(.07,.09,3.96),chrome,x,RAIL,0,bar);
// tia ngắm
const aim=put(new THREE.RingGeometry(.2,.27,40),flat('#fff',{transparent:true,opacity:.95,depthTest:false}),0,0,0,scene,0);aim.rotation.x=-Math.PI/2;aim.renderOrder=8;
const ray=put(cyl(.016,.016,1,8),flat('#fff',{transparent:true,opacity:.6,depthWrite:false}),0,0,0,scene,0);
// lấp lánh cho bé secret
const star=tex(64,64,(c)=>{c.fillStyle='#fff';c.beginPath();for(let i=0;i<8;i++){const r=i%2?7:31,a=i/8*TAU;c.lineTo(32+Math.sin(a)*r,32+Math.cos(a)*r)}c.fill()}),sm=new THREE.PointsMaterial({map:star,size:.3,transparent:true,depthWrite:false,color:'#fff6b0'});
function sparks(){const g=new THREE.BufferGeometry(),p=[];for(let i=0;i<9;i++){const a=i/9*TAU;p.push(Math.sin(a)*1.35,Math.sin(i*2.3)*.8+.4,Math.cos(a)*1.35)}g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));const o=new THREE.Points(g,sm);o.name='sp';return o}
// pháo giấy
const PM=160,paper=new THREE.InstancedMesh(new THREE.PlaneGeometry(.13,.08),flat('#fff',{side:THREE.DoubleSide}),PM),bits=[],m4=new THREE.Matrix4(),one=new V3(1,1,1),pv=new V3();paper.frustumCulled=false;paper.count=0;scene.add(paper);
for(let i=0;i<PM;i++)paper.setColorAt(i,new THREE.Color(['#ffc935','#f2476a','#fff','#0b9fae'][i%4]));
function party(n){bits.length=0;for(let i=0;i<n;i++)bits.push({x:rnd(-1,1),y:rnd(1,3),z:3.2,vx:rnd(-3,3),vy:rnd(2,7),vz:rnd(0,1.5),a:rnd(0,6),t:rnd(1.2,2.6)})}

/* ================= Đổi giao diện giữa hai máy ================= */
const wallV=tex(512,560,(c,w,h)=>{for(let i=0;i<16;i++){const g=c.createLinearGradient(i*32,0,i*32+32,0);g.addColorStop(0,'#a51f3c');g.addColorStop(.5,'#e04a5f');g.addColorStop(1,'#a51f3c');c.fillStyle=g;c.fillRect(i*32,0,33,h)}
  c.fillStyle='#ffd86b';for(let i=0;i<8;i++){c.beginPath();c.arc(32+i*64,0,36,0,Math.PI);c.fill()}for(let i=0;i<14;i++){const x=(i*137)%w,y=110+(i*83)%300,r=i%3?7:12;c.beginPath();for(let k=0;k<10;k++){const q=k%2?r*.45:r,a=k/10*TAU;c.lineTo(x+Math.sin(a)*q,y-Math.cos(a)*q)}c.fill()}});
const plate=put(cyl(DISC[2],DISC[2],.03,56),[std('#ffd86b',.3,{metalness:.5}),std('#fff',.6,{map:tex(256,256,(c,w)=>{for(let i=0;i<16;i++){c.fillStyle=i%2?'#ffe9b0':'#1c9aa0';c.beginPath();c.moveTo(w/2,w/2);c.arc(w/2,w/2,w,i*TAU/16,(i+1)*TAU/16);c.fill()}c.fillStyle='#e04a5f';c.beginPath();c.arc(w/2,w/2,30,0,TAU);c.fill()})}),coral],DISC[0],.005,DISC[1]);
const TH=[{b:'#fff7f2',m:'#f2476a',me:0,room:'#ffa196',gr:'#f0705f',ru:'#d98a2b',ac:'#ff6d89',wall,sign:'Gắp thú bông',css:'#ff9a8f',led:.96,mat:'#ffffff'},
 {b:'#0d6d73',m:'#f3b93a',me:.65,room:'#23898b',gr:'#125e63',ru:'#b8354a',ac:'#ffd35c',wall:wallV,sign:'Máy VIP',css:'#23898b',led:.12,mat:'#e8b0b4'}];
function dress(i){const h=TH[i];white.color.set(h.b);coral.color.set(h.m);coral.metalness=h.me;roomM.color.set(h.room);ground.material.color.set(h.gr);rug.material.color.set(h.ru);acr.color.set(h.ac);wallM.map=h.wall;matM.color.set(h.mat);plate.visible=i===1;sgT=h.sign;sg(sign.image.getContext('2d'),1024,160);sign.needsUpdate=true;document.body.style.background=h.css}
function machine(i){if(i===mc&&toys.length)return;for(const t of toys)scene.remove(t.m);if(toys.length)store[mc]=toys;mc=i;toys=store[i]||[];spawn=[];
  if(store[i])for(const t of toys)scene.add(t.m);else{fill();for(let k=0;k<(i?500:700);k++)step()}
  dress(i);Object.assign(claw,{x:HOME[0],z:HOME[1],y:TOP,vx:0,vz:0,ax:0,az:0,wx:0,wz:0,st:'idle'})}
function fill(y0=.5){const p=[],N=mc?20:28;for(let l=0;l<3;l++)for(let i=0;i<4;i++)for(let j=0;j<4;j++){const g=mc?1.0:.96,x=-1.45+i*g,z=-1.45+j*g;if(!(x<-.3&&z>.3)&&x<1.55&&z<1.55)p.push([x+rnd(-.05,.05),y0+l*(g+.02),z+rnd(-.05,.05)])}p.slice(0,N).forEach(a=>make(...a))}

/* ================= Gian hàng blind box ================= */
const shop=new THREE.Scene();shop.environment=scene.environment;shop.add(new THREE.HemisphereLight('#fff8ee','#ffc98a',.5));
const sl=new THREE.DirectionalLight('#fff4e0',.75);sl.position.set(-3,8,9);sl.castShadow=true;sl.shadow.mapSize.set(1024,1024);Object.assign(sl.shadow.camera,{left:-5,right:5,top:5,bottom:-4,near:2,far:22});sl.shadow.bias=-.0006;sl.shadow.normalBias=.02;shop.add(sl);
const wood=std('#d98f4e',.6),wood2=std('#b86f36',.6);
put(new THREE.PlaneGeometry(60,40),std('#f5bf55',.95),0,6,-1.6,shop);const sfl=put(new THREE.PlaneGeometry(60,30),std('#ef9a5a',.9),0,-1.6,6,shop),FL=[new THREE.Color('#ef9a5a'),new THREE.Color('#5a2438')];sfl.rotation.x=-Math.PI/2;
put(RB(5.6,5.3,.2,.2),std('#fff0cf',.8),0,1.7,-1.1,shop);
for(const y of[-.45,1.75])put(RB(5.6,.16,1.5,.06),wood,0,y,-.45,shop);for(const x of[-2.75,2.75])put(RB(.18,5.4,1.5,.07),wood2,x,1.7,-.45,shop);
for(let i=0;i<8;i++){const a=put(RB(.735,.1,1.35,.04,.03),std(i%2?'#fff':'#f2476a',.6),-2.57+i*.735,4.5,.1,shop);a.rotation.x=.45;const e=put(cyl(.367,.367,.1,24),a.material,-2.57+i*.735,4.2,.72,shop);e.rotation.x=Math.PI/2}
const bx=[];let sel=0,un=null;
const stage=new THREE.Group();stage.position.set(0,1.75,2.4);stage.visible=false;shop.add(stage);
const veil=put(new THREE.PlaneGeometry(60,60),flat('#4a1430',{transparent:true,opacity:0,depthWrite:false}),0,2,1.2,shop,0);veil.visible=false;
const halo=put(new THREE.CircleGeometry(2.6,48),flat('#ffe48f',{transparent:true,opacity:.9,map:tex(256,256,(c,w)=>{for(let i=0;i<20;i+=2){c.fillStyle='#fff';c.beginPath();c.moveTo(w/2,w/2);c.arc(w/2,w/2,w/2,i*TAU/20,(i+1)*TAU/20);c.fill()}})}),0,1.9,1.5,shop,0);halo.visible=false;
function crate(s){ // hộp giấy có nắp
  const g=new THREE.Group(),front=tex(256,300,(c,w,h)=>{c.fillStyle=s.c;c.fillRect(0,0,w,h);c.fillStyle=s.c2;c.beginPath();c.roundRect(14,70,w-28,h-84,26);c.fill();s.f.slice(0,3).forEach((t,i)=>{const p=[[20,150],[116,150],[56,64]][i===0?2:i-1],z=i===0?144:120;c.drawImage(t.im,p[0],p[1],z,z)});
    c.fillStyle='#fff';c.font='800 34px "Baloo 2",system-ui,sans-serif';c.textAlign='center';c.textBaseline='middle';c.fillText(s.n,w/2,38,w-20)}),side=std(s.c,.45),fm=std("#fff",.6,{map:front,envMapIntensity:.45});
  put(box(1.2,1.4,.85),[side,side,side,side,fm,side],0,0,0,g);const lid=put(RB(1.28,.22,.93,.05,.03),std(s.c2,.4),0,.72,0,g);const bow=new THREE.Group();lid.add(bow);const bm=std(s.c,.35);for(const q of[-1,1]){const l=put(bit,bm,q*.17,.17,0,bow);l.scale.set(.18,.1,.09);l.rotation.z=q*.5}put(bit,bm,0,.14,0,bow).scale.setScalar(.07);
  g.userData={lid,front};return g}
function buildShop(){BOX.forEach((s,i)=>{const g=crate(s);g.position.set((i%3-1)*1.72,i<3?2.6:.4,-.3);g.userData.i=i;shop.add(g);bx.push(g)})}
const NK=[[0,'Thường'],[1,'Hiếm'],[2,'Siêu hiếm'],[4,'VIP']];
const own=k=>T.concat(VIP).filter(t=>t.k===k).reduce((a,t)=>a+(S.bag[t.n]|0),0);
function shopUI(){const s=BOX[sel];$('sn').textContent=s.n;$('sd').textContent=s.d;$('sf').innerHTML=s.f.map(t=>`<span class="${S.got[t.n]?'':'no'}"><img src="${t.src}" alt="${S.got[t.n]?t.n:'Chưa có'}"></span>`).join('');
  const kinds=T.concat(VIP).filter(t=>s.need[t.k]&&S.bag[t.n]).length;
  $('sc').innerHTML=NK.filter(([k])=>s.need[k]).map(([k,n])=>`<span class="${own(k)>=s.need[k]?'ok':''}">${s.need[k]} ${n.toLowerCase().replace('vip','VIP')} (có ${own(k)})</span>`).join('')+`<span class="${kinds>=s.v?'ok':''}">Từ ${s.v} loài khác nhau</span>`;
  $('tk').hidden=!S.ve;$('tk').textContent=`Dùng vé vàng (${S.ve})`}
const choose=i=>{sel=(i+6)%6;bx[sel].userData.hop=1;beep(600,.06,'sine',.06,800);shopUI()};
/* khay đổi thú và bán thú */
let tray={},sell=false;
const pool=()=>T.concat(VIP).filter(t=>S.bag[t.n]&&(sell?SELL[t.k]:BOX[sel].need[t.k]));
const cntK=k=>pool().filter(t=>t.k===k).reduce((a,t)=>a+(tray[t.n]|0),0);
function openTray(m){sell=m;tray={};$('h2t').textContent=m?'Bán thú lấy xu':'Đổi lấy hộp '+BOX[sel].n;$('tp').textContent=m?'Thường 1 xu, hiếm 3, siêu hiếm 8, VIP 12. Thú bán rồi vẫn còn dấu trong bộ sưu tập.':'Chọn thú để đổi. Thú đổi rồi vẫn còn dấu trong bộ sưu tập. Bé secret thì được giữ lại, không đem đổi.';$('ta').textContent=m?'Chọn hết con trùng':'Chọn giúp tui';trayUI();$('dt').showModal()}
function trayUI(){const l=pool(),s=BOX[sel];
  $('tg').innerHTML=l.map(t=>{const n=tray[t.n]|0;return `<li class="${n?'on':''}"><img src="${t.src}" alt=""><i>${n}/${S.bag[t.n]}</i>${t.n}<small>${KIND[t.k]}${sell?', '+SELL[t.k]+' xu':''}</small><div class="st"><button data-n="${t.n}" data-d="-1" aria-label="Bớt ${t.n}">−</button><button data-n="${t.n}" data-d="1" aria-label="Thêm ${t.n}">+</button></div></li>`}).join('')||'<li style="grid-column:1/-1;padding:24px 12px">Chưa có con nào hợp. Ra máy gắp thêm vài con rồi quay lại nhé.</li>';
  if(sell){const x=l.reduce((a,t)=>a+(tray[t.n]|0)*SELL[t.k],0);$('tc').innerHTML='';$('tb').textContent=x?`Bán, nhận ${x} xu`:'Chưa chọn con nào';$('tb').disabled=!x}
  else{const v=l.filter(t=>tray[t.n]).length;let ok=v>=s.v;$('tc').innerHTML=NK.filter(([k])=>s.need[k]).map(([k,n])=>{const c=cntK(k),y=c>=s.need[k];ok=ok&&y;return `<span class="${y?'ok':''}">${n} ${c}/${s.need[k]}</span>`}).join('')+`<span class="${v>=s.v?'ok':''}">Loài khác nhau ${v}/${s.v}</span>`;$('tb').textContent='Đổi lấy hộp';$('tb').disabled=!ok}}
$('tg').onclick=e=>{const b=e.target.closest('button');if(!b)return;const t=BY[b.dataset.n],d=+b.dataset.d,n=tray[t.n]|0;if(d>0&&!sell&&cntK(t.k)>=BOX[sel].need[t.k])return;tray[t.n]=clamp(n+d,0,S.bag[t.n]);const y=$('dt').scrollTop;trayUI();$('dt').scrollTop=y;$('tg').querySelector(`[data-n="${t.n}"][data-d="${d}"]`)?.focus({preventScroll:true})};
$('ta').onclick=()=>{tray={};const l=pool().sort((a,b)=>S.bag[b.n]-S.bag[a.n]);if(sell)for(const t of l)tray[t.n]=Math.max(0,S.bag[t.n]-1);
  else for(const[k]of NK){let n=BOX[sel].need[k]|0;const q=l.filter(t=>t.k===k);while(n>0){let g=0;for(const t of q)if(n>0&&(tray[t.n]|0)<S.bag[t.n]){tray[t.n]=(tray[t.n]|0)+1;n--;g=1}if(!g)break}}trayUI()};
$('tb').onclick=()=>{let x=0;for(const n in tray)if(tray[n]){x+=tray[n]*SELL[BY[n].k];S.bag[n]-=tray[n];if(!S.bag[n])delete S.bag[n]}
  $('dt').close();if(sell){S.xu+=x;tune([660,880,1100]);save();ui();shopUI()}else unbox()};
/* màn mở hộp */
function unbox(){const s=BOX[sel],t=s.f[Math.random()<.1?3:Math.random()*3|0],first=!S.got[t.n];S.got[t.n]=(S.got[t.n]|0)+1;if(!first)S.xu+=5;save();ui();
  stage.clear();const b=crate(s),f=new THREE.Mesh(t.geo,shiny);f.castShadow=true;f.scale.setScalar(.001);stage.add(b,f);if(t.k===7)f.add(sparks());un={t,b,f,first,n:0,ph:0,q:0,k:0};stage.visible=veil.visible=true;$('sp').hidden=true;$('ub').hidden=false;$('un').textContent='Hộp '+s.n;$('ut').textContent='Bên trong là bé nào đây? Chạm vào hộp để lắc thử.';$('uo').textContent='Lắc hộp';$('uo').focus({preventScroll:true})}
function poke(){if(!un)return;if(un.ph===2){if(un.q<.8)return;un=null;stage.visible=veil.visible=halo.visible=false;$('ub').hidden=true;$('sp').hidden=false;shopUI();return}if(un.ph)return;
  un.n++;un.k=1;beep(200+un.n*90,.1,'square',.06,140);if(un.n===1){$('ut').textContent='Nghe lục cục... Lắc thêm cái nữa!';}else if(un.n===2){$('ut').textContent='Nắp hộp lung lay rồi!';$('uo').textContent='Mở hộp'}
  else{un.ph=1;un.q=0;$('uo').disabled=true;tune([392,523,659])}}
function reveal(){const t=un.t,sec=t.k===7;un.ph=2;un.q=0;halo.visible=true;halo.material.color.set(sec?'#ffd23b':BOX[t.box].c2);$('uo').disabled=false;$('uo').textContent='Cất lên kệ';$('un').textContent=t.n;$('ut').textContent=(sec?'Trúng SECRET rồi, tỉ lệ chỉ 10%! ':un.first?'Bé mới toanh cho bộ sưu tập. ':'Trùng rồi, tặng lại bạn 5 xu. ')+`Bộ ${BOX[t.box].n}: ${BOX[t.box].f.filter(x=>S.got[x.n]).length}/4.`;tune(sec?[523,659,784,1047,784,1047,1319,1568]:[523,659,784,1047]);if(!calm){party(sec?160:90);for(const b of bits){b.z=3.6;b.y=rnd(1.2,2.6)}}}
function drawShop(dt){
  bx.forEach((g,i)=>{const u=g.userData;u.hop=Math.max(0,(u.hop||0)-dt*2);const on=i===sel;u.s=lerp(u.s||1,on?1.13:1,Math.min(1,dt*9));g.scale.setScalar(u.s);g.position.z=lerp(g.position.z,on?.05:-.3,Math.min(1,dt*9));g.position.y=(i<3?2.6:.4)+Math.sin(u.hop*Math.PI)*.18;g.rotation.y=on?Math.sin(clock*1.6)*.22:0});
  if(un){un.q+=dt;un.k=Math.max(0,un.k-dt*2.2);const b=un.b,lid=b.userData.lid;veil.material.opacity=Math.min(.72,veil.material.opacity+dt*2);
    b.scale.setScalar(1.45);b.rotation.z=Math.sin(un.k*26)*un.k*.22;b.rotation.y=Math.sin(clock)*.2;b.position.y=Math.abs(Math.sin(un.k*13))*un.k*.25;lid.position.y=.72+(un.ph?0:un.n*.03);
    if(un.ph===1){const q=un.q;lid.position.y=.78+q*4;lid.rotation.z=q*3;lid.position.x=q*1.5;if(q>.55)reveal()}
    if(un.ph===2){lid.visible=false;const q=calm?1:Math.min(1,un.q/.7),e=1-Math.pow(1-q,3);un.f.scale.setScalar(.001+e*.92*(1+Math.sin(q*Math.PI)*.2));un.f.position.set(0,lerp(.2,.15,e),lerp(0,1.1,e));un.f.rotation.y=Math.sin(clock*1.3)*.5+(1-e)*9;b.scale.setScalar(1.45*(1-e*.999));halo.rotation.z=clock*.35;const s=un.f.getObjectByName('sp');if(s)s.rotation.y=clock}}
  else veil.material.opacity=0;
  sfl.material.color.lerpColors(FL[0],FL[1],veil.material.opacity/.72);
}
/* ================= Chuyển khu vực ================= */
function area(i){if(i===tab)return;if(tab<2&&claw.st!=='idle'){say('Đợi càng về chỗ đã nhé.');return}if(un)return;tab=i;jo();document.querySelectorAll('#nav button').forEach((b,k)=>b.setAttribute('aria-pressed',k===i));
  $('win').className='';bits.length=0;$('ctl').hidden=i===2;$('sp').hidden=i!==2;beep(700,.05,'sine',.05);
  if(i===2){shop.add(paper);paper.rotation.y=0;document.body.style.background='#ffcf62';shopUI()}
  else{scene.add(paper);machine(i);dress(i);say(i?(S.xu<10?'Máy VIP 10 xu một lượt. Bạn chưa đủ xu, gắp thêm ở máy thường nhé.':'Máy VIP: sàn xoay, càng yếu, quà xịn. Canh kỹ nha!'):'Gạt cần cho càng đung đưa tới con thú bạn thích rồi bấm Gắp.');if(!i)hello()}ui()}

/* ================= Góc nhìn ================= */
const VIEW=[[0,.16],[-1.25,.16],[1.25,.16],[0,1.22]],cam={az:0,el:.16,ta:0,te:.16};
function view(i){[cam.ta,cam.te]=VIEW[i];mark(i);beep(900,.04,'sine',.05)}
const mark=i=>document.querySelectorAll('#vw button').forEach((b,k)=>b.setAttribute('aria-pressed',k===i));
let W=0,H=0,dpr=Math.min(2,devicePixelRatio||1);
function size(){W=innerWidth;H=innerHeight;if(!W||!H)return;rd.setPixelRatio(dpr);rd.setSize(W,H,false);camera.aspect=W/H}
function aimCam(dt){
  const top=document.querySelector('header').offsetHeight,t=Math.tan(15*Math.PI/180),wide=W>=760;
  if(tab===2){const bot=(un?$('ub'):$('sp')).offsetHeight,ah=Math.max(150,H-top-bot-8),d=Math.max(5.9/(2*t)*H/ah,(un?4.6:6.1)/(2*t*camera.aspect))+1+(un?2:0);camera.position.set(0,2.5,d);camera.lookAt(0,1.75,0);camera.setViewOffset(W,H,0,(bot-top)/2,W,H);return}
  const k=calm?1:1-Math.exp(-dt*6);cam.az=lerp(cam.az,cam.ta,k);cam.el=lerp(cam.el,cam.te,k);
  const bot=(wide?$('mid'):$('ctl')).offsetHeight+(wide?34:6),ah=Math.max(180,H-top-bot),up=clamp((cam.el-.3)/.8,0,1),need=lerp(6.7,5.9,up);
  const d=Math.max(need/(2*t)*H/ah,(5.3+1.5*Math.abs(Math.sin(2*cam.az))*(1-up))/(2*t*camera.aspect))+lerp(2.4,3.4,up),y=lerp(2.25,1.3,up),c=Math.cos(cam.el);
  shake=Math.max(0,shake-dt*2.5);const j=calm?0:Math.sin(clock*70)*shake*.12;
  camera.position.set(Math.sin(cam.az)*c*d+j,y+Math.sin(cam.el)*d,Math.cos(cam.az)*c*d);camera.lookAt(j,y,0);
  camera.setViewOffset(W,H,0,(bot-top)/2,W,H);roof.visible=cam.el<.42;
}
/* ================= Vòng lặp ================= */
let last=0,acc=0,slow=0,clock=0;
function tick(){
  moveClaw(1/120);step();if(mc)disca+=spin/120;
  for(const t of toys)if(t.y<-.9){t.out=1;drop(t);win(t.t)}
  if(toys.some(t=>t.out))toys=toys.filter(t=>!t.out);
  if(spawn.length)spawn=spawn.map(s=>s-1/120).filter(s=>{if(s>0)return 1;const o=make(rnd(-.3,1.4),4,rnd(-1.4,.3));if(o.t.k===3)hello()});
}
function draw(dt){
  clock+=dt;const c=claw,L=len();sm.size=.24+Math.sin(clock*5)*.07;
  let n=0;for(const b of bits){if((b.t-=dt)<0)continue;b.vy-=9*dt;b.vx*=.985;b.vy=Math.max(b.vy,-2.4);b.x+=b.vx*dt;b.y+=b.vy*dt;b.z+=b.vz*dt;b.a+=dt*7;paper.setMatrixAt(n++,m4.compose(pv.set(b.x,b.y,b.z),qv.setFromEuler(ev.set(b.a,b.a*.7,b.a*.4)),one))}
  paper.count=n;paper.instanceMatrix.needsUpdate=true;
  if(tab===2){drawShop(dt);aimCam(dt);rd.render(shop,camera);return}
  paper.rotation.y=cam.az;plate.rotation.y=disca;
  for(const t of toys){t.m.position.set(t.x,t.y-t.s*t.r*.5,t.z);const q=clamp(t.s,-.25,.3);t.m.scale.set(t.r*(1+q*.5),t.r*(1-q),t.r*(1+q*.5));const s=t.m.getObjectByName('sp');if(s)s.rotation.y=clock*1.2}
  bar.position.x=c.x;cart.position.set(c.x,RAIL-.02,c.z);rig.position.set(c.x,RAIL,c.z);rig.rotation.set(-c.az,0,c.ax);cable.scale.y=L;cable.position.y=-L/2;hub.position.y=-L;prongs.forEach((p,i)=>p.rotation.z=c.th[i]);
  const x=hx(),z=hz(),on=c.st==='idle'&&(mc?1:S.lv<2)&&!(c.x<CH+.2&&c.z>CZ-.2);aim.visible=on;ray.visible=on&&!mc&&S.lv===0;
  if(on){let y=0,q=0;for(const t of toys){const d=Math.hypot(t.x-x,t.z-z);if(d<t.r){const h=t.y+Math.sqrt(t.r*t.r-d*d);if(h>y){y=h;q=1-d/t.r}}}
    aim.position.set(x,y+.03,z);aim.material.color.set(!mc&&S.lv===0&&q>.62?'#00b894':'#fff');ray.material.color.copy(aim.material.color);const a=c.y-.35;ray.scale.y=a-y;ray.position.set(x,(a+y)/2,z)}
  const jx=(keys.r|0)-(keys.l|0)||joy.x,jy=(keys.u|0)-(keys.d|0)||joy.y;stick.rotation.set(-jy*.4+.2,0,-jx*.4);btn.position.y=-.68-(c.st==='idle'?0:.05);
  if(!hold){const r=$('joy').clientWidth*.2;$('nub').style.transform=`translate(${jx*r}px,${-jy*r}px)`}
  const rb=c.st!=='idle'||pit[mc]>=4;led.color.setHSL(rb?(clock*.6)%1:TH[mc].led,1,rb?.7:.76);
  aimCam(dt);rd.render(scene,camera);
}
function frame(n){
  const raw=(n-last)/1000||0,dt=Math.min(.05,raw);last=n;if(tab<2){acc+=dt;while(acc>=1/120){acc-=1/120;tick()}}
  draw(dt);
  slow=raw>.03&&raw<.3?slow+1:Math.max(0,slow-1);if(slow>40&&dpr>1){dpr=Math.max(1,dpr-.35);slow=0;size()}
  requestAnimationFrame(frame);
}
/* ================= Điều khiển ================= */
let hold=0;const J=$('joy');
const jm=e=>{const r=J.getBoundingClientRect(),m=r.width*.34;let x=e.clientX-r.left-r.width/2,y=e.clientY-r.top-r.height/2;const d=Math.hypot(x,y);if(d>m){x*=m/d;y*=m/d}$('nub').style.transform=`translate(${x}px,${y}px)`;const k=d<m*.1?0:1;joy.x=x/m*k;joy.y=-y/m*k};
J.onpointerdown=e=>{e.preventDefault();J.setPointerCapture(e.pointerId);hold=1;jm(e);beep(240,.05,'square',.025)};
J.onpointermove=e=>{if(hold)jm(e)};
const jo=()=>{hold=0;joy.x=joy.y=0};J.onpointerup=J.onpointercancel=J.onlostpointercapture=jo;J.oncontextmenu=e=>e.preventDefault();
let dg=null;const rc=new THREE.Raycaster();
cv.onpointerdown=e=>{cv.setPointerCapture(e.pointerId);dg=[e.clientX,e.clientY,e.pointerId]};
cv.onpointermove=e=>{if(!dg||dg[2]!==e.pointerId||tab===2)return;cam.ta=clamp(cam.ta-(e.clientX-dg[0])*.006,-1.45,1.45);cam.te=clamp(cam.te+(e.clientY-dg[1])*.005,.02,1.35);dg[0]=e.clientX;dg[1]=e.clientY;mark(-1)};
cv.onpointerup=e=>{if(dg&&tab===2){const dx=e.clientX-dg[0];if(un)poke();else if(Math.abs(dx)>45)choose(sel+(dx<0?1:-1));else{rc.setFromCamera(new THREE.Vector2(e.clientX/W*2-1,1-e.clientY/H*2),camera);const h=rc.intersectObjects(bx,true)[0];if(h){let o=h.object;while(o.userData.i==null)o=o.parent;choose(o.userData.i)}}}dg=null};
cv.onpointercancel=()=>dg=null;
$('nav').onclick=e=>{const b=e.target.closest('button');if(b){area(+b.dataset.t);if(e.detail)b.blur()}};
$('vw').onclick=e=>{const b=e.target.closest('button');if(b){view(+b.dataset.v);if(e.detail)b.blur()}};
$('go').onclick=e=>{go();if(e.detail)$('go').blur()};$('nud').onclick=e=>{nudge();if(e.detail)$('nud').blur()};
$('pv').onclick=()=>choose(sel-1);$('nx').onclick=()=>choose(sel+1);$('tr').onclick=()=>openTray(false);$('sl').onclick=()=>openTray(true);$('tk').onclick=()=>{if(S.ve){S.ve--;unbox()}};$('uo').onclick=poke;
const KM={ArrowLeft:'l',ArrowRight:'r',ArrowUp:'u',ArrowDown:'d',KeyA:'l',KeyD:'r',KeyW:'u',KeyS:'d'},open=()=>document.querySelector('dialog[open]');
addEventListener('keydown',e=>{if(open()||e.ctrlKey||e.metaKey||e.altKey)return;const k=KM[e.code];
  if(tab===2){if(!un&&!e.repeat&&(k==='l'||k==='r')){e.preventDefault();choose(sel+(k==='r'?1:-1))}return}
  if(k){e.preventDefault();keys[k]=1}else if(e.code==='Space'&&!e.target.closest?.('button')){e.preventDefault();if(!e.repeat)go()}else if(e.code==='KeyH'&&!e.repeat)nudge();else if(/^[1-4]$/.test(e.key))view(e.key-1)});
addEventListener('keyup',e=>{const k=KM[e.code];if(k)keys[k]=0});
addEventListener('blur',()=>{for(const k in keys)keys[k]=0});
$('bs').onclick=()=>{shelf();$('ds').showModal()};$('bo').onclick=()=>$('do').showModal();
for(const d of document.querySelectorAll('dialog'))d.addEventListener('click',e=>{if(e.target===d&&e.offsetX<0||e.target.hasAttribute('data-x'))d.close()});
[0,1,2].forEach(i=>$('lv'+i).onchange=()=>{S.lv=i;save()});
$('mix').onclick=()=>{for(const t of toys){t.px=t.x-rnd(-.06,.06);t.pz=t.z-rnd(-.06,.06);t.py=t.y-rnd(.05,.1)}beep(120,.3,'sawtooth',.05,60);$('do').close()};
$('neu').onclick=()=>{$('do').close();if(claw.st!=='idle'){say('Đợi càng về chỗ rồi đổi thú nhé.');return}if(S.xu<3){say('Cần 3 xu để đổi lứa thú mới.');return}S.xu-=3;save();ui();toys.forEach(drop);toys=[];fill(1.2);say('Một lứa thú mới vừa vào tủ!');tune([440,554,659]);hello()};
$('snd').onclick=()=>{S.snd=!S.snd;save();ui();beep(660)};
let ask=0;$('rst').onclick=e=>{const b=e.target;if(!ask){ask=setTimeout(()=>{ask=0;b.textContent='Chơi lại từ đầu'},4000);b.textContent='Bấm lần nữa để xoá hết';return}
  clearTimeout(ask);ask=0;b.textContent='Chơi lại từ đầu';Object.assign(S,{xu:15,got:{},bag:{},ve:0});save();ui();if(tab===2)shopUI();$('do').close();say('Bắt đầu lại với 15 xu và kệ trống.')};

/* ================= Khởi động ================= */
(async()=>{
  const s=new THREE.Scene(),c=new THREE.PerspectiveCamera(24,1,.1,30),l=new THREE.DirectionalLight('#fff',1.5),all=[...T,...VIP,...FIG];s.environment=scene.environment;c.position.set(0,.55,8.1);c.lookAt(0,.3,0);l.position.set(-2,4,5);s.add(l,new THREE.HemisphereLight('#fff','#ffc9bb',.95));
  const m=new THREE.Mesh(bit,plush);m.rotation.set(.04,-.22,0);s.add(m);rd.setPixelRatio(1);cv.style.visibility='hidden';
  for(let i=0;i<all.length;i++){const t=all[i],b=new Khuon();t.f(b);t.geo=b.done();m.geometry=t.geo;m.material=t.k>2?shiny:plush;rd.setSize(200,200,false);rd.render(s,c);t.im=document.createElement('canvas');t.im.width=t.im.height=200;t.im.getContext('2d').drawImage(cv,0,0);t.src=t.im.toDataURL();
    if(i%6===5){$('load').textContent=`Đang xếp thú vào tủ... ${i+1}/${all.length}`;await new Promise(r=>setTimeout(r))}}
  buildShop();$('lv'+(S.lv|0)).checked=true;machine(0);ui();hello();size();addEventListener('resize',size);cv.style.visibility='';$('load').remove();requestAnimationFrame(frame);
  /*T*/
})();
}
</script>
</body>
</html>
'''

st.iframe(GAME, height=900)
