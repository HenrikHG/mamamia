# Lesson audio

`make_audio.py <lesson numbers>` builds one MP3 per lesson: original word recording (twice), English meaning, example sentence in Chinese, English translation.

Needs: `pip install sherpa-onnx soundfile librosa`, ffmpeg, the Kokoro model from
https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/kokoro-multi-lang-v1_0.tar.bz2 (unpacked next to the scripts),
and the original word recordings (not in this public repo).
