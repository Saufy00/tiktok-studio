"""Estimate word timings for a known script from silence gaps (no ASR available).
usage: align.py script.txt silences.txt out.json total_dur"""
import re, json, sys
script, sil_path, out, total = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
raw = open(script).read()
# phrases: split on [pause] and sentence punctuation / ellipsis
raw = raw.replace('…', '... ')
tokens = re.findall(r'\[[^\]]+\]|[^\s\[]+', raw)
NONVERBAL = {'giggles':2.5, 'gasp':1.0, 'laughs':3, 'sigh':1.5}
phrases, cur = [], []
def syl(w):
    if re.fullmatch(r'\d{4},?', w): return 5
    w = re.sub(r'[^a-z]', '', w.lower())
    if not w: return 0
    n = len(re.findall(r'[aeiouy]+', w))
    if w.endswith('e') and n > 1 and not w.endswith('le'): n -= 1
    return max(1, n)
for t in tokens:
    if t.startswith('['):
        tag = t[1:-1].lower()
        if tag == 'pause':
            if cur: phrases.append(cur); cur = []
        elif tag in NONVERBAL:
            if cur: phrases.append(cur); cur=[]
            phrases.append([{'w':None,'syl':NONVERBAL[tag]}])
        continue
    cur.append({'w':t, 'syl':syl(t)+ (0.6 if re.search(r'[,;:]$',t) else 0)})
    if re.search(r'[.?!]$|\.\.\.$', t):
        phrases.append(cur); cur = []
if cur: phrases.append(cur)
# silences
vals = list(map(float, open(sil_path).read().split()))
gaps = [(vals[i], vals[i+1]) for i in range(0, len(vals)-1, 2)]
speech_start = gaps[0][1] if gaps and gaps[0][0] < 0.35 else 0.0
gaps = [g for g in gaps if g[0] > speech_start + 0.05 and g[1] < total - 0.05]
speech_end = total
psyl = [sum(w['syl'] for w in p) for p in phrases]
gap_tot = sum(b-a for a,b in gaps)
k = (speech_end - speech_start - gap_tot) / sum(psyl)
n, m = len(phrases), len(gaps)
import functools
def span_speech(a, b):  # speech time between a and b
    s = b - a
    for g0,g1 in gaps:
        lo, hi = max(a,g0), min(b,g1)
        if hi > lo: s -= hi-lo
    return s
INF = 1e18
# dp[i][j]: phrases 0..i placed, phrase i ends at gap j (start of gap j); j==m means end
dp = [[INF]*(m+1) for _ in range(n)]
prv = [[-1]*(m+1) for _ in range(n)]
def cost(i, a, b):
    d = span_speech(a, b); e = k*psyl[i]
    return (d-e)**2 / max(e, 0.3)
ends = [g[0] for g in gaps] + [speech_end]
starts = [speech_start] + [g[1] for g in gaps]
for j in range(m+1):
    dp[0][j] = cost(0, speech_start, ends[j])
for i in range(1, n):
    for j in range(i, m+1):
        best = INF; bp = -1
        for jj in range(i-1, j):
            if dp[i-1][jj] >= INF: continue
            c = dp[i-1][jj] + cost(i, starts[jj+1], ends[j])
            if c < best: best, bp = c, jj
        dp[i][j], prv[i][j] = best, bp
j = m; bounds = []
for i in range(n-1, -1, -1):
    a = starts[prv[i][j]+1] if i > 0 else speech_start
    bounds.append((a, ends[j])); j = prv[i][j]
bounds.reverse()
words = []
for p, (a, b) in zip(phrases, bounds):
    # speech sub-intervals inside [a,b]
    ivs = []; t = a
    for g0,g1 in gaps:
        if g0 >= a and g1 <= b:
            ivs.append((t, g0)); t = g1
    ivs.append((t, b))
    tot = sum(y-x for x,y in ivs); ps = sum(w['syl'] for w in p)
    acc = 0
    def at(frac):
        r = frac*tot
        for x,y in ivs:
            if r <= y-x: return x + r
            r -= y-x
        return b
    for w in p:
        s = at(acc/ps); acc += w['syl']; e = at(acc/ps)
        if w['w']: words.append({'w': w['w'], 's': round(s,2), 'e': round(e,2)})
json.dump({'words': words, 'phrases': [[ (w['w'] or '~') for w in p] for p in phrases], 'bounds': bounds}, open(out,'w'), indent=1)
for p,(a,b) in zip(phrases,bounds): print(f"{a:6.2f}-{b:6.2f}", ' '.join(w['w'] or '<nv>' for w in p))
