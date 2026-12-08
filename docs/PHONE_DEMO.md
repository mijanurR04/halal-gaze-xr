# Halal Blur XR — phone camera showcase

Live demo: https://mijanurr04.github.io/halal-gaze-xr/

## How to open it on your phone
1. Open the link above in Chrome (Android) or Safari (iPhone). Camera only works on HTTPS, which GitHub Pages provides.
2. Tap **Start camera** and allow camera permission.
3. Point the back camera at a face (or tap **Use front camera** for selfie view). Detected faces are covered in real time with a smooth 3D-style oval blur that tracks only the face; the rest of the scene stays clear.
4. Choose **All faces** (default), **Girls mode**, or **Boys mode**, then Pixelate / Solid / Blur and cover size. Tap **Stop** to turn the camera off.

Girls/Boys mode uses the open-source @vladmandic/face-api age/gender model (MIT, TensorFlow.js, on-device; loaded from CDN only when chosen). Girls mode covers estimated females aged 10+, Boys mode estimated males aged 10+, estimated under-10s are skipped, and a confidently-estimated opposite-gender adult is left uncovered. Accuracy limit: age can be off by years and gender guesses fail more with covered hair/face, side views, teens, or poor light — so uncertain/stale/missing estimates stay covered (fail-safe, see cover-decision.mjs), and a new face is covered until its first estimate.

First load downloads the MediaPipe runtime + BlazeFace model (Apache-2.0) from CDN. After that, detection runs on-device: frames are never uploaded, recorded, or identified. All-faces mode does no age/gender estimation; Girls/Boys mode estimates on-device only, never uploaded or stored. No identity inference ever.

## Enable GitHub Pages (repo owner, one time)
Settings → Pages → Build and deployment → Source: **Deploy from a branch** → Branch: `main`, folder: `/docs` → Save. The demo then serves at the link above within a minute or two.

## Limits
- Short-range model: best within ~2 m; side/covered/far faces can be missed. A help for lowering the gaze, not a guarantee.
- This is the phone-companion proof for the glasses/VR pipeline: same detector + cover step, different camera source.
