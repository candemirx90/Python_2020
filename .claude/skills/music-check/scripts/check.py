"""Rate and measure audio or video files. Usage: python check.py file [file ...]"""
import os
import re
import subprocess
import sys

# librosa's beat tracker can crash on some processors without this; it must be set before librosa loads
os.environ.setdefault("NUMBA_CPU_NAME", "generic")

import librosa
import numpy as np
import torch
from audiobox_aesthetics.infer import initialize_predictor

SR, PART = 48000, 10


def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, "<f4").reshape(-1, 2)


def loudness(path):
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
                         check=True, capture_output=True, text=True).stderr
    return [float(re.findall(p, log)[-1]) for p in (r"I:\s+(-?[\d.]+) LUFS", r"Peak:\s+(-?[\d.]+) dBFS")]


def main(paths):
    model = initialize_predictor()
    print(f"{'file':30} {'CE':>5} {'CU':>5} {'PC':>5} {'PQ':>5} {'LUFS':>6} {'peak':>5} {'BPM':>4}")
    for path in paths:
        x = load(path)
        last = max(0, len(x) / SR - PART)
        parts = [x[int(a * SR):int((a + PART) * SR)] for a in np.unique(np.linspace(last * .08, last * .92, 4))]
        scores = [model.forward([{"path": torch.tensor(p.T.copy()), "sample_rate": SR}])[0] for p in parts]
        bpm = np.atleast_1d(librosa.beat.beat_track(y=librosa.resample(x.mean(1), orig_sr=SR, target_sr=22050), sr=22050)[0])[0]
        lufs, peak = loudness(path)
        means = " ".join(f"{np.mean([s[k] for s in scores]):5.2f}" for k in ("CE", "CU", "PC", "PQ"))
        print(f"{path.split('/')[-1][:30]:30} {means} {lufs:6.1f} {peak:5.1f} {bpm:4.0f}", flush=True)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1:])
