#!/usr/bin/env bash
# ./make_cocomong.sh [child|female|male] [vocal gain dB]  ->  out/cocomong_<voice>.{wav,mp4}
# Edit the notes in tools/make_song.py. Needs work/ (tools/separate.py).
set -euo pipefail
cd "$(dirname "$0")"
v="${1:-child}"; g="${2:-0}"
python3 tools/make_song.py
./sing.sh songs/cocomong.json "$v"
mv out/cocomong.wav "out/cocomong_$v.wav"
rms() { ffmpeg -hide_banner -ss 14 -t 50 -i "$1" -af volumedetect -f null - 2>&1 | sed -n 's/.*mean_volume: \(.*\) dB/\1/p'; }
gain=$(python3 -c "import sys; print(float(sys.argv[1])-float(sys.argv[2])+float(sys.argv[3]))" "$(rms work/vocals.wav)" "$(rms "out/cocomong_$v.wav")" "$g")
# original vocal level; the untouched mix plays until the singing starts
ffmpeg -v error -y -i cocomongopen.mp4 -i work/backing.wav -i "out/cocomong_$v.wav" -i work/vocals.wav -filter_complex "
[2:a]aresample=44100,aformat=channel_layouts=stereo,volume=${gain}dB,highpass=f=120,aecho=1:1:35|70:0.18|0.1[s];
[3:a]atrim=0:13.8,afade=t=out:st=13.6:d=0.2[i];
[1:a][s][i]amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.95:level=0[a]" \
 -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k "out/cocomong_$v.mp4"
echo "out/cocomong_$v.mp4 (vocal gain ${gain} dB)"
