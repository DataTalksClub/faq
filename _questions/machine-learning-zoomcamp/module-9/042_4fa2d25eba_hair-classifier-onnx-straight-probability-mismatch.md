---
id: 4fa2d25eba
question: Verified `hair_classifier_v1.onnx` matches `asset_manifest.json`, but `straight_probability`
  differs—why can the answer change?
sort_order: 42
---

Even if the ONNX model file matches `asset_manifest.json`, the prediction depends on the exact input preprocessing and how you read the output from the graph. With the same model and image, these differences can change `straight_probability`:

- Resize: use `image.resize((200, 200), Image.Resampling.BILINEAR)` (NOT `NEAREST`).
- Color mode: convert to RGB with `.convert("RGB")` before turning it into an array.
- Scale/type: convert to `float32` and scale with `/ 255.0` (not float64).
- Normalise: apply `(x - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]` in that order.
- Layout: transpose to channels-first and add batch dim: `np.transpose(array, (2, 0, 1))[None, ...]` → `(1, 3, 200, 200)`.

A quick sanity check (cheaper than debugging probabilities) is to print the first normalised tensor value, e.g. `tensor[0, 0, 0, 0]`. For `sample.jpeg` it must be `-1.056` (for example, with raw R=62: `(62/255 − 0.485)/0.229 ≈ -1.05617`). If this number is wrong, the probability is meaningless regardless of how the image looks.

Two additional traps when reading the ONNX output:
- The output node name is `output`, and it may already include the sigmoid—do not apply sigmoid again.
- The model returns a single float; read it as `output.reshape(-1)[0]` rather than assuming a two-column array.