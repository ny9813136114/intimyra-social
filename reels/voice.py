"""python voice.py <episode>: speaks the lines of episodes.py into build/<episode>/NN.wav (Kokoro, Apache 2.0)."""
import glob, os, sys
import numpy as np, onnxruntime as ort, soundfile as sf
from misaki import espeak
from phonemizer.backend.espeak.wrapper import EspeakWrapper as W
import episodes

SR = 24000
W.set_library(glob.glob("/usr/lib/*/libespeak-ng.so*")[0]); W.set_data_path(glob.glob("/usr/lib/*/espeak-ng-data")[0])
D = os.environ["KOKORO_DIR"]
TOK = {}
for l in open(D + "/tokens.txt", encoding="utf8"):
    a, b = l.rstrip("\n").rsplit(" ", 1); TOK[a or " "] = int(b)
VOICES = np.fromfile(D + "/voices.bin", dtype=np.float32).reshape(54, -1, 1, 256)
NET = ort.InferenceSession(D + "/model.onnx"); G2P = espeak.EspeakG2P(language="hi")


def speak(text, voice, speed, pitch):
    p = G2P(text); p = p[0] if isinstance(p, tuple) else p
    p = p.replace("nˈʌhĩ", "nəhˈiː̃")  # नहीं
    p = " ".join("ɡˈʌrb nɪɾˌoːdʰək" if "nɪɾ" in w and w[0] == "ɡ" else w for w in p.split(" "))  # गर्भनिरोधक
    ids = [TOK[c] for c in p if c in TOK]; n = [i.name for i in NET.get_inputs()]
    y = NET.run(None, {n[0]: np.array([[0, *ids, 0]], dtype=np.int64), n[1]: VOICES[voice][len(ids)], n[2]: np.array([speed / pitch], dtype=np.float32)})[0].ravel()
    y = np.interp(np.arange(0, len(y) - 1, pitch), np.arange(len(y)), y)
    a = np.where(abs(y) > .012)[0]; y = y[max(0, a[0] - 500):a[-1] + 1500]
    y = y / np.sqrt(np.mean(y[abs(y) > .02] ** 2)) * .14
    return np.tanh(y * 1.1) / 1.1


ep = sys.argv[1]; os.makedirs(f"build/{ep}", exist_ok=True)
for i, l in enumerate(episodes.E[ep]): sf.write(f"build/{ep}/{i:02d}.wav", speak(l[1], *episodes.V[l[0]]), SR)
