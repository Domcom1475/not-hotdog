# SeeFood 🌭

**The Shazam for food.** Point it at food and a real neural network, running entirely on your phone, renders one of exactly two verdicts:

> **Hotdog!** ✓  &nbsp;&nbsp;or&nbsp;&nbsp;  **Not hotdog** ✕

A working recreation of Jian-Yang's app from HBO's *Silicon Valley* (S4E4), vibe-coded with [Claude Code](https://claude.com/claude-code).

**Try it:** https://domcom1475.github.io/not-hotdog/

Open it on your phone, allow the camera, point it at your lunch. Add it to your home screen for the full app experience.

## How it actually works

There is no server and no API. The entire app is **one self-contained HTML file** with a genuine convolutional neural network embedded inside it:

- [MobileNet v1](https://github.com/tensorflow/tfjs-models) (0.25 width, 224px) — 1.9 MB of weights, base64-encoded straight into the page
- [TensorFlow.js](https://www.tensorflow.org/js) inlined alongside it, running inference on your device's GPU
- `hotdog, hot dog, red hot` happens to be **class 934** of the 1,000 categories every ImageNet model knows — so the network sincerely understands hotdogs; everything else earns the red banner
- Verdict rule: hotdog if it's the top prediction, or if p(hotdog) ≥ 0.10. The occasional confident misfire on a bratwurst is considered canon.

The camera opens as a live viewfinder (`getUserMedia`), falling back to your photo picker where cameras are restricted. The ding and the buzzer are synthesized with WebAudio — no audio files.

## Privacy

There is nothing to disclose, by construction:

- **No photo ever leaves your device.** Classification happens in your browser's memory; the page makes zero network requests after it loads.
- No analytics, no cookies, no accounts, no storage of any kind.
- This is verifiable: the deployed page is this repo's `index.html`, and it's all right there.

## Building

```
python3 build.py
```

`build.py` fuses `app.template.html` with `assets/` (TensorFlow.js + model weights) into the final self-contained `index.html`. That's the whole pipeline.

## Legal

This is a **fan parody** of the fictional "SeeFood" app from HBO's *Silicon Valley*. It is non-commercial, and is not affiliated with, endorsed by, or connected to HBO, Warner Bros. Discovery, or the makers of the show. No assets from the show are used.

- Code in this repo: [MIT](LICENSE) © Dominic Biscoglia
- TensorFlow.js and the MobileNet weights are © Google LLC, Apache License 2.0 — see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)

*Octopus is not hotdog.*
