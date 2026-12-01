# 컴퓨터 웹브라우저용 아이폰 틀 + 주간/야간 버튼을 index.html 의 <meta charset> 바로 뒤에 넣는다.
# 사용: python3 -I inject.py 앱1/index.html 앱2/index.html ...   (이미 들어 있으면 새 판으로 바꿔 끼움)
import sys, json, re
VER = 'phone-frame v4'
WRAP = r'''<meta name="viewport" content="width=device-width,initial-scale=1"><title>…</title><style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:radial-gradient(ellipse at 50% 30%,#2a3240,#12161d 70%);display:flex;flex-direction:column;gap:14px;align-items:center;justify-content:center;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Apple SD Gothic Neo","Malgun Gothic",system-ui,sans-serif}
.tg{display:flex;gap:4px;padding:4px;border-radius:999px;background:rgba(255,255,255,.08);box-shadow:inset 0 0 0 1px rgba(255,255,255,.12)}
.tg button{all:unset;cursor:pointer;padding:7px 16px;border-radius:999px;color:#c9d1dc;font-size:14px;font-weight:600}
.tg button:hover{color:#fff}.tg button[aria-pressed="true"]{background:#fff;color:#111}
.ph{--h:min(932px,calc(100vh - 110px));position:relative;flex:none;width:454px;height:calc(var(--h) + 24px);border-radius:68px;
 background:linear-gradient(135deg,#5b5f66,#2b2e33 35%,#1a1c20 65%,#4a4e55);box-shadow:inset 0 0 0 2px #6d7178,inset 0 0 0 5px #0a0a0b,0 30px 80px rgba(0,0,0,.55)}
.ph::after{content:"";position:absolute;left:-4px;top:110px;width:4px;height:34px;border-radius:2px 0 0 2px;background:#3a3d42;
 box-shadow:0 70px 0 0 #3a3d42,0 140px 0 0 #3a3d42,458px 110px 0 0 #3a3d42,458px 140px 0 0 #3a3d42}
.sc{position:absolute;inset:12px;border-radius:56px;overflow:hidden;background:#fff;color:#000;display:flex;flex-direction:column}
.sb{flex:none;height:54px;position:relative;display:flex;align-items:center;justify-content:space-between;padding:4px 34px 0 50px;box-sizing:border-box;font-weight:600;font-size:16px}
.sb i{position:absolute;left:50%;top:11px;transform:translateX(-50%);width:124px;height:36px;border-radius:20px;background:#000}
.sb svg{display:block}
iframe{flex:1 1 auto;min-height:0;border:0;width:100%;display:block;background:transparent}
.hb{flex:none;height:26px;position:relative}.hb::after{content:"";position:absolute;left:50%;bottom:8px;transform:translateX(-50%);width:136px;height:5px;border-radius:3px;background:currentColor;opacity:.85}
</style><body><div class="tg" role="group" aria-label="화면 밝기"><button data-m="light">☀️ 주간</button><button data-m="dark">🌙 야간</button></div>
<div class="ph"><div class="sc" id="sc"><div class="sb"><span id="tm"></span><i></i>
<svg width="68" height="13" viewBox="0 0 68 13" fill="currentColor"><rect x="0" y="8" width="3" height="4" rx="1"/><rect x="5" y="6" width="3" height="6" rx="1"/><rect x="10" y="3" width="3" height="9" rx="1"/><rect x="15" y="0" width="3" height="12" rx="1"/>
<path d="M30 3.2a9 9 0 0 1 12 0l-1.4 1.5a7 7 0 0 0-9.2 0zM32.6 6a5.3 5.3 0 0 1 6.8 0L36 9.6z"/>
<rect x="44.5" y="1" width="20" height="10.5" rx="3" fill="none" stroke="currentColor" opacity=".45"/><rect x="46.5" y="3" width="16" height="6.5" rx="1.6"/><rect x="65.5" y="4.3" width="1.6" height="4" rx=".8" opacity=".45"/></svg>
</div><iframe id="f" allow="geolocation; camera; microphone; clipboard-read; clipboard-write; web-share; fullscreen"></iframe><div class="hb"></div></div></div>
<script>
var f=document.getElementById("f"),sc=document.getElementById("sc"),tm=document.getElementById("tm"),K="pf-theme",sys=matchMedia("(prefers-color-scheme: dark)");
var mode;try{mode=localStorage.getItem(K)}catch(e){}if(mode!=="light"&&mode!=="dark")mode=sys.matches?"dark":"light";
f.src=location.href;
function clk(){var d=new Date();tm.textContent=d.getHours()+":"+("0"+d.getMinutes()).slice(-2);}clk();setInterval(clk,10000);
/* 주간/야간: 앱 CSS의 (prefers-color-scheme) 조건을 골라 둔 쪽으로 바꿔 끼워요. (같은 사이트라 틀에서 바꿀 수 있음) */
var ORIG=new WeakMap(),dk=false,inv=false,RX=/\(\s*prefers-color-scheme\s*:\s*(dark|light)\s*\)/g;
function fix(rules){for(var i=0;i<rules.length;i++){var r=rules[i];if(r.media&&r.cssRules){var o=ORIG.get(r);if(o===undefined){o=r.media.mediaText;ORIG.set(r,o);}
if(RX.test(o)){RX.lastIndex=0;dk=true;var n=o.replace(RX,function(_,w){return w===mode?"(min-width:0px)":"(max-width:0.01px)";});if(r.media.mediaText!==n)r.media.mediaText=n;}RX.lastIndex=0;}
if(r.cssRules)try{fix(r.cssRules)}catch(e){}}}
function theme(){try{var d=f.contentDocument;if(!d)return;for(var i=0;i<d.styleSheets.length;i++){try{fix(d.styleSheets[i].cssRules)}catch(e){}}
/* 앱에 어두운 화면이 없으면 야간엔 색을 반전해요(사진·그림은 원래 색). */
inv=mode==="dark"&&!dk;var st=d.getElementById("pf-inv"),h=d.documentElement;
if(inv&&!st){st=d.createElement("style");st.id="pf-inv";st.textContent="html{filter:invert(1) hue-rotate(180deg)}img,video,canvas,picture,iframe{filter:invert(1) hue-rotate(180deg)}";d.head.appendChild(st);
var b=getComputedStyle(h).backgroundColor;if(!b||b==="transparent"||/rgba\(.*,\s*0\)$/.test(b))b=d.body&&getComputedStyle(d.body).backgroundColor;h.style.backgroundColor=(b&&b!=="transparent"&&!/rgba\(.*,\s*0\)$/.test(b))?b:"#fff";}
if(!inv&&st){st.remove();h.style.backgroundColor="";}
h.style.colorScheme=inv?"light":mode;}catch(e){}}
[].forEach.call(document.querySelectorAll(".tg button"),function(b){b.setAttribute("aria-pressed",b.dataset.m===mode);
b.onclick=function(){mode=b.dataset.m;try{localStorage.setItem(K,mode)}catch(e){}[].forEach.call(document.querySelectorAll(".tg button"),function(x){x.setAttribute("aria-pressed",x===b);});theme();col();};});
f.addEventListener("load",function(){try{var d=f.contentDocument;document.title=d.title;var s=d.createElement("style");
s.textContent="*{scrollbar-width:none}*::-webkit-scrollbar{display:none}";d.head.appendChild(s);
var ic=d.querySelector('link[rel~="icon"],link[rel="apple-touch-icon"]');if(ic){var l=document.createElement("link");l.rel="icon";l.href=ic.href;document.head.appendChild(l);}}catch(e){}theme();});
function col(){try{var d=f.contentDocument;if(!d||!d.body)return;var c="";
[d.body,d.documentElement].some(function(el){var v=getComputedStyle(el).backgroundColor;if(v&&v!=="transparent"&&!/rgba\(.*,\s*0\)$/.test(v)){c=v;return true;}});
if(!c)c=mode==="dark"?"rgb(0,0,0)":"rgb(255,255,255)";var m=(c.match(/\d+(\.\d+)?/g)||[255,255,255]).slice(0,3).map(Number);if(inv){m=m.map(function(v){return 255-v;});c="rgb("+m.join(",")+")";}sc.style.background=c;
sc.style.color=(0.299*m[0]+0.587*m[1]+0.114*m[2])>150?"#000":"#fff";}catch(e){}}
setInterval(function(){theme();col();},700);
</script><plaintext style="display:none">'''
SNIP = '<script>/* ' + VER + ''' */
/* 컴퓨터 웹브라우저(마우스·넓은 창)에서는 아이폰 모양 틀 안에 이 앱을 띄워요(위에 주간/야간 버튼). 휴대폰·홈 화면 앱은 그대로.
   나머지 원래 페이지는 <plaintext> 로 막아 두 번 실행되지 않게 하고, 틀 안 iframe 이 같은 주소를 다시 열어요. */
(function(){try{if(window.top!==window.self||!matchMedia("(min-width:700px) and (hover:hover) and (pointer:fine)").matches)return;}catch(e){return;}
var h=''' + json.dumps(WRAP, ensure_ascii=False).replace('</', '<\\/') + ''';
document.write(h);})();
</script>
'''
OLD = re.compile(r'<script>/\* phone-frame v\d+ \*/.*?</script>\n', re.S)
for p in sys.argv[1:]:
    s = open(p, encoding='utf-8').read()
    s = OLD.sub('', s)
    a = re.search(r'<meta charset="?utf-8"?\s*/?>', s, re.I)
    assert a, p
    s = s[:a.end()] + '\n' + SNIP + s[a.end():].lstrip('\n')
    open(p, 'w', encoding='utf-8').write(s); print('ok', p)
