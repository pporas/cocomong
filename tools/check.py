import sys, librosa, numpy as np
z=np.load("work/pitch.npz"); a=librosa.hz_to_midi(z["f0"]); ra=z["rms"]
for f in sys.argv[1:]:
    y,sr=librosa.load(f,sr=22050); f0,_,_=librosa.pyin(y,fmin=110,fmax=1000,sr=sr,frame_length=2048,hop_length=256)
    b=librosa.hz_to_midi(f0); r=librosa.feature.rms(y=y,frame_length=1024,hop_length=256)[0]; n=min(len(a),len(b))
    best=[]
    for lag in range(-20,21):
        bb=np.roll(b,lag)[:n]; rr=np.roll(r,lag)[:n]; k=~np.isnan(a[:n])&~np.isnan(bb)&(ra[:n]>.02)&(rr>.02)
        d=np.abs(a[:n][k]-bb[k]); best.append(((d<.6).mean(),np.median(d),lag*256/22050*1000,k.sum()))
    print(f,"len %.1f"%(len(y)/sr),"lag0: within 0.6 st %.2f median %.2f"%best[20][:2],"| best %.2f at shift %.0f ms"%(max(best)[0],max(best)[2]))
