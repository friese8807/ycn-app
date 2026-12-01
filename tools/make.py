# github.io용 앱 페이지 만들기: 드라이브 앱 화면(Index.html)에 직접 통신 코드를 붙여요.
import sys
src, out = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
EXEC = "https://script.google.com/macros/s/AKfycbzhbaZtMcPyhMlsOBEt1cqps72dyTTdhso3vsjWXAA69xLrck1xABlOnCCfZMnQRISg/exec"
def rep(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
rep('<base target="_top">\n', '')
rep('<title>윤호, 채원이네</title>', '''<title>윤호, 채원이네</title>
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="윤호채원">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="theme-color" content="#f3f5f8" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#10141b" media="(prefers-color-scheme: dark)">
<link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon-v5.png">
<link rel="icon" type="image/png" sizes="192x192" href="icon-192.png?v=4">
<link rel="manifest" href="manifest.webmanifest?v=5">
<style>
/* 홈 화면 앱: 본문만 안쪽에서 스크롤하고 탭바는 화면 맨 아래에 붙여 둬요. (아이폰에서 탭바가 스크롤 따라 움직이지 않게) */
html{background:var(--solid)!important;height:100%;overflow:hidden}
html body{height:100%;overflow:hidden;display:flex;flex-direction:column;padding:0!important}
#sc{flex:1 1 auto;min-height:0;overflow-y:auto;-webkit-overflow-scrolling:touch;overscroll-behavior-y:contain;
 padding:max(4px,var(--sat)) max(16px,env(safe-area-inset-right,0px)) 20px max(16px,env(safe-area-inset-left,0px))}
html body .tabs{position:relative!important;bottom:auto!important;flex:none;background:var(--solid)!important;-webkit-backdrop-filter:none;backdrop-filter:none;
 padding-bottom:max(6px,calc(var(--sab) - 14px))!important}
</style>''')
rep('''if(!window.google?.script?.run){ reject({code:"network",message:"구글 앱 스크립트에서 열어야 해요"}); return; }''',
'''if(!window.google?.script?.run){ apiFetch(Object.assign({}, payload, {action, auth:S.auth, meta:META}))
  .then(res=>{ if(res&&res.ok) resolve(res.data); else reject(res||{code:"error",message:"처리하지 못했어요"}); })
  .catch(e=>{ if(e&&e.noapi&&!window.__fellback){ window.__fellback=1; location.replace("frame.html"); }
    reject({code:"network",message:"서버에 연결하지 못했어요. 잠시 후 다시 해주세요."}); }); return; }''')
rep('/* ---------- server ---------- */', '''/* ---------- server ---------- */
/* 홈 화면 앱(github.io)에서는 구글 서버와 데이터만 주고받아요. 서버가 아직 준비 안 됐으면 예전 방식(frame.html)으로 열어요. */
const EXEC_URL = "%s";
function apiFetch(body){
  return fetch(EXEC_URL,{method:"POST",headers:{"Content-Type":"text/plain;charset=utf-8"},body:JSON.stringify(body),redirect:"follow"})
    .then(r=>r.text()).then(t=>{ try{ return JSON.parse(t); }catch(e){ const err=new Error("noapi"); err.noapi=true; throw err; } });
}''' % EXEC)
rep('<div class="wrap">', '<div id="sc"><div class="wrap">')
rep('</div>\n</div>\n<nav class="tabs"', '</div>\n</div>\n</div>\n<nav class="tabs"')
assert s.count('window.scrollTo(0,0)')==2
s = s.replace('window.scrollTo(0,0)', 'document.getElementById("sc").scrollTo(0,0)')
rep('document.body.className = "k-"+(curKid()||S.kid)+(S.auth&&S.tab!=="check"?" slim":"");', 'document.body.className = "k-"+(curKid()||S.kid)+(S.auth&&S.tab!=="check"?" slim":""); document.documentElement.classList.toggle("pmode", !!S.auth && !isKid());')
import time, os
BUILD = str(int(time.time()))
# 새 버전이 올라가면 휴대폰이 저장해 둔 예전 화면 대신 새 화면을 열어요. (주소 뒤에 ?v=번호를 바꿔 캐시를 피함, 버전마다 한 번만)
rep('</head>', """<script>(function(){var B="%s";function chk(){fetch("version.txt?t="+Date.now(),{cache:"no-store"}).then(function(r){return r.text()}).then(function(v){v=(v||"").trim();
if(!/^[0-9]+$/.test(v)||v===B)return;try{if(sessionStorage.getItem("ycn-up")===v)return;sessionStorage.setItem("ycn-up",v)}catch(e){}
location.replace(location.pathname+"?v="+v+location.hash)}).catch(function(){})}
chk();document.addEventListener("visibilitychange",function(){if(!document.hidden)chk()})})();</script>
</head>""" % BUILD)
open(out, 'w', encoding='utf-8').write(s)
open(os.path.join(os.path.dirname(os.path.abspath(out)), 'version.txt'), 'w').write(BUILD + '\n')
print(len(s))
# 컴퓨터 웹브라우저용 아이폰 틀(주간/야간 버튼)을 끼워 넣어요.
import subprocess
subprocess.run(['python3','-I',os.path.join(os.path.dirname(os.path.abspath(__file__)),'phone-frame.py'),out],check=True)
