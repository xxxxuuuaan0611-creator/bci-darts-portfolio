# BCI Darts — Real-time multimodal physiological interaction

**Research engineering portfolio · Xuan-Lun Hu**  
National Taiwan University · Biomedical Engineering Lab · Fall 2026

[Watch the original project demonstration (7:57)](https://www.youtube.com/watch?v=MkF1NhET330)

BCI Darts is a four-member team's Unity-based interactive system that uses real-time EEG, ECG and hand tracking as complementary control channels. This portfolio contains a focused, data-free extract of the engineering work relevant to my contributions: heartbeat detection and hand tracking. The full game, participant data and EEG training artifacts are deliberately not distributed here.

**Related portfolio:** [Biomedical Signal Acquisition and EEG Analysis](https://github.com/xxxxuuuaan0611-creator/biomedical-signal-acquisition-and-eeg-analysis) covers the preceding course experiments (ECG/EMG analog front ends, signal acquisition, EEG spectral analysis and offline classification).

## My contributions

- Developed the Python ECG detection program, including causal QRS enhancement, adaptive thresholds, peak confirmation and real-time heartbeat event transmission.
- Revised the analog front-end and integrated ECG acquisition through Arduino with the game interaction.
- Co-developed webcam index-finger tracking and pointer control with OpenCV and MediaPipe.
- Planned and filmed the project demonstration and co-wrote the report.

The EEG classifier and the full Unity game were collaborative team outcomes; I do not claim sole authorship of those components.

## System architecture

```mermaid
flowchart LR
    A["ECG front-end / Arduino"] --> B["Causal QRS detection"]
    C["Webcam"] --> D["Index fingertip + EMA"]
    E["Single-channel EEG"] --> F["Focus estimate + blink events"]
    B -->|"beat"| G["Local UDP"]
    D -->|"gaze x y"| G
    F -->|"focus / blink"| G
    G --> H["Unity darts interaction"]
    H --> I["Heartbeat jolt / aiming / throw / landing precision"]
```

Each signal has a role suited to its response time. Hand tracking moves the aim; deliberate blinks release the dart; the EEG Relax/Focus output changes landing precision; detected heartbeats perturb the aim. The ECG and hand bridges are included below; the EEG inference pipeline and full Unity game are shown for context only.

## ECG detector: technical approach

```mermaid
flowchart LR
    A["Sample index + voltage"] --> B["Baseline tracking"]
    B --> C["5 Hz high-pass / 25 Hz low-pass"]
    C --> D["15 ms envelope"]
    D --> E["Adaptive threshold"]
    E --> F["80 ms confirmation"]
    F --> G["R-peak position / RR / BPM"]
```

The detector uses a two-second warm-up, adaptive signal/noise estimates, a refractory interval and amplitude/SNR checks. Timing is calculated from sample indices rather than packet arrival times. The bridge handles missing samples and avoids replaying stale beat events.

## Evidence and results

| Evaluation | Result | Scope |
| --- | --- | --- |
| Integrated ECG session | **78 ms** median detection delay (81 ms 95th percentile) | 67-minute team session; R-peak to confirmation sample, not end-to-end display latency |
| Synthetic ECG rerun | **564/564** known R peaks matched; 0 false positives, 0 missed beats | 24 deterministic cases with a ±15 ms matching tolerance |
| Synthetic peak localization | **2.667 ms** maximum error | 250, 500 and 1,000 Hz across four heart rates and both polarities |
| EEG classification (team result) | **75.0% → 79.7%** with personal calibration | Per-window leave-one-subject-out accuracy; 21 participants, 6 s windows, 40 s calibration |

![A deterministic synthetic ECG segment with confirmed R-peak locations](results/synthetic_ecg.svg)

The synthetic results demonstrate reproducible software behavior on the specified generator, not clinical accuracy or generalization to real ECG. See [validation details](docs/VALIDATION.md).

## Reproduce the core ECG result

Python 3.10+ is sufficient for the synthetic detector test. No hardware, participant data, network access, Unity or third-party Python packages are needed.

```bash
cd ecg_unity_bridge
python3 -B tools/validate_synthetic.py
python3 -B tools/run_offline_tests.py
```

The original complete suite, including local UDP integration tests, can be run on a machine that allows loopback sockets:

```bash
python3 -B -m unittest discover -s tests -v
```

For optional local ECG bridge simulation, run `python3 tools/udp_monitor.py` in one terminal and `python3 run.py --source simulate --duration 10 --no-viewer` in another, both from `ecg_unity_bridge/`. This uses local UDP and no real ECG data. The portfolio's default configuration is simulation, with recording and the viewer disabled.

For the hand bridge, see [usage and dependencies](docs/HAND_TRACKING.md). The original camera mode is provided for review; the vendor model binary is not embedded.

## Repository contents

| Path | Description |
| --- | --- |
| [ecg_unity_bridge/ecg_bridge/](ecg_unity_bridge/ecg_bridge/) | Original ECG acquisition, detector, streaming bridge and viewer source |
| [ecg_unity_bridge/arduino/](ecg_unity_bridge/arduino/) | Original Arduino sampling firmware |
| [ecg_unity_bridge/tests/](ecg_unity_bridge/tests/) | Original software tests with synthetic or mocked inputs |
| [ecg_unity_bridge/unity/](ecg_unity_bridge/unity/) | Standalone C# reception and heartbeat impulse examples, not the full game |
| [hand_unity_bridge/](hand_unity_bridge/) | Original co-developed hand-tracking bridge |
| [results/](results/) | Newly generated synthetic validation table and figure |
| [docs/](docs/) | Engineering notes, scope and validation limitations |

Selected original source files are preserved; the portfolio-specific configuration, tests runner, generated results and documentation are additions. No original course participant dataset, session logs, saved player calibrations, model weights, game media, or full report are included.

**Use and safety:** educational engineering demonstration only; not a medical device. Reproduce using synthetic signals. Any human-connected acquisition requires independently verified electrical safety and appropriate supervision.

**Attribution:** BCI Darts was a collaborative Biomedical Engineering Lab final project, Group 1, Fall 2026. Original source is credited to the project team; this portfolio focuses on my documented contributions. No new open-source license is assigned to collaborative code.
