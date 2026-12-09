import numpy as np, librosa, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
z=np.load("work/pitch.npz"); m=librosa.hz_to_midi(z["f0"]); t=np.arange(len(m))*256/22050; r=z["rms"][:len(m)]
y,sr=librosa.load("work/vocals.wav",sr=22050)
S=librosa.power_to_db(librosa.feature.melspectrogram(y=y,sr=sr,hop_length=128,n_fft=1024,n_mels=80),ref=np.max)
w=[(28,35.3),(35.3,42.4),(56,64.5)]
f,ax=plt.subplots(6,1,figsize=(22,24))
for i,(a,b) in enumerate(w):
    p,q=ax[2*i],ax[2*i+1]
    p.plot(t,m,'.-'); p.plot(t,60+r/r.max()*10,'r',lw=.8); p.set_ylim(60,78); p.set_yticks(range(60,79))
    q.imshow(S,origin="lower",aspect="auto",extent=[0,S.shape[1]*128/sr,0,80],vmin=-60)
    for x in (p,q):
        x.set_xlim(a,b); g=np.arange(0,240); gt=14.09+g*.2206; k=(gt>=a)&(gt<=b)
        x.set_xticks(gt[k],g[k]); x.grid(alpha=.5)
plt.tight_layout(); plt.savefig("work/plot.png",dpi=70)
