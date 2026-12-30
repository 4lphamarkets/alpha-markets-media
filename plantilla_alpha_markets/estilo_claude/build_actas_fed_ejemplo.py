import json,subprocess
SP=1.1
P='/home/claude/alpha-markets-media/plantilla_alpha_markets'
D=[float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'vo/s{i}.mp3']))/SP for i in range(6)]
v=[];T=[0];t=0.1
for i in range(6):
    v.append(t);t+=D[i]+0.15
    if i<5:T.append(t);t+=0.1
END=v[5]+D[5]+1.0
def w(i,x): return v[i]+x/SP
K=dict(T=T,END=round(END,3),
 h=[w(0,.2),w(0,1.05),w(0,2.7),w(0,3.45)],
 clock=w(1,1.3),actas=w(1,4.4),
 rate=w(2,2.2),vote=w(2,5.1),
 dots=w(3,.96),hi=w(3,3.6),
 bar=w(4,1.3),q=w(4,3.9),hard=w(4,5.2),soft=w(4,8.4))
print(K['END'],[round(x,2) for x in T])
src=open(P+'/estilo_claude/pce.html').read()
head=src[:src.index('<!-- S0 HOOK -->')].replace('PLAT',P)
s5=src[src.index('<!-- S5 CLOSE -->'):src.index('<div id="prog"')].replace('PLAT',P).replace('file:///home/claude/btc_test/assets','file://'+P+'/estilo_claude/assets').replace('DEL DATO DE HOY?','DE LAS ACTAS?')
helpers=src[src.index('<script>')+8:src.index('const T=28.4;')]
s5js=src[src.index(' // S5\n'):src.index('\nrender(0);')]
s5js=s5js[s5js.index(' if(o>0){'):].rstrip()[:-1].replace('const lt=t-23.7;','const lt=(t-K.T[5])*Math.min(1,4.7/(K.END-K.T[5]));')
src_line=lambda s:f'<div class="abs center" style="top:1790px;font-size:24px;color:var(--mute);letter-spacing:3px">{s}</div>'
dots=''
def dot(x,y,c,i): return f'<circle class="dt" data-i="{i}" cx="{x}" cy="{y}" r="30" fill="{c}"/>'
n=0
for k in range(8): dots+=dot(195+k*98,150,'#FF5A5F',n);n+=1
for k in range(9): dots+=dot(146+k*98,330,'#FF5A5F',n);n+=1
dots+=dot(540,760,'#34F5B0',n)
votes=''.join(f'<div class="vt" style="width:120px;height:120px;border-radius:50%;border:5px solid var(--mint);display:flex;align-items:center;justify-content:center;font-size:66px;color:#04120c">✓</div>' for _ in range(12))
body=f'''<!-- S0 HOOK -->
<div id="S0" class="scene abs">
 <div id="h_tag" class="abs center" style="top:330px"><span class="pill" style="color:var(--red);border-color:var(--red);font-size:40px">● HOY · 30 DIC</span></div>
 <div id="h1" class="abs center an hl" style="top:480px">ESTA NOCHE</div>
 <div id="h2" class="abs center an hl" style="top:690px;color:var(--gold);text-shadow:0 0 60px rgba(242,199,68,.55)">LA FED</div>
 <div id="h3" class="abs center an hl" style="top:900px">PUEDE MOVER</div>
 <div id="h4" class="abs center an" style="top:1110px;font-size:140px;color:var(--mint);white-space:nowrap">TODO EL MERCADO</div>
 <div id="h5" class="abs center lab" style="top:1420px;font-size:54px;color:var(--mint)">HOY EN ALPHA MARKETS…</div>
</div>
<div id="S1" class="scene abs">
 <div class="abs center lab" style="top:290px;font-size:38px;color:var(--ink)">HOY · HORA DE ESPAÑA</div>
 <svg class="abs" style="left:0;top:380px" width="1080" height="800" viewBox="0 0 1080 800"><g id="ticks"></g>
  <circle cx="540" cy="400" r="300" fill="none" stroke="rgba(244,255,249,.10)" stroke-width="26"/>
  <circle id="ring" cx="540" cy="400" r="300" fill="none" stroke="#34F5B0" stroke-width="26" stroke-linecap="round" transform="rotate(-90 540 400)"/></svg>
 <div id="s1_time" class="abs center an" style="top:640px;font-size:250px">20:00</div>
 <div id="sab" class="abs card" style="left:70px;top:1290px;width:940px;height:420px;border-color:var(--gold)">
  <div class="lab" style="position:absolute;left:50px;top:40px;color:var(--gold);font-size:46px">SE PUBLICAN LAS…</div>
  <div class="an" style="position:absolute;left:50px;top:130px;font-size:104px;line-height:1.12">ACTAS DE <span style="color:var(--mint)">LA FED</span></div>
  <div class="lab" style="position:absolute;left:50px;top:310px;font-size:34px;color:var(--ink);letter-spacing:3px">REUNIÓN DEL 8 Y 9 DE DICIEMBRE</div>
 </div>
</div>
<div id="S2" class="scene abs">
 <div class="abs center lab" style="top:290px;font-size:40px;color:var(--ink)">9 DE DICIEMBRE · SUBIDA DE 0,25</div>
 <div id="r_old" class="abs center an" style="top:420px;font-size:100px;color:var(--mute)">3,75–4,00 %</div>
 <div id="r_arr" class="abs center an" style="top:560px;font-size:110px;color:var(--red)">▼</div>
 <div id="r_new" class="abs center an" style="top:710px;font-size:180px;color:var(--red);text-shadow:0 0 60px rgba(255,90,95,.45)">4,00–4,25 %</div>
 <div id="v_lab" class="abs center lab" style="top:1070px;font-size:44px;color:var(--mint)">VOTACIÓN UNÁNIME</div>
 <div class="abs" style="left:110px;top:1170px;width:860px;display:flex;flex-wrap:wrap;gap:24px 28px">{votes}</div>
 <div id="v_num" class="abs center an" style="top:1575px;font-size:180px;color:var(--mint)">12 – 0</div>
 {src_line('FUENTES: NEWSQUAWK · ADMIRAL MARKETS')}
</div>
<div id="S3" class="scene abs">
 <div class="abs center lab" style="top:290px;font-size:36px;color:var(--ink)">DÓNDE VEN LOS TIPOS A FINALES DE 2027</div>
 <svg class="abs" style="left:0;top:400px" width="1080" height="840" viewBox="0 0 1080 840">
  <line x1="60" x2="1020" y1="510" y2="510" stroke="#F4FFF9" stroke-width="4" stroke-dasharray="14 14"/>
  <text x="540" y="490" fill="#F4FFF9" font-family="Mont" font-size="32" text-anchor="middle" letter-spacing="3">HOY · 4,00–4,25 %</text>
  <text x="540" y="75" fill="#FF5A5F" font-family="Mont" font-size="34" text-anchor="middle">4,875 % · 8 MIEMBROS</text>
  <text x="540" y="255" fill="#FF5A5F" font-family="Mont" font-size="34" text-anchor="middle">4,625 % · 9 MIEMBROS</text>
  <text x="540" y="690" fill="#34F5B0" font-family="Mont" font-size="34" text-anchor="middle">3,625 % · 1 MIEMBRO</text>
  {dots}</svg>
 <div id="d_big" class="abs center an" style="top:1330px;font-size:250px;color:var(--red)">17 DE 18</div>
 <div id="d_lab" class="abs center lab" style="top:1630px;font-size:42px;color:var(--ink)">VEN TIPOS MÁS ALTOS</div>
 {src_line('FUENTE: PROYECCIONES DE LA FED · DIC 2026')}
</div>
<div id="S4" class="scene abs">
 <div class="abs center lab" style="top:300px;font-size:36px;color:var(--ink)">PROBABILIDAD DE SUBIDA EL 27 DE ENERO</div>
 <div id="pnum" class="abs center an" style="top:380px;font-size:260px;color:var(--red)">+80 %</div>
 <div class="abs" style="left:70px;top:700px;width:940px;height:60px;border-radius:16px;background:rgba(244,255,249,.08)"><div id="pbar" style="height:60px;border-radius:16px;width:0;background:linear-gradient(90deg,#b8383c,var(--red))"></div></div>
 <div id="q_lab" class="abs center an" style="top:830px;font-size:92px">¿QUÉ PUEDE PASAR?</div>
 <div id="c1" class="abs card" style="left:70px;top:990px;width:940px;height:340px;border-color:var(--red)">
  <div class="lab" style="position:absolute;left:50px;top:40px;color:var(--red);font-size:40px">SI LAS ACTAS SUENAN DURAS</div>
  <div class="an" style="position:absolute;left:50px;top:130px;font-size:130px;color:var(--red)">PRESIÓN ▼</div></div>
 <div id="c2" class="abs card" style="left:70px;top:1370px;width:940px;height:340px;border-color:var(--mint)">
  <div class="lab" style="position:absolute;left:50px;top:40px;color:var(--mint);font-size:40px">SI SUENAN SUAVES</div>
  <div class="an" style="position:absolute;left:50px;top:130px;font-size:130px;color:var(--mint)">ALIVIO ▲</div></div>
 {src_line('FUENTE: CME FEDWATCH · BOLSA Y BITCOIN')}
</div>
'''
js=helpers+'const K='+json.dumps(K)+''';const T=K.END;
const W={};for(let i=0;i<6;i++)W["S"+i]=[i?K.T[i]-.1:0,i<5?K.T[i+1]+.15:K.END+1];
function vis(id,t,fi=.01,fo=.25){const [a,b]=W[id];const o=Math.min(seg(t,a,a+fi),1-seg(t,b-fo,b));$(id).style.opacity=o;return o}
(function(){let s="";for(let i=0;i<60;i++){const a=i/60*2*Math.PI,r1=i%5?335:350,r2=375;s+=`<line x1="${540+Math.sin(a)*r1}" y1="${400-Math.cos(a)*r1}" x2="${540+Math.sin(a)*r2}" y2="${400-Math.cos(a)*r2}" stroke="rgba(244,255,249,${i%5?.18:.5})" stroke-width="${i%5?3:6}"/>`}$("ticks").innerHTML=s})();
const R1=2*Math.PI*300;$("ring").style.strokeDasharray=R1;
function shake(t,amp){return [Math.sin(t*90)*amp,Math.cos(t*77)*amp]}
function slam(id,lt,delay){const l=lt-delay;const k=l<0?0:eb(seg(l,0,.35));const sh=shake(l,l>=0&&l<.4?(1-l/.4)*12:0);
 $(id).style.opacity=l<0?0:seg(l,0,.05);$(id).style.transform="translate("+sh[0]+"px,"+sh[1]+"px) scale("+(1.6-.6*k)+")"}
function pop(id,t,at,d=.4){const e=$(id),p=seg(t,at,at+d);e.style.opacity=seg(t,at,at+.15);e.style.transform="scale("+(.7+.3*eb(p))+")"}
function render(t){
 $("grid").style.transform="translateY("+((t*40)%120)+"px)";
 $("prog").style.width=(t/T*1080)+"px";
 $("brand").style.opacity=Math.min(seg(t,.1,.5),1-seg(t,K.T[5]-.2,K.T[5]));
 let f=0;K.T.slice(1,5).forEach(k=>{f=Math.max(f,.4*(1-seg(t,k,k+.18))*(t>=k?1:0))});f=Math.max(f,.6*(1-seg(t,K.T[5],K.T[5]+.25))*(t>=K.T[5]?1:0));
 $("flash").style.opacity=f;
 $("goldwash").style.opacity=(t>K.h[1]&&t<K.T[1])?seg(t,K.h[1],K.h[1]+.3)*(1-seg(t,K.T[1]-.3,K.T[1]))*(.6+.4*Math.sin(t*8)):0;
 let o=vis("S0",t);
 if(o>0){$("h_tag").style.opacity=seg(t,0,.15);["h1","h2","h3","h4"].forEach((h,i)=>slam(h,t,K.h[i]));$("h5").style.opacity=seg(t,K.h[3]+.3,K.h[3]+.6)}
 o=vis("S1",t,.25);
 if(o>0){const p=eio(seg(t,K.T[1],K.clock+.8));$("ring").style.strokeDashoffset=R1*(1-p);pop("s1_time",t,K.T[1]+.1);
  const s=seg(t,K.actas-1,K.actas-.4);$("sab").style.opacity=s;$("sab").style.transform="translateY("+(1-eb(s))*120+"px)"}
 o=vis("S2",t,.25);
 if(o>0){pop("r_old",t,K.T[2]+.2);pop("r_arr",t,K.rate-.4);pop("r_new",t,K.rate);
  $("v_lab").style.opacity=seg(t,K.vote-.3,K.vote);
  document.querySelectorAll(".vt").forEach((e,i)=>{const p=seg(t,K.vote+i*.06,K.vote+i*.06+.2);e.style.background=p>0?"var(--mint)":"transparent";e.style.color=p>0?"#04120c":"transparent";e.style.opacity=seg(t,K.T[2]+.6+i*.03,K.T[2]+.9+i*.03);e.style.transform="scale("+(1+.25*Math.sin(p*Math.PI))+")"});
  pop("v_num",t,K.vote+.8)}
 o=vis("S3",t,.25);
 if(o>0){document.querySelectorAll(".dt").forEach(e=>{const i=+e.dataset.i,at=K.dots+i*.11,p=seg(t,at,at+.3);e.setAttribute("r",30*eb(p));e.style.opacity=p>0?1:0});
  pop("d_big",t,K.hi-1.2);$("d_lab").style.opacity=seg(t,K.hi,K.hi+.3)}
 o=vis("S4",t,.25);
 if(o>0){pop("pnum",t,K.bar);$("pbar").style.width=(940*.83*eo(seg(t,K.bar,K.bar+1.2)))+"px";pop("q_lab",t,K.q);
  [["c1",K.hard,-300],["c2",K.soft,300]].forEach(([id,at,dx])=>{const p=seg(t,at,at+.5);$(id).style.opacity=seg(t,at,at+.2);$(id).style.transform="translateX("+(1-eb(p))*dx+"px)"})}
 o=vis("S5",t);
'''+s5js+'\n}\nrender(0);'
open('v.html','w').write(head+body+s5+'<div id="prog" class="abs"></div><div id="vig" class="abs"></div><div id="flash" class="abs"></div>\n</div>\n<script>\n'+js+'\n</script></body></html>')
json.dump(K,open('k.json','w'))
# audio
S=P+'/sonidos/'
ev=[('impact_1',K['h'][0],.5),('impact_2',K['h'][1],.65),('whoosh_1',T[1]-.1,.6),('whoosh_2',T[2]-.1,.6),('pop',K['vote']+.8,.5),('whoosh_1',T[3]-.1,.6),('impact_2',K['hi']-1.2,.4),('whoosh_2',T[4]-.1,.6),('impact_1',K['hard'],.4),('pop',K['soft'],.5),('bass_drop',T[5],.7)]
s5k=min(1,4.7/(END-T[5]));ev.append(('click',T[5]+3.7/s5k,.8))
inp=[];fl=[];lab=[];n=0
for f,at,vol in ev:
    ms=int(max(0,at)*1000);inp+=['-i',S+f+'.wav'];fl.append(f'[{n}:a]aformat=sample_rates=44100:channel_layouts=stereo,volume={vol*.55},adelay={ms}|{ms}[s{n}]');lab.append(f'[s{n}]');n+=1
for i in range(6):
    ms=int(v[i]*1000);inp+=['-i',f'vo/s{i}.mp3'];fl.append(f'[{n}:a]atempo={SP},aformat=sample_rates=44100:channel_layouts=stereo,volume=1.6,adelay={ms}|{ms}[s{n}]');lab.append(f'[s{n}]');n+=1
pad=f"aevalsrc='0.05*sin(2*PI*110*t)+0.04*sin(2*PI*164.81*t)+0.035*sin(2*PI*220*t)|0.05*sin(2*PI*110.4*t)+0.04*sin(2*PI*165.2*t)+0.035*sin(2*PI*219.6*t)':s=44100:d={END+0.2:.2f}"
fl.append(f'{pad},lowpass=f=900,afade=t=in:d=1.5,afade=t=out:st={END-2.5:.2f}:d=2.5,volume=0.55[bed]')
fl.append(''.join(lab)+f'[bed]amix=inputs={n+1}:normalize=0:duration=longest,alimiter=limit=0.9,atrim=0:{END:.3f},asetpts=N/SR/TB[a]')
subprocess.run(['ffmpeg','-y','-loglevel','error']+inp+['-filter_complex',';'.join(fl),'-map','[a]','audio.wav'],check=True)
