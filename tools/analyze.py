import librosa, numpy as np, json
y, sr = librosa.load("work/vocals.wav", sr=22050, mono=True)
b, _ = librosa.load("work/backing.wav", sr=22050, mono=True)
hop = 256
f0, vf, vp = librosa.pyin(y, fmin=110, fmax=1000, sr=sr, frame_length=2048, hop_length=hop)
rms = librosa.feature.rms(y=y, frame_length=1024, hop_length=hop)[0]
np.savez("work/pitch.npz", f0=f0, vp=vp, rms=rms, hop=hop, sr=sr)
tempo, beats = librosa.beat.beat_track(y=b, sr=sr, units="time")
print("tempo", tempo, "beats", np.round(beats, 2).tolist())
d = np.diff(beats); print("median beat", np.median(d))
on = librosa.onset.onset_detect(y=y, sr=sr, hop_length=hop, units="time", backtrack=False)
print("onsets", np.round(on, 2).tolist())
m = librosa.hz_to_midi(f0); t = np.arange(len(m)) * hop / sr
print("tuning offset", librosa.pitch_tuning(f0[~np.isnan(f0)]))
# coarse: median pitch every 0.1 s
for s in range(0, int(t[-1]) + 1):
    row = []
    for k in range(10):
        q = (t >= s + k/10) & (t < s + (k+1)/10)
        v = m[q]; v = v[~np.isnan(v)]
        row.append("%5.1f" % np.median(v) if len(v) > q.sum()/2 and rms[:len(t)][q].mean() > .01 else "  .  ")
    print("%2d " % s, " ".join(row))
