---
id: b510a45647
question: When training an image classification model, why should random data augmentations
  only be applied to training images (and not evaluation images)?
sort_order: 32
---

Use random crops, rotations, or flips on training images and keep the standard evaluation transform deterministic. A random transform during validation changes the examples the model sees, making metrics harder to compare across runs.

Apply the fixed resize, crop, and normalization required by the model in validation. If you measure robustness to random transforms or use test-time augmentation, report that as a separate evaluation with its procedure documented.
