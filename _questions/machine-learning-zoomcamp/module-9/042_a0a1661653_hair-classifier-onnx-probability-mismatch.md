---
id: a0a1661653
question: "Why does my ONNX hair classifier probability differ even when the model checksum matches?"
sort_order: 42
---

Check all assets in the [Homework 9 checksum manifest](https://github.com/DataTalksClub/machine-learning-zoomcamp/tree/main/cohorts/2026/homework/09-serverless), including the external ONNX data and reference image. Use the same `prepare_image` implementation locally and in the Lambda container. It uses bilinear resizing to 200 × 200, RGB, float32 normalization, and a channels-first batch.

Compare the first normalized red-channel value between local and container runs before comparing probabilities. The model's `output` node already supplies the straight-hair probability as a single number, so read that value directly. Check that the container uses the same model files, image bytes, and inference code as the local run.
