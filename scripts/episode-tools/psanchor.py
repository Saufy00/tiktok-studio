import re, json, numpy as np, difflib
from pocketsphinx import Decoder
raw=np.fromfile('ep001/vo16k.raw',dtype=np.int16); SR=16000
vals=list(map(float,open('ep001/sil.txt').read().split()))
gaps=[(vals[i],vals[i+1]) for i in range(0,len(vals)-1,2)]
TOTAL=len(raw)/SR
# speech runs between gaps (merge gaps < 0.25 to keep phrases whole)
runs=[];t=gaps[0][1] if gaps and gaps[0][0]<0.35 else 0.0
for g0,g1 in gaps:
    if g0>t+0.05: runs.append((t,g0))
    t=g1
if TOTAL-t>0.1: runs.append((t,TOTAL))
hyp=[]
for a,b in runs:
    # split long runs to <=5s windows with 0.3s overlap-free cut
    s=a
    while s<b-0.05:
        e=min(b,s+5.0)
        d=Decoder(samprate=16000)
        seg=raw[int(max(0,s-0.05)*SR):int((e+0.05)*SR)]
        d.start_utt(); d.process_raw(seg.tobytes(),full_utt=True); d.end_utt()
        sg=d.seg() or []
        for x in sg:
            w=re.sub(r'\(\d+\)','',x.word)
            if w.startswith('<') or w.startswith('['): continue
            hyp.append((w,round(max(0,s-0.05)+x.start_frame/100,2),round(max(0,s-0.05)+(x.end_frame+1)/100,2)))
        s=e
print('hyp',len(hyp)); print(' '.join(f'{w}@{a}' for w,a,b in hyp))
json.dump(hyp,open('ep001/hyp.json','w'))
