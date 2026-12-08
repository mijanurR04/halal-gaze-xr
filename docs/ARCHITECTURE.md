# Architecture

```text
Glasses camera / VR passthrough / webcam
        -> frame source adapter (Meta DAT, Android XR, Quest PCA, OpenCV)
        -> on-device detector (BlazeFace first; EgoBlur/person model later)
        -> tracker + box expansion + temporal smoothing
        -> cover renderer (pixelate / solid / opaque patch)
        -> save-share guard OR display overlay OR VR processed texture
```

Rules: frames in RAM only, no upload, no face embeddings, no recognition, no gender/age inference. Default cover every face/person. Optional mahram/family allowlist must be local, explicit, revocable, and never cloud-synced by default.

Latency budget: detector every frame or every 2nd frame, tracker between detections, cover last known box expanded when detection drops. If confidence falls, fail closed with larger cover or blank display patch. Safety: VR processed view can lag; show warning, passthrough escape gesture, never for driving.
