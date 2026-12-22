import re, json, difflib
hyp=json.load(open('ep001/hyp.json'))
text=re.sub(r'\[[^\]]*\]',' ',open('ep001/script_plain_tags.txt').read().replace('…','... '))
toks=[t for t in text.split() if re.search(r'[A-Za-z0-9]',t)]
# expand 1954 -> one display token with 3 normalized words
S=[]  # (display idx, normword)
for i,t in enumerate(toks):
    n=['nineteen','fifty','four'] if t.startswith('1954') else [w for w in (re.sub(r"[^a-z']",'',x.lower()) for x in re.sub(r'[-–]',' ',t).split()) if w]
    for w in n: S.append((i,w))
H=[(w,a,b) for w,a,b in hyp]
def sim(a,b):
    if a==b: return 1.0
    return difflib.SequenceMatcher(None,a,b).ratio()
n,m=len(S),len(H); GAP=-0.35
dp=[[0]*(m+1) for _ in range(n+1)]; bt=[[0]*(m+1) for _ in range(n+1)]
for i in range(1,n+1): dp[i][0]=i*GAP; bt[i][0]=1
for j in range(1,m+1): dp[0][j]=j*GAP*0.3; bt[0][j]=2
for i in range(1,n+1):
    for j in range(1,m+1):
        s=sim(S[i-1][1],H[j-1][0]); sc=(s*2-0.9) if s>=0.5 else -1.0
        best=(dp[i-1][j-1]+sc,0)
        if dp[i-1][j]+GAP>best[0]: best=(dp[i-1][j]+GAP,1)
        if dp[i][j-1]+GAP*0.3>best[0]: best=(dp[i][j-1]+GAP*0.3,2)
        dp[i][j],bt[i][j]=best
i,j=n,m; match={}
while i>0 or j>0:
    k=bt[i][j]
    if i>0 and j>0 and k==0:
        if sim(S[i-1][1],H[j-1][0])>=0.5: match[i-1]=j-1
        i-=1;j-=1
    elif i>0 and (j==0 or k==1): i-=1
    else: j-=1
print('matched',len(match),'of',n)
# times for each S word
def syl(w): return max(1,len(re.findall(r'[aeiouy]+',w)))
st=[None]*n; en=[None]*n
for i,j in match.items(): st[i]=H[j][1]; en[i]=H[j][2]
# interpolate unmatched between anchors
i=0
while i<n:
    if st[i] is None:
        k=i
        while k<n and st[k] is None: k+=1
        t0=en[i-1] if i>0 and en[i-1] is not None else 0.0
        t1=st[k] if k<n else t0+ (k-i)*0.3
        tot=sum(syl(S[x][1]) for x in range(i,k)); acc=0
        for x in range(i,k):
            s0=syl(S[x][1]); st[x]=t0+(t1-t0)*acc/tot; acc+=s0; en[x]=t0+(t1-t0)*acc/tot
        i=k
    else: i+=1
words=[]
for ti,t in enumerate(toks):
    idx=[x for x in range(n) if S[x][0]==ti]
    words.append({'w':t,'s':round(st[idx[0]],2),'e':round(max(en[idx[-1]],st[idx[0]]+0.1),2)})
# enforce monotonic, clip ends
for a,b in zip(words,words[1:]):
    if b['s']<a['s']: b['s']=a['s']+0.02
    a['e']=min(a['e'],b['s']) if a['e']>b['s'] else a['e']
json.dump({'words':words},open('ep001/words_real.json','w'),indent=0)
um=[S[x][1] for x in range(n) if x not in match]
print('interpolated:',um)
print(' '.join(f"{w['w']}@{w['s']}" for w in words))
