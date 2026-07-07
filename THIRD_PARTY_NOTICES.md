# Third-party notices

This project redistributes the following components, inlined into the built
`index.html` / `seefood.html` (and vendored under `assets/`). Both are
licensed under the Apache License, Version 2.0:
https://www.apache.org/licenses/LICENSE-2.0

## TensorFlow.js

- `assets/tf.min.js` (@tensorflow/tfjs 4.22.0), inlined into the built page
  with its original `@license` header intact
- Copyright 2024 Google LLC. All Rights Reserved.
- Licensed under the Apache License, Version 2.0
- Source: https://github.com/tensorflow/tfjs

## MobileNet v1 model weights (0.25 width, 224px, ImageNet)

- `assets/model.json` + `assets/weights/*`, base64-inlined into the built page
- Copyright Google LLC
- Licensed under the Apache License, Version 2.0
- Source: https://github.com/tensorflow/models/blob/master/research/slim/nets/mobilenet_v1.md
  (TensorFlow.js conversion distributed via https://storage.googleapis.com/tfjs-models/)

Modifications: none to the code or weights themselves. The weight shards are
concatenated and base64-encoded verbatim for inlining; the ImageNet class
vocabulary is reduced to the single class index this application requires
(934: "hotdog, hot dog, red hot").
