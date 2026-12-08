# Halal Gaze XR

Open-source, on-device face/person covering prototype for smart glasses, phone companions, and VR passthrough. Built for Muslims who want help lowering the gaze and protecting privacy, without sending camera frames to a cloud server.

> Honest limit: ordinary see-through glasses cannot blur a real person standing in front of you. They can blur photos/video they capture, warn you, or draw a cover patch on a display model. VR headsets can replace passthrough with a processed camera view, so real-time covering is possible there, with latency and safety limits.

## Phone camera showcase (try it now)
Open on your phone: **https://mijanurr04.github.io/halal-gaze-xr/**
Tap **Start camera**, allow permission, and every detected face is covered in real time, on-device, with MediaPipe BlazeFace (Apache-2.0). No upload, no recording, no recognition, no gender/age inference. Source: [`docs/index.html`](docs/index.html). See [`docs/PHONE_DEMO.md`](docs/PHONE_DEMO.md).

## What works today (MVP)
- Pure core: expand a face/person box, pixelate or solid-cover it, fail closed.
- Webcam demo when OpenCV is installed: Haar face detection + cover every detected face.
- Image demo with manual boxes, no model download.
- Halal mode defaults: cover all faces, no face recognition, no identity/gender inference, no cloud upload, no music, no ads, no tracking.
- Tests on synthetic frames.

## Quick start
```bash
python3 -m unittest discover -s tests -v
python3 examples/manual_box_demo.py
pip install opencv-python
python3 examples/webcam_demo.py --mode pixelate
```
Press `q` to quit webcam demo.

## Planned targets
1. Phone companion first: Android/iOS camera + MediaPipe BlazeFace (Apache-2.0) or Meta EgoBlur (Apache-2.0), fully on-device.
2. Meta glasses: phone app receives camera stream through Meta Wearables Device Access Toolkit, covers faces before save/share; Display model can show a warning/cover patch.
3. Google/Android XR glasses: projected Android app + camera permission where platform allows; same on-device pipeline.
4. VR: Quest Passthrough Camera API frames -> detector -> blurred texture/overlay quads in passthrough. Never use for walking/driving until latency and fail-safe are proven.

See `docs/RESEARCH.md`, `docs/ARCHITECTURE.md`, `docs/ROADMAP.md`, `docs/PRIVACY_AND_HALAL.md`.

## License
MIT for this project's own code. Optional third-party models keep their own licenses. Porda AI desktop code is AGPL-3.0; do not copy it into this MIT repo unless the whole derivative work is relicensed under AGPL-3.0.
