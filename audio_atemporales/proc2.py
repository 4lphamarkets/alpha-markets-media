import json,sys,subprocess,re
texts=json.load(open('/tmp/audio_texts.json'))
d=json.load(open(sys.argv[1]))
norm=lambda s:re.sub(r'\s+',' ',s).strip()
bynorm={norm(v['text']):k for k,v in texts.items()}
for m in d['media']:
    n=bynorm.get(norm(m['prompt']))
    if not n: print('NO MATCH',m['prompt'][:40]); continue
    sub=json.dumps({'media':[m]})
    p=f'/tmp/h/aud/status{n}.json'; open(p,'w').write(sub)
    print(subprocess.run(['python3','/tmp/h/proc.py',n,p],capture_output=True,text=True).stdout.strip())
