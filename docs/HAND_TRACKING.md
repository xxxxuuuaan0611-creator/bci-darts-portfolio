# Hand tracking bridge

The co-developed bridge uses MediaPipe Hand Landmarker landmark 8 (index fingertip). It maps normalized coordinates to the game aim, optionally remaps a border margin, clamps to the [0,1] interval, and applies exponential moving average smoothing (default alpha = 0.35). The original source sends local UTF-8 UDP messages:

- `gaze x y`: normalized pointer coordinates.
- `hand tracking`, `hand no_hand`, `hand no_camera`, `hand stopped`: device state.

The actual game used a webcam; the full Unity scene, camera images and original game assets are not included.

## Camera-free demonstration

The original bridge has a simulation mode which generates an animated mathematical trajectory rather than using a camera. It requires NumPy and local UDP:

```bash
cd hand_unity_bridge
python3 -m pip install numpy
python3 hand_bridge.py --simulate --duration 10
```

To run the small portfolio-specific offline check without a camera or sockets, from the repository root run:

```bash
python3 -B tools/check_hand_smoother.py
```

## Optional camera mode

The original `requirements.txt` lists OpenCV, MediaPipe and NumPy. The MediaPipe model is not included in the repository; camera mode uses a local model supplied with `--model` or the upstream MediaPipe model download implemented in the original source. Use camera mode only with the user's permission and an appropriate local setup. The portfolio does not include saved camera frames, participant images, or recording logs.

The camera and live landmark inference have not been retested during this portfolio extraction.
