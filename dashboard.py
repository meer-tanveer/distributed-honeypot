PAGE=r'''<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Distributed Honeypot · Parallel Log Analysis</title>
<style>
*{box-sizing:border-box}body{min-height:100vh;margin:0;background:radial-gradient(ellipse at 25% 0,#17251e,transparent 47%),#080c0c;color:#f1f6f3;font:14px Arial,sans-serif;--lime:#b6fb75;--dim:#9caea8;--line:#ffffff14}main,header{width:min(94%,1420px);margin:auto}header,nav,.row,h2,.tabs{display:flex;align-items:center;gap:10px}header{justify-content:space-between;padding:21px 0;border-bottom:1px solid var(--line)}strong{font-size:17px;letter-spacing:-.5px}small,.dim{color:var(--dim);font-size:12px}small{display:block;margin-top:4px}nav,.tabs{background:#0a100f;border:1px solid var(--line);padding:5px;border-radius:40px;gap:2px;width:fit-content}button,input,select{font:inherit;background:#111b19;color:inherit;padding:10px 16px;border:1px solid var(--line);border-radius:12px}button{cursor:pointer;transition:.2s;border:none;background:transparent}button:hover{background:#263330}button.on,.action{background:var(--lime);color:#102110;font-weight:bold;box-shadow:0 0 25px #a9ff6219}button:disabled{opacity:.5}nav button,.tabs button{border-radius:32px;font-size:13px}#status{color:var(--lime);font-size:12px}#status:before{content:"";display:inline-block;background:currentColor;width:7px;height:7px;border-radius:50%;margin-right:8px;box-shadow:0 0 12px currentColor}h1{letter-spacing:-1.4px;font-size:29px;margin:0}h2{font-size:17px;letter-spacing:-.5px;margin:0 0 18px;justify-content:space-between}.head{justify-content:space-between;margin:24px 0 18px}.grid{display:grid;grid-template-columns:1.65fr 1fr;gap:16px;margin-bottom:16px}.panel{position:relative;border-radius:23px;border:1px solid #ffffff16;background:linear-gradient(135deg,#18211f,#101615 75%);padding:22px;box-shadow:inset 0 1px #ffffff08,0 10px 24px #0002;overflow:hidden;min-width:0}.hero{background:radial-gradient(circle at 75% 45%,#31553285,transparent 45%),linear-gradient(120deg,#1b3022,#0a130f);border-color:#b0ff872c;padding:30px;min-height:242px;display:flex;flex-direction:column;justify-content:center}.hero canvas{position:absolute;width:59%;height:100%;right:0;top:0}.hero>*:not(canvas){position:relative;width:fit-content}.hero b{font-size:clamp(46px,5vw,74px);letter-spacing:-3px;margin:10px 0 2px;font-weight:500}.hero button{margin-top:23px;border:1px solid #bcff8255;border-radius:24px;color:var(--lime);background:#bcff8210;font-size:13px}.stack{display:grid;gap:10px}.metric{display:flex;align-items:center;gap:16px;padding:11px 21px;background:linear-gradient(110deg,var(--shade),#121817 80%);border-radius:19px}.metric b{font-size:26px;margin-left:auto;font-weight:500}.gem{width:49px;height:49px;filter:drop-shadow(0 5px 9px var(--shade));transition:transform .4s}.metric:hover .gem{transform:rotate(-15deg) scale(1.12)}.chart{height:190px;position:relative;margin:0 0 22px 34px}.chart svg{width:100%;height:100%;overflow:visible}.axis{position:absolute;font-size:11px;color:var(--dim)}.tip{display:none;position:absolute;pointer-events:none;background:#243830;padding:8px;border-radius:8px;top:4px;border:1px solid #526855}.ring{width:160px;aspect-ratio:1;border-radius:100%;display:grid;place-items:center;box-shadow:0 7px #355743,0 12px 28px #0009,inset 0 3px 5px #fff8;transform:rotateX(23deg);flex-shrink:0}.core{background:#121a18;border-radius:100%;width:74%;height:74%;display:grid;place-content:center;text-align:center;font-size:30px;box-shadow:0 -7px #0a100e,0 1px #fff6}.legend{flex:1}.legend div{margin:15px 0}i{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:8px}.rank{margin:16px 0}.bar{background:#26312d;height:6px;border-radius:9px;margin-top:8px}.bar div{height:100%;border-radius:9px}.right{float:right}.scroll{overflow:auto}table{border-collapse:collapse;width:100%;text-align:left;font-size:13px}td,th{padding:12px 8px;border-bottom:1px solid var(--line);white-space:nowrap}th{color:var(--dim);font-weight:400}td:nth-child(2){color:var(--lime)}tr:hover{background:#ffffff06}select{padding:6px;font-size:12px}pre{background:#070c0b;padding:22px;border-radius:16px;white-space:pre-wrap;overflow-wrap:anywhere;min-height:180px;line-height:1.6;color:#bef7ce}.enter{animation:rise .45s ease-out}@keyframes rise{from{transform:translateY(5px)}}@media(max-width:980px){header{flex-wrap:wrap}nav{order:3;width:100%;justify-content:center}.grid{grid-template-columns:1fr}.stack{grid-template-columns:repeat(3,1fr)}.metric{padding:12px;gap:6px}.gem{width:34px}.metric b{font-size:20px}}@media(max-width:640px){.stack{grid-template-columns:1fr}nav button{padding:9px 6px;font-size:11px}.hero{padding:16px}.hero canvas{width:50%}.hero b{font-size:38px}.panel{padding:15px}.ring{width:125px}.head small{display:none}}@media(prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<header><div class=row><svg width=39 height=43 viewBox="0 0 40 44"><path fill="#b6fb75" d="M20 1L39 9V23L20 43 1 23V9Z"/><path fill="#203d21" d="M20 8L33 13V21L20 35 7 21V13Z"/><path fill="#b6fb75" d="M20 14L28 18 20 27 12 18Z"/></svg><strong>Distributed Honeypot<small>with Parallel Log Analysis</small></strong></div><nav></nav><span id=status>Connecting</span></header>
<main><div class="row head"><h1></h1><small id=info></small></div><div id=view></div></main>
<script>
const $=s=>document.querySelector(s), colors=['#b6fb75','#59ebcc','#b79bff','#ffad77','#79bfff'],pages=['Overview','Event log','Rankings','Alerts','Analysis'],headers={'X-Session':'TOKEN_HERE'},fmt=n=>n.toLocaleString('en-US'),esc=x=>String(x).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
let d,page=0,mode='Serial',minutes=30,query='',last='',timer,filename='',count=2
function globe(){
const c=$('canvas'),g=c.getContext('2d'),motion=!matchMedia('(prefers-reduced-motion:reduce)').matches
let tilt=0
c.onpointermove=e=>tilt=e.offsetX/c.clientWidth-.5
c.onpointerleave=()=>tilt=0
function frame(t){
if(!c.isConnected)return
const w=c.clientWidth,h=c.clientHeight,r=Math.min(w*.305,h*.372)
if(c.width!==w*2||c.height!==h*2){c.width=w*2;c.height=h*2}
g.setTransform(2,0,0,2,w,h);g.clearRect(-w/2,-h/2,w,h)
g.rotate(-.29+tilt*.4)
const disk=(x,y,a,col)=>{g.fillStyle=col;g.beginPath();g.arc(x,y,a,0,7);g.fill()}
let grad=g.createRadialGradient(-r*.46,-r*.58,0,0,0,r)
;['#638d49','#274728','#0c2117','#06130f','#609546'].forEach((v,i)=>grad.addColorStop([0,.38,.75,.96,1][i],v))
g.shadowBlur=40;g.shadowColor='#91ff624d';disk(0,0,r,grad);g.shadowBlur=0
for(let j=-20;j<=20;j++){
let a=j*.074,y=r*Math.sin(a),rr=r*Math.cos(a)
for(let k=0;k<88;k++){
let b=k*Math.PI/44+t*.00024+tilt,z=Math.cos(b)
if(z<0)continue
let bright=Math.sin(k*.4+j*.22)+Math.cos(j*.55-k*.12)>.35
g.globalAlpha=(.25+.75*z)*(bright?1:.28)
disk(rr*Math.sin(b),y,.55+z*.85,bright?'#ccff85':'#70e2b1')
}}
g.globalAlpha=1
for(let i=0;i<3;i++){
g.save();g.rotate([-.16,1.28,.58][i]);g.strokeStyle=colors[i]+'80';g.lineWidth=.8;g.beginPath();g.ellipse(0,0,r*1.47,r*.42,0,0,Math.PI);g.stroke()
let a=t*.00052+i*2,x=r*1.47*Math.cos(a),y=r*.42*Math.sin(a)
if(y>0||Math.hypot(x,y)>r){g.shadowBlur=14;g.shadowColor=colors[i];disk(x,y,4,colors[i]);disk(x-1,y-1,1.6,'white')}
g.restore()}
if(motion)timer=requestAnimationFrame(frame)
}frame(0)}

function gem(i){let c=colors[i];return '<svg class=gem viewBox="0 0 60 60"><defs><radialGradient id="g'+i+'" cx=".28" cy=".22" r=".85"><stop stop-color="white"/><stop offset=".32" stop-color="'+c+'"/><stop offset="1" stop-color="'+['','#137063','#50308b','#a03617'][i]+'"/></radialGradient></defs><g fill="url(#g'+i+')">'+['','<circle cx="22" cy="23" r="16"/><circle cx="36" cy="36" r="18"/>','<rect x="8" y="22" width="44" height="29" rx="10"/><rect x="8" y="8" width="44" height="29" rx="10"/><circle cx="38" cy="22" r="4" fill="#372354"/>','<path d="M24 10Q30 0 36 10L56 45Q59 54 48 54H12Q1 54 4 45Z"/><path stroke="#722c1c" stroke-width="5" stroke-linecap="round" d="M30 22V35M30 44V43"/>'][i]+'</g></svg>'}
function chart(){
let a=d.trend.slice(-minutes),peak=Math.max(1,...a.map(x=>x[1])),p=a.map((x,i)=>[i*600/(minutes-1),180-171*x[1]/peak])
if(!p.length)return '<p class=dim>Waiting for the first log entry</p>'
let line='M'+p.join(' L')
return '<div class=chart><svg viewBox="0 0 600 180" preserveAspectRatio="none"><defs><linearGradient id=fade x2="0" y2="1"><stop stop-color="#a6ff6b" stop-opacity=".46"/><stop offset="1" stop-color="#a6ff6b" stop-opacity="0"/></linearGradient></defs>'+[9,66,123,180].map(y=>'<path d="M0 '+y+'h600" stroke="#ffffff18" stroke-dasharray="4 4"/>').join('')+'<path d="'+line+' L600 180 H0Z" fill="url(#fade)"/><path d="'+line+'" fill="none" stroke="#b6fb75" stroke-width="2.5" stroke-linejoin="round" style="filter:drop-shadow(0 0 5px #b6fb7566)"/></svg>'+[0,1,2,3].map(i=>'<span class=axis style="left:-35px;top:'+i*30+'%">'+Math.round(peak*(3-i)/3)+'</span>').join('')+[0,1,2,3,4].map(i=>'<span class=axis style="bottom:-21px;left:calc('+i*25+'% - 16px)">'+a[Math.round((minutes-1)*i/4)][0]+'</span>').join('')+'<span class=tip></span></div>'}
function table(cols,rows){return '<div class=scroll><table><tr>'+cols.map(x=>'<th>'+x+'</th>').join('')+'</tr>'+rows.map(row=>'<tr>'+row.map(v=>'<td>'+esc(v)+'</td>').join('')+'</tr>').join('')+'</table></div>'+(!rows.length?'<p class=dim>No matching records</p>':'')}
function rank(title,a){return '<section class=panel><h2>'+title+'</h2>'+a.map(([k,n],i)=>'<div class=rank><span class=right>'+fmt(n)+'</span>'+esc(k)+'<div class=bar><div style="width:'+100*n/a[0][1]+'%;background:'+colors[i%5]+'"></div></div></div>').join('')+(!a.length?'No records yet':'')+'</section>'}
function sensors(){let start=0,parts=d.sensors.map(([k,n],i)=>{let end=start+n/d.total*100,v=colors[i%5]+' '+start+'% '+end+'%';start=end;return v})
return '<div class=row style="gap:9%;min-height:188px"><div class=ring style="background:'+(parts.length?'conic-gradient('+parts.join(',')+')':'#39453e')+'"><div class=core>'+d.sensors.length+'<small>Observed</small></div></div><div class=legend>'+d.sensors.map(([k,n],i)=>'<div><i style="background:'+colors[i%5]+'"></i>'+esc(k)+'<b class=right>'+Math.round(n/d.total*100)+'%</b><small>'+fmt(n)+' attempts</small></div>').join('')+'</div></div>'}
const cols=['Local time','Sensor','Source IP','Username','Test password']
function go(i){
page=i;cancelAnimationFrame(timer)
$('nav').innerHTML=pages.map((p,j)=>'<button class="'+(j===i?'on':'')+'" onclick="go('+j+')">'+p+'</button>').join('')
$('h1').textContent=pages[i]
let v=$('#view')
v.className='';void v.offsetWidth;v.className='enter'
if(!i){
v.innerHTML='<div class=grid><section class="panel hero"><canvas aria-hidden=true></canvas><span>Total login attempts</span><b id=total></b><span class=dim>All recorded events</span><button onclick="go(1)">Explore event log　↗</button></section><div class=stack>'+['Unique source IPs','Sensors observed','Flagged IPs'].map((x,j)=>'<div class="panel metric" style="--shade:'+['#13372f','#2c2442','#3a261e'][j]+'">'+gem(j+1)+x+'<b id=m'+j+' style="color:'+colors[j+1]+'"></b></div>').join('')+'</div><div class=grid style="grid-column:1/-1;margin:0"><section class=panel><h2>Attempt volume<select onchange="minutes=+this.value;update()">'+[15,30,60].map(n=>'<option value='+n+(minutes===n?' selected':'')+'>'+n+' min to latest event</option>').join('')+'</select></h2><div id=trend></div></section><section class=panel><h2>Sensor distribution</h2><div id=sensors></div></section></div></div><div class=grid id=lower></div>';globe()}
if(i===1)v.innerHTML='<section class=panel><h2>Latest 200 attempts<input placeholder="Filter IP, sensor, username" value="'+esc(query)+'" oninput="query=this.value;update()"></h2><div id=events></div></section>'
if(i===4)v.innerHTML='<section class=panel><div class=tabs>'+Object.keys(d.jobs).map(k=>'<button class="'+(mode===k?'on':'')+'" onclick="mode=this.textContent;go(4)">'+k+'</button>').join('')+'</div><p class=dim>'+({Serial:'Single process',MPI:'Choose 1–16 parallel processes',Benchmark:'1, 2 and 4 MPI processes · Median of three runs · Use a stable dataset such as big.log'})[mode]+'</p><div class=row style="flex-wrap:wrap"><input style="flex:1" aria-label="Log path" value="'+esc(filename||d.source)+'" oninput="filename=this.value">'+(mode==='MPI'?'<label>Processes <input type=number min=1 max=16 value='+count+' onchange="count=+this.value"></label>':'')+'<button id=run class=action onclick="run()">Run '+mode+'</button></div><pre></pre><img id=plot hidden style="max-width:100%;border-radius:15px"></section>'
update()}
function update(){
if(page===0){
$('#total').textContent=fmt(d.total);[d.unique,d.sensors.length,d.flags.length].forEach((v,i)=>$('#m'+i).textContent=fmt(v))
$('#trend').innerHTML=chart();$('#sensors').innerHTML=sensors()
$('#lower').innerHTML='<section class=panel><h2>Recent attempts<button class=dim onclick="go(1)">View all ↗</button></h2>'+table(cols.slice(0,4),d.rows.slice(0,5).map(r=>r.slice(0,4)))+'</section>'+rank('Top sources',d.ips.slice(0,5))
let c=$('.chart');if(c){let tip=$('.tip');c.onmousemove=e=>{let x=Math.max(0,Math.min(1,(e.clientX-c.getBoundingClientRect().left)/c.clientWidth)),a=d.trend.slice(-minutes)[Math.round(x*(minutes-1))];tip.style.display='block';tip.style.left=Math.min(c.clientWidth-140,x*c.clientWidth)+'px';tip.textContent=a[0]+' · '+a[1]+' attempts'};c.onmouseleave=()=>tip.style.display='none'}}
if(page===1)$('#events').innerHTML=table(cols,d.rows.filter(r=>r.slice(1,4).join(' ').toLowerCase().includes(query.toLowerCase())))
if(page===2)$('#view').innerHTML='<div class=grid>'+rank('Source IPs',d.ips)+rank('Usernames',d.users)+rank('Test passwords',d.passwords)+'</div>'
if(page===3)$('#view').innerHTML='<section class=panel><h2>10+ attempts per fixed minute</h2>'+table(['Source IP','Peak / minute','Flagged windows','Total attempts'],d.flags)+'</section>'
if(page===4){$('pre').textContent=d.jobs[mode]||'Results will appear here.';$('#run').disabled=!!d.running;if(mode==='Benchmark'&&d.jobs.Benchmark.endsWith('Exit code 0'))fetch('/plot',{headers}).then(r=>r.ok?r.blob():null).then(b=>{if(b&&$('#plot')&&mode==='Benchmark'){$('#plot').hidden=false;$('#plot').src=URL.createObjectURL(b)}})}}
async function run(){
$('#run').disabled=true
let r=await fetch('/run',{method:'POST',headers,body:JSON.stringify({mode,file:filename||d.source,n:count})})
if(!r.ok){alert(await r.text());$('#run').disabled=false}else last=''}
async function poll(){try{let r=await fetch('/stats',{headers}),s=await r.text()
if(!r.ok)throw Error()
if(last!==s){let first=!d;d=JSON.parse(s);first?go(0):update();last=s}
$('#status').textContent=d.running?d.running+' running':d.total?'Monitoring':'Waiting for data'
$('#info').textContent=d.file+'   /   '+new Date().toLocaleTimeString()
}catch(e){$('#status').textContent='Disconnected'}setTimeout(poll,1000)}poll()
</script></html>'''
"""Local dashboard. Run python dashboard.py from your virtual environment."""
import argparse, json, os, secrets, subprocess, sys, threading, time, webbrowser
from collections import deque, Counter
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from common import Stats, read_new, LOG_FILE, HERE, top_n

