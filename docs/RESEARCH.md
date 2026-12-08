# Research notes (8 Dec 2026)

## Porda AI, not Portal AI
- Muslim AI Browser says its haram blur is based on open-source Porda AI technology and runs on-device.
- Public desktop repo `hijam-git/Porda-AI` states AGPL-3.0. That means derivatives distributed over a network must offer source under AGPL terms. It is open source, but not MIT-style permissive.
- Caution: an app/extension binary being based on open-source technology does not prove every current app/extension component and model weight is published. Check each repo, release, model card, and LICENSE before reuse.
- HaramBlur browser extension is also AGPL-3.0.

## Detector choices
- MediaPipe / BlazeFace: Apache-2.0, on-device, mobile GPU oriented. Good phone/glasses companion default. Metrics/consent duties still apply.
- Meta EgoBlur: Apache-2.0 face and plate obfuscation from Project Aria. Strong privacy baseline, heavier than BlazeFace.
- InsightFace code MIT, but pretrained model/training data non-commercial research only. Do not ship those weights commercially without separate license.
- OpenCV Haar in this MVP: simple demo only, misses profile/occluded faces. Not a religious guarantee.

## Platform access
- Meta glasses: Wearables Device Access Toolkit lets a phone app receive camera stream/photos and send audio/display content. App runs on phone, not glasses. Public distribution has been partner/preview gated; verify current terms before release.
- Android XR glasses: projected phone apps and camera APIs are emerging; verify per-device camera permission, frame rate, and background rules.
- Quest VR: Passthrough Camera API on Quest 3/3S gives forward RGB frames for CV after permission. Displayed passthrough and raw camera are different. Camera data is sensitive user data; no surveillance or identification.
