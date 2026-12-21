import numpy as np, scipy.signal as sg, scipy.io.wavfile as wf, sys
SR=44100; out=sys.argv[1]; rng=np.random.default_rng(7)
def t(d): return np.arange(int(SR*d))/SR
def env(x,a=0.005,r=0.2):
    n=len(x); e=np.ones(n); na=int(a*SR); e[:na]=np.linspace(0,1,na); e*=np.exp(-np.arange(n)/SR/r); return x*e
def bp(x,lo,hi): b,a=sg.butter(2,[lo/(SR/2),hi/(SR/2)],'band'); return sg.lfilter(b,a,x)
def lp(x,f): b,a=sg.butter(2,f/(SR/2)); return sg.lfilter(b,a,x)
def save(n,x): x=x/ (np.max(np.abs(x))+1e-9)*0.9; wf.write(f'{out}/{n}.wav',SR,(x*32767).astype(np.int16))
def saw(f,tt): return 2*((tt*f)%1)-1
# whoosh: noise through sweeping bandpass, swell
d=0.6; n=rng.standard_normal(int(SR*d)); y=np.zeros_like(n); seg=1024
for i in range(0,len(n),seg):
    f=300+3000*np.sin(np.pi*i/len(n)); y[i:i+seg]=bp(n[i:i+seg],max(100,f*0.6),f*1.4)
save('whoosh', y*np.sin(np.pi*t(d)/d)**2)
# pop
tt=t(0.12); save('pop', env(np.sin(2*np.pi*(900-5000*tt)*tt),0.001,0.03))
# stamp: thump + click
tt=t(0.45); save('stamp', env(np.sin(2*np.pi*(120*np.exp(-tt*8))*tt)*1.0+0.5*lp(rng.standard_normal(len(tt)),2500)*np.exp(-tt*40),0.001,0.15))
# boom (vine-boom style): deep pitched-down sine, saturated, long tail
tt=t(1.6); f=70*np.exp(-tt*1.2)+38; ph=2*np.pi*np.cumsum(f)/SR; save('boom', env(np.tanh(3*np.sin(ph))+0.3*np.tanh(2*np.sin(2*ph)),0.002,0.55))
# ding
tt=t(1.2); save('ding', env(np.sin(2*np.pi*1320*tt)+0.5*np.sin(2*np.pi*2640*tt)+0.25*np.sin(2*np.pi*3960*tt),0.001,0.35))
# ship horn
tt=t(1.4); x=lp(saw(98,tt)+saw(147,tt)*0.7,900); e=np.minimum(1,tt/0.08)*np.minimum(1,(1.4-tt)/0.25); save('horn', x*e)
# ka-ching: rattle then bells
r=bp(rng.standard_normal(int(SR*0.15)),2000,8000)*np.exp(-np.arange(int(SR*0.15))/SR*20)
tt=t(0.9); b=env(np.sin(2*np.pi*2093*tt)+np.sin(2*np.pi*2637*tt)+0.5*np.sin(2*np.pi*3136*tt),0.001,0.3)
save('kaching', np.concatenate([r, b]))
# record scratch: noise, pitch wobble
tt=t(0.5); f=600+500*np.sin(2*np.pi*7*tt); ph=2*np.pi*np.cumsum(f)/SR
save('scratch', bp(rng.standard_normal(len(tt)),300,3000)*(0.5+0.5*np.sin(ph))*np.sin(np.pi*tt/0.5))
# sad trombone: 4 descending notes with vibrato
notes=[(311,0.35),(294,0.35),(277,0.35),(262,1.1)]; seq=[]
for i,(f0,d) in enumerate(notes):
    tt=t(d); vib=1+(0.02*np.sin(2*np.pi*6*tt) if i==3 else 0); ph=2*np.pi*np.cumsum(f0*vib)/SR
    x=lp(2*((ph/(2*np.pi))%1)-1,1400); e=np.minimum(1,tt/0.03)*np.minimum(1,(d-tt)/0.06); seq.append(x*e)
save('trombone', np.concatenate(seq))
# dun dun dunnn
seq=[]
for f0,d in [(196,0.25),(196,0.25),(185,1.3)]:
    tt=t(d); x=lp(saw(f0,tt)+saw(f0*1.5,tt)*0.5+saw(f0/2,tt)*0.6,1600); e=np.minimum(1,tt/0.02)*np.minimum(1,(d-tt)/0.08); seq.append(x*e); seq.append(np.zeros(int(SR*0.05)))
save('dundun', np.concatenate(seq))
# buzzer (wrong)
tt=t(0.5); save('buzzer', lp(np.sign(np.sin(2*np.pi*110*tt))+np.sign(np.sin(2*np.pi*116*tt)),2500)*np.minimum(1,(0.5-tt)/0.05))
# rimshot: ba (tom) dum (tom) tss (cymbal)
def drum(f,d): tt=t(d); return env(np.sin(2*np.pi*f*np.exp(-tt*6)*tt)+0.4*bp(rng.standard_normal(len(tt)),1500,6000),0.001,0.07)
tss=bp(rng.standard_normal(int(SR*1.0)),5000,15000)*np.exp(-np.arange(int(SR*1.0))/SR*3.5)
save('rimshot', np.concatenate([drum(220,0.18), drum(160,0.22), drum(300,0.02)*0+np.zeros(int(SR*0.02)), tss+np.pad(drum(250,0.12),(0,len(tss)-int(SR*0.12)))]))
# giggle-free "sparkle" for reveal
tt=t(0.7); save('sparkle', sum(env(np.sin(2*np.pi*f*tt),0.001,0.12)*np.roll(np.ones_like(tt),int(i*0.06*SR))*(tt>i*0.06) for i,f in enumerate([1568,2093,2637,3136,4186])))
print('ok')
