import json,subprocess,bisect
SP=1.1
m=json.load(open('vo/meta.json'));d=[m[str(i)]['dur'] / SP for i in range(6)]
def wt(i,txt,k=0):
    ws=[w for w in m[str(i)]['words'] if w['text'].strip('¿?.,')==txt];return ws[k]['start']/SP
v=[0]*6
v[0]=0.1; T1=v[0]+d[0]+0.15
v[1]=T1+0.12; T2=v[1]+d[1]+0.15
v[2]=T2+0.12; T3=v[2]+d[2]+0.15
v[3]=T3+0.12; T4=v[3]+d[3]+0.15
v[4]=T4+0.12; T5=v[4]+wt(4,'Qué')-0.05
v[5]=v[4]+d[4]+0.1; Tend=v[5]+d[5]+0.9
A=[(0,0),(v[0]+0.02,.15),(v[0]+wt(0,'noticia'),.7),(v[0]+wt(0,'importante'),1.25),(v[0]+wt(0,'semana')-0.45,1.8),(v[0]+wt(0,'Hoy'),2.3),
 (T1,3.0),(T1+.3,3.3),(v[1]+wt(1,'Sabías'),5.3),
 (T2,8.0),(T2+.3,8.3),(T2+4.0,10.1),(v[2]+wt(2,'PIB'),10.4),(T3-0.4,12.2),
 (T3,13.5),(T3+.3,13.8),(T3+2.4,15.5),(T3+3.0,17.2),(T3+5.0,18.5),
 (T4,19.0),(T4+.3,19.3),(v[4]+wt(4,'línea')-0.25,20.1),(T4+7.0,21.6),
 (T5,23.7),(T5+.3,24.0),(v[5]-0.1,25.3),(v[5]+wt(5,'Alfa')-0.1,26.3),(v[5]+d[5]-0.1,27.3),(Tend,28.4)]
ts=[a for a,b in A];us=[b for a,b in A]
for i in range(1,len(A)):
    assert ts[i]>ts[i-1] and us[i]>us[i-1],(i,A[i-1],A[i])
print('Tend',round(Tend,2),[round(x,2) for x in (T1,T2,T3,T4,T5)])
json.dump({'A':A,'Tend':Tend},open('anch.json','w'))
def u2t(u):
    i=bisect.bisect_left(us,u)
    if i<=0:return ts[0]
    if i>=len(us):return ts[-1]
    f=(u-us[i-1])/(us[i]-us[i-1]);return ts[i-1]+f*(ts[i]-ts[i-1])
# HTML
s=open('pce.html').read()
s=s.replace('function render(t){','function renderU(t){',1)
s=s.replace('const T=28.4;','const T=28.4;const ANCH='+json.dumps(A)+';function t2u(t){if(t<=ANCH[0][0])return ANCH[0][1];for(let i=1;i<ANCH.length;i++){if(t<=ANCH[i][0]){const f=(t-ANCH[i-1][0])/(ANCH[i][0]-ANCH[i-1][0]);return ANCH[i-1][1]+f*(ANCH[i][1]-ANCH[i-1][1])}}return ANCH[ANCH.length-1][1]}\nfunction render(t){renderU(t2u(t))}\n')
s=s.replace('render(0);\n</script>','render(0);\n</script>')
open('pce2.html','w').write(s)
# audio
S='/home/claude/alpha-markets-media/plantilla_alpha_markets/sonidos/'
ev=[('impact_1',0.15,.55),('impact_1',1.25,.55),('impact_2',1.80,.7),('whoosh_1',2.95,.6),('whoosh_in_1',5.25,.5),('whoosh_2',7.95,.6),('whoosh_in_2',8.4,.4),
('whoosh_1',13.45,.6),('pop',15.1,.6),('impact_2',18.5,.4),('whoosh_2',18.95,.6),('impact_2',19.45,.5),('impact_1',20.25,.45),('whoosh_1',23.6,.6),('bass_drop',23.7,.8),('impact_1',24.3,.4),('pop',25.55,.5),('pop',27.4,.7)]
K=0.55
inp=[];fl=[];lab=[];n=0
for f,u,vol in ev:
    t=u2t(u);ms=int(t*1000);inp+=['-i',S+f+'.wav']
    fl.append(f'[{n}:a]aformat=sample_rates=44100:channel_layouts=stereo,volume={vol*K},adelay={ms}|{ms}[s{n}]');lab.append(f'[s{n}]');n+=1
for i in range(6):
    inp+=['-i',f'vo/s{i}.mp3'];ms=int(v[i]*1000)
    fl.append(f'[{n}:a]atempo={SP},aformat=sample_rates=44100:channel_layouts=stereo,volume=1.6,adelay={ms}|{ms}[s{n}]');lab.append(f'[s{n}]');n+=1
pad=f"aevalsrc='0.05*sin(2*PI*110*t)+0.04*sin(2*PI*164.81*t)+0.035*sin(2*PI*220*t)+0.02*sin(2*PI*329.63*t)*(0.6+0.4*sin(2*PI*0.25*t))|0.05*sin(2*PI*110.4*t)+0.04*sin(2*PI*165.2*t)+0.035*sin(2*PI*219.6*t)+0.02*sin(2*PI*329.2*t)*(0.6+0.4*cos(2*PI*0.25*t))':s=44100:d={Tend+0.2:.2f}"
fl.append(f'{pad},lowpass=f=900,afade=t=in:d=1.5,afade=t=out:st={Tend-2.5:.2f}:d=2.5,volume=0.55[bed]')
fl.append(''.join(lab)+f'[bed]amix=inputs={n+1}:normalize=0:duration=longest,alimiter=limit=0.9,atrim=0:{Tend:.3f},asetpts=N/SR/TB[a]')
subprocess.run(['ffmpeg','-y','-loglevel','error']+inp+['-filter_complex',';'.join(fl),'-map','[a]','-c:a','pcm_s16le','audio2.wav'],check=True)
