# cocomong

[CHIMERA](https://github.com/jamesondh/chimera-vocal-synth) 음성 합성기로 한글 노래를 부르게 하는 스크립트입니다.

## 설치

git, C 컴파일러, [Rust](https://rustup.rs)가 필요합니다.

```sh
./setup.sh
```

## 노래 부르기

```sh
./sing.sh songs/test.json female    # child, female, male → out/test.wav
```

노래 파일은 `{"bpm", "lyrics", "notes": [[MIDI 음높이, 박자], ...]}` 형식입니다.
한글 한 글자가 음 하나이고, `~`는 앞 글자를 끌고, 음높이 0은 쉼표입니다.

## 영상의 목소리 바꾸기

저작권 때문에 원본 영상, 결과물, 곡의 가사와 멜로디(`tools/make_song.py`)는 저장소에 없습니다.
`make_cocomong.sh`를 쓰려면 `cocomongopen.mp4`와, `songs/cocomong.json`을 만드는 `tools/make_song.py`를 직접 준비해야 합니다.

```sh
python3 -m venv .venv
.venv/bin/pip install torch librosa soundfile matplotlib einops julius lameenc pyyaml safetensors huggingface-hub tqdm
.venv/bin/pip install --no-deps demucs    # sphn은 쓰지 않음 (ARM에서 빌드 실패)
mkdir -p work
ffmpeg -i cocomongopen.mp4 -vn -ar 44100 -ac 2 work/mix.wav
.venv/bin/python tools/separate.py work/mix.wav work    # 보컬과 반주 분리
.venv/bin/python tools/analyze.py                       # 음높이와 박자
./make_cocomong.sh female                               # out/cocomong_female.mp4
```
