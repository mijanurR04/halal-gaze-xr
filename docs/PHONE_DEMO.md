# Phone camera showcase

Live demo: https://mijanurr04.github.io/halal-gaze-xr/

## How to open it on your phone
1. Open the link above in Chrome (Android) or Safari (iPhone). Camera only works on HTTPS, which GitHub Pages provides.
2. Tap **Start camera** and allow camera permission.
3. Point the back camera at a face (or tap **Use front camera** for selfie view). Detected faces are pixelated in real time.
4. Choose Pixelate / Solid / Blur and cover size. Tap **Stop** to turn the camera off.

First load downloads the MediaPipe runtime + BlazeFace model (Apache-2.0) from CDN. After that, detection runs on-device: frames are never uploaded, recorded, or identified. All faces are covered equally — there is no gender, age, or identity inference, by design.

## Enable GitHub Pages (repo owner, one time)
Settings → Pages → Build and deployment → Source: **Deploy from a branch** → Branch: `main`, folder: `/docs` → Save. The demo then serves at the link above within a minute or two.

## Limits
- Short-range model: best within ~2 m; side/covered/far faces can be missed. A help for lowering the gaze, not a guarantee.
- This is the phone-companion proof for the glasses/VR pipeline: same detector + cover step, different camera source.
