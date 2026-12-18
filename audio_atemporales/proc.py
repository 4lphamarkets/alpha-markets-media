import json,sys,subprocess,re
n=sys.argv[1]; f=sys.argv[2]
d=json.load(open(f)); m=d['media'][0]
raw=f'/tmp/h/aud/raw{n}.mp3'
subprocess.run(['curl','-sL','-m','90','-o',raw,m['url']],check=True)
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',raw],capture_output=True,text=True).stdout)
tempo=1.0
TARGET=38.3
if dur>TARGET: tempo=min(1.08,dur/TARGET)
out=f'/tmp/h/aud/v{n}.mp3'
if tempo>1.0001: subprocess.run(['ffmpeg','-y','-v','error','-i',raw,'-filter:a',f'atempo={tempo:.4f}','-b:a','192k',out],check=True)
else: subprocess.run(['cp',raw,out],check=True)
ws=[w for w in m['words'] if w.get('type')=='word']
segs=[];cur=None
for w in ws:
    if cur is None: cur={'a':w['start'],'b':w['end']}
    cur['b']=w['end']
    if re.search(r'[.?!]["»)]*$',w['text']) and not w['text'].endswith('...'):
        segs.append(cur);cur=None
if cur: segs.append(cur)
segs=[{'a':round(s['a']/tempo,3),'b':round(s['b']/tempo,3)} for s in segs]
json.dump(segs,open(f'/tmp/h/aud/t{n}.json','w'))
nd=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',out],capture_output=True,text=True).stdout)
print(n,'dur',round(dur,2),'tempo',round(tempo,3),'->',round(nd,2),'segs',len(segs),'credits',m.get('credits',''))
