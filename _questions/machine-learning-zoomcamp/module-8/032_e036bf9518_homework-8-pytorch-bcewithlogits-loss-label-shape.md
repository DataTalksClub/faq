---
id: e036bf9518
question: Why does `loss = criterion(outputs, labels)` fail (or give dtype errors)
  when using a PyTorch training loop, and how should I convert labels for `BCEWithLogitsLoss`
  in Homework 8?
sort_order: 32
---

This happens when the shapes/dtypes of `labels` don’t match what your criterion expects.

In the ML Zoomcamp PyTorch CNN homework, the Workshop often uses `CrossEntropyLoss`, which accepts integer (`int64`) class labels shaped like `(batch,)`. But Homework 8 commonly uses `BCEWithLogitsLoss`, which expects:
- `logits` shaped like `(batch, 1)` (or the same shape as `labels`)
- `labels` as floating point with the same shape as the logits

Common failure modes:
- Shape mismatch: you pass `labels` shaped `(batch,)` while your model outputs `(batch, 1)` → you get an error like “Target size ... must be the same as input size ...”.
- Dtype mismatch: you pass integer labels to `BCEWithLogitsLoss` expecting floats → you can see errors like “result type Float can't be cast ... Long”.
- Accuracy silently wrong: if you only fix the label shape for the loss call but not for the accuracy computation, comparisons can broadcast (e.g. `(batch, 1)` vs `(batch,)`), producing an incorrect “accuracy” without an obvious crash.

Fix: convert labels once (top of the loop) and use the same converted labels for both loss and accuracy.

Example:

```python
correct = 0
for images, labels in train_loader:
    labels = labels.float().unsqueeze(1)   # (batch,) int64 -> (batch, 1) float32

    optimizer.zero_grad()
    logits = model(images)                  # (batch, 1)
    loss = criterion(logits, labels)
    loss.backward()
    optimizer.step()

    correct += ((torch.sigmoid(logits) >= 0.5) == labels).sum().item()
```

Alternative (equivalent idea): keep labels as floats and match shapes by squeezing the model output:
- use `labels.float()` and either `logits = model(images).squeeze(1)` (and make criterion inputs/labels match), or use the `.unsqueeze(1)` approach consistently.

Why this works: `BCEWithLogitsLoss` requires floating targets with the same shape as the logits, unlike `CrossEntropyLoss` which works with integer class indices shaped `(batch,)`.