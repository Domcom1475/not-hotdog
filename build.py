#!/usr/bin/env python3
"""Fuse app.template.html + TensorFlow.js + MobileNet weights into one self-contained seefood.html."""
import base64
import json
import sys
from pathlib import Path

PROJECT = Path(__file__).parent
ASSETS = Path(sys.argv[1]) if len(sys.argv) > 1 else PROJECT / "assets"

template = (PROJECT / "app.template.html").read_text()
tfjs = (ASSETS / "tf.min.js").read_text()

model = json.loads((ASSETS / "model.json").read_text())
specs = []
blobs = []
for group in model["weightsManifest"]:
    assert len(group["paths"]) == 1
    specs.extend(group["weights"])
    blobs.append((ASSETS / "weights" / group["paths"][0]).read_bytes())
weights_b64 = base64.b64encode(b"".join(blobs)).decode("ascii")

html = (
    template
    .replace("__TFJS__", tfjs)
    .replace("__TOPO__", json.dumps(model["modelTopology"]))
    .replace("__SPECS__", json.dumps(specs))
    .replace("__W64__", weights_b64)
)
# seefood.html feeds the Claude Artifact deploy; index.html is what GitHub Pages serves
for name in ("seefood.html", "index.html"):
    out = PROJECT / name
    out.write_text(html)
    print(f"wrote {out} ({out.stat().st_size / 1e6:.1f} MB)")
