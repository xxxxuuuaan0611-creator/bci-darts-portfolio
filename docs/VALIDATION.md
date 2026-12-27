# Validation and limitations

## Original project results (team report, December 2026)

These are aggregate values from the submitted Group 1 report. They are reported as team outcomes and are not rerun on human data in this repository.

- **ECG:** During a 67-minute integrated session, the time from the R peak to the detector confirmation sample was 78 ms at the median and 81 ms at the 95th percentile (report §3.4, Table 6). It excludes front-end, USB, UDP-to-display and rendering delays; the end-to-end display latency was not measured.
- **EEG:** The deployed binary Relax/Focus model using 6 s windows achieved an average per-window LOSO accuracy of 0.750; 20 s Relax + 20 s Focus personal calibration increased it to 0.797 (report §3.2). The dataset comprised 21 participants. The classifier was developed by another teammate; it is not distributed here.
- **Individual contributions:** Team roles in report §6, Table 7, identify ECG detector development, co-development of hand detection, analog-front-end revision, planning and filming the demonstration, and report writing.

## Reproduced synthetic ECG evaluation (2026-12-27)

The original `tools/validate_synthetic.py` was run on the selected final-project source. It deterministically generates synthetic ECG with a fixed random seed, baseline drift and low-amplitude noise.

| Evaluation setting | Value |
| --- | --- |
| Synthetic cases | 24 |
| Sampling rates | 250, 500, 1,000 Hz |
| Heart rates | 45, 75, 120, 180 BPM |
| Polarity | Positive and inverted |
| Signal length / evaluation interval | 16 s / 2.25–15.75 s |
| R-peak matching tolerance | ±15 ms |
| Known R peaks / matched | 564 / 564 |
| False positives / missed peaks | 0 / 0 |
| Maximum localization error | 2.667 ms |
| Maximum detector delay | 82 ms |

Per-case results are in [synthetic_validation.csv](../results/synthetic_validation.csv). To create an independently regenerated table, run from `ecg_unity_bridge/`:

```bash
python3 -B tools/validate_synthetic.py --output /tmp/bci_synthetic_validation.csv
```

The script intentionally refuses to overwrite an existing CSV. The figure in the README is a separate visualization of a deterministic simulated segment using the same generator and detector, not recorded human data. Reproduce it from the repository root with `python3 -B tools/generate_synthetic_plot.py`.

## Software checks

- Full existing ECG suite: 61 tests discovered. 56 passed; 5 could not run successfully in the portfolio preparation environment because binding a local UDP socket was disallowed (PermissionError). This is an environment limitation, not evidence that the five tests passed.
- Offline suite: **56/56 passed** using the explicit runner that excludes the five socket-dependent tests. The original tests are retained unchanged.
- ECG synthetic generation and matching were successfully rerun.
- Hand tracking: **5/5 offline checks passed** for initialization, EMA, reset/clipping, margin endpoints and center mapping, using `python3 -B tools/check_hand_smoother.py` (NumPy required). No live camera or hand model inference was tested here.
- Arduino hardware, AD3, full Unity game, and real-time signal acquisition were not re-tested for this portfolio.

## Scope

These results are an engineering demonstration, not a diagnostic validation. Synthetic signals represent limited waveform conditions and cannot establish real-person sensitivity, specificity, robustness to movement artifacts or clinical efficacy. No private recordings are required to reproduce the synthetic result.
