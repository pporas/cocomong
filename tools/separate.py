"""python tools/separate.py in.wav outdir : vocals.wav + backing.wav (44.1 kHz stereo), Demucs htdemucs"""
import sys, time, torch, soundfile as sf
from demucs.pretrained import get_model
from demucs.apply import apply_model
x, sr = sf.read(sys.argv[1], dtype="float32", always_2d=True)
assert sr == 44100 and x.shape[1] == 2
x = torch.from_numpy(x.T.copy())
m = get_model("htdemucs").eval()
ref = x.mean(0); mu, sd = ref.mean(), ref.std()
t = time.time()
with torch.no_grad():
    y = apply_model(m, ((x - mu) / sd)[None], split=True, overlap=0.25, shifts=0)[0] * sd + mu
v = y[m.sources.index("vocals")]
sf.write(sys.argv[2] + "/vocals.wav", v.T.numpy(), sr, subtype="FLOAT")
sf.write(sys.argv[2] + "/backing.wav", (x - v).T.numpy(), sr, subtype="FLOAT")
print("separated in %.0f s" % (time.time() - t))