key = secrets.token_urlsafe(32)
lock = threading.Lock()
jobs = dict(Serial='', MPI='', Benchmark='')
running = ''
class Log:
    def __init__(self):
        self.pos, self.stats = 0, Stats()
        self.rows, self.minutes = deque(maxlen=200), Counter()
        self.latest = 0
        self.flags = []

    def snapshot(self):
        if self.pos and (not path.exists() or path.stat().st_size < self.pos):
            self.__init__()
        lines,self.pos = read_new(path,self.pos,256*1024)
        for raw in lines:
            try:
                e=json.loads(raw)
                ts=int(e['ts'])
                stamp=time.strftime('%d %b  %H:%M:%S',time.localtime(ts))
                fields=[e[k] for k in ('sensor','ip','user','pass')]
                if not all(isinstance(v,str) for v in fields):
                    continue
            except (TypeError,KeyError,ValueError,OverflowError,OSError):
                continue
            self.stats.feed([raw])
            self.rows.appendleft([stamp,*fields])
            self.minutes[ts//60]+=1
            self.latest=max(self.latest,ts//60)
        s=self.stats
        if lines:
            self.flags=[[ip,p,n,s.ips[ip]] for ip,p,n in s.brute_force()]
        return dict(total=s.total,unique=len(s.ips),flags=self.flags,rows=list(self.rows),
                    sensors=top_n(s.sensors),ips=top_n(s.ips),users=top_n(s.users),passwords=top_n(s.passwords),
                    trend=[[time.strftime('%H:%M',time.localtime(m*60)),self.minutes[m]]
                           for m in range(self.latest-59,self.latest+1)] if self.latest else [],
                    jobs=jobs.copy(),running=running,file=path.name,source=str(path))

def execute(mode,cmd):
    global running
    try:
        p=subprocess.run(cmd,cwd=HERE,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,errors='replace')
        jobs[mode]=p.stdout+'\nExit code '+str(p.returncode)
    except OSError as err:
        jobs[mode]=str(err)
    finally:
        running=''

class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args): pass
    def reply(self,data,kind='application/json',status=200):
        body=data if isinstance(data,bytes) else data.encode()
        self.send_response(status)
        self.send_header('Content-Type',kind)
        self.send_header('Content-Length',str(len(body)))
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Frame-Options','DENY')
        self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; frame-ancestors 'none'; base-uri 'none'")
        self.end_headers()
        self.wfile.write(body)
    def do_GET(self):
        if self.headers.get('Host')!=host: return self.send_error(403)
        if self.path=='/': return self.reply(PAGE.replace('TOKEN_HERE',key),'text/html; charset=utf-8')
        if self.headers.get('X-Session')!=key: return self.send_error(403)
        if self.path=='/plot' and (Path(HERE)/'benchmark.png').exists():
            return self.reply((Path(HERE)/'benchmark.png').read_bytes(),'image/png')
        if self.path=='/stats':
            with lock: data=log.snapshot()
            return self.reply(json.dumps(data))
        self.send_error(404)
    def do_POST(self):
        global running
        if self.headers.get('Host')!=host or self.headers.get('Origin')!='http://'+host or self.headers.get('X-Session')!=key or self.path!='/run':
            return self.send_error(403)
        try:
            a=json.loads(self.rfile.read(min(4096,int(self.headers['Content-Length']))))
            mode=a['mode']
            f=Path(a['file']).expanduser()
            if not f.is_absolute(): f=Path(HERE)/f
            if f.suffix!='.log' or not f.is_file(): raise ValueError
            n=int(a['n'])
            if not 1<=n<=16: raise ValueError
            py=sys.executable
            cmd={'Serial':[py,'analyze_serial.py',str(f)],
                 'MPI':['mpirun','-n',str(n),'--oversubscribe',py,'analyze_mpi.py',str(f)],
                 'Benchmark':[py,'benchmark.py',str(f),'--procs','1','2','4','--repeats','3']}[mode]
        except (KeyError,ValueError,TypeError,OSError):
            return self.reply('Check the .log path and process count (1–16).','text/plain',400)
        with lock:
            if running: return self.reply('An analysis is running.','text/plain',409)
            running=mode
            jobs[mode]='Running…'
            threading.Thread(target=execute,args=(mode,cmd),daemon=True).start()
        self.reply('{}')

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--log',default=LOG_FILE)
    ap.add_argument('--no-browser',action='store_true')
    args=ap.parse_args()
    path=Path(args.log).resolve()
    log=Log()
    server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
    host='127.0.0.1:'+str(server.server_port)
    url='http://'+host+'/'
    print(url,flush=True)
    if not args.no_browser: webbrowser.open(url)
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()

