#!/usr/bin/env python3
"""Generate the README ECG plot using synthetic samples only (standard library)."""
from pathlib import Path
import random
import sys
import math

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ecg_unity_bridge"))
from ecg_bridge.detector import QRSDetector
from ecg_bridge.sources import synthetic_sample


def main():
    fs, bpm, start, end = 1000, 75, 2.25, 7.50
    rng = random.Random(5)
    d = QRSDetector(fs=fs)
    values, beats = [], []
    for i in range(int((end + 0.30) * fs)):
        v = synthetic_sample(i / fs, bpm=bpm, polarity=1, rng=rng)
        values.append(v)
        beat = d.step(i, v)
        if beat and start <= beat.sample_index / fs <= end:
            beats.append(beat.sample_index)

    W, H, L, R, T, B = 1000, 350, 83, 32, 87, 55
    plot_w, plot_h = W - L - R, H - T - B
    visible = values[round(start * fs):round(end * fs) + 1]
    ymin = math.floor(min(visible) * 5) / 5
    ymax = math.ceil(max(visible) * 5) / 5
    x = lambda t: L + (t - start) / (end - start) * plot_w
    y = lambda v: T + (ymax - v) / (ymax - ymin) * plot_h
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Simulated ECG with detected R peaks">',
         '<rect width="1000" height="350" rx="12" fill="#ffffff"/>',
         '<g font-family="Arial, Helvetica, sans-serif" fill="#24354a">',
         '<text x="28" y="32" font-size="21" font-weight="bold">Synthetic ECG — R-peak detection</text>',
         '<text x="28" y="56" font-size="13" fill="#52667a">75 BPM · 1,000 Hz · deterministic simulated signal · no human data</text>',
         '<line x1="696" y1="53" x2="724" y2="53" stroke="#1d637c" stroke-width="2"/>',
         '<text x="731" y="57" font-size="12">ECG</text>',
         '<circle cx="796" cy="53" r="4" fill="#c6512f"/>',
         '<text x="805" y="57" font-size="12">Detected R peak</text>']
    steps = round((ymax - ymin) * 5)
    for j in range(steps + 1):
        v = ymin + j * 0.2
        yy = y(v)
        s.append(f'<line x1="{L}" y1="{yy:.2f}" x2="{W-R}" y2="{yy:.2f}" stroke="#e1e7ed"/>')
        s.append(f'<text x="{L-12}" y="{yy+4:.2f}" font-size="12" text-anchor="end">{v:.1f}</text>')
    for k in range(3, 8):
        xx = x(k)
        s.append(f'<line x1="{xx:.2f}" y1="{T}" x2="{xx:.2f}" y2="{H-B}" stroke="#e1e7ed"/>')
        s.append(f'<text x="{xx:.2f}" y="{H-B+20}" font-size="12" text-anchor="middle">{k}</text>')
    s.extend([f'<line x1="{L}" y1="{H-B}" x2="{W-R}" y2="{H-B}" stroke="#8695a5"/>',
              f'<line x1="{L}" y1="{T}" x2="{L}" y2="{H-B}" stroke="#8695a5"/>',
              f'<text x="{L+plot_w/2:.1f}" y="{H-13}" font-size="13" text-anchor="middle">Time (s)</text>',
              f'<text transform="translate(21,{T+plot_h/2:.1f}) rotate(-90)" font-size="13" text-anchor="middle">Voltage (V)</text>'])
    pts = " ".join(f"{x(i/fs):.2f},{y(values[i]):.2f}" for i in range(round(start*fs), round(end*fs)+1, 2))
    s.append(f'<polyline points="{pts}" fill="none" stroke="#1d637c" stroke-width="1.6" stroke-linejoin="round"/>')
    for i in beats:
        xx, yy = x(i/fs), y(values[i])
        s.append(f'<circle cx="{xx:.2f}" cy="{yy:.2f}" r="4.5" fill="#c6512f" stroke="#fff" stroke-width="1.1"/>')
    s.append("</g></svg>")
    output = ROOT / "results" / "synthetic_ecg.svg"
    output.write_text("\n".join(s) + "\n", encoding="utf-8")
    print(f"Generated synthetic plot ({len(beats)} detected peaks in displayed interval).")


if __name__ == "__main__":
    main()
