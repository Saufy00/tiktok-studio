import re, json, sys, numpy as np
from pocketsphinx import Decoder
J = json.load(open('ep001/words.json')); phrases = J['phrases']; bounds = J['bounds']
raw = np.fromfile('ep001/vo16k.raw', dtype=np.int16)
SR = 16000
EXTRA = {"panopoulos":"P AE N AH P UH L AH S","hawaiian":"HH AH W AY AH N","chatham":"CH AE T AH M","ontario":"AA N T EH R IY OW","satellite":"S AE T AH L AY T","takeout":"T EY K AW T","trademarked":"T R EY D M AA R K T","pineapple":"P AY N AE P AH L","flavours":"F L EY V ER Z","cheesy":"CH IY Z IY","elias":"IH L AY AH S"}
NUM = {'1954,':'nineteen fifty four','1954':'nineteen fifty four'}
def norm(t):
    if t in NUM: return NUM[t].split()
    t = re.sub(r"[-–]", ' ', t.replace('…','').replace('...',''))
    return [w for w in (re.sub(r"[^a-z']", '', x.lower()) for x in t.split()) if w]
out = []; report = []
for p, (a, b) in zip(phrases, bounds):
    toks = [w for w in p if w != '~']
    if not toks: continue
    words = []; owner = []
    for ti, t in enumerate(toks):
        for w in norm(t): words.append(w); owner.append(ti)
    pad = 0.05
    seg = raw[int(max(0,a-pad)*SR): int((b+pad)*SR)]
    d = Decoder(samprate=16000)
    for w,ph in EXTRA.items():
        if d.lookup_word(w) is None: d.add_word(w, ph, True)
    for w in set(words):
        if d.lookup_word(w) is None: d.add_word(w, "AH", True)
    d.set_align_text(' '.join(words))
    d.start_utt(); d.process_raw(seg.tobytes(), full_utt=True); d.end_utt()
    sg = d.seg()
    if sg is None:
        report.append(('FAIL', round(a,2), ' '.join(toks)[:40])); continue
    segs = [s for s in sg if not s.word.startswith('<') and not s.word.startswith('[')]
    if len(segs) != len(words):
        report.append(('LEN', a, len(segs), len(words))); continue
    t0 = max(0, a - pad)
    ts = {}
    for s, ti in zip(segs, owner):
        st = t0 + s.start_frame/100.0; en = t0 + (s.end_frame+1)/100.0
        if ti in ts: ts[ti] = (ts[ti][0], en)
        else: ts[ti] = (st, en)
    for ti, t in enumerate(toks):
        out.append({'w': t, 's': round(ts[ti][0],2), 'e': round(ts[ti][1],2)})
json.dump({'words': out}, open('ep001/words_ps.json','w'), indent=0)
print(len(out), 'words', report)
