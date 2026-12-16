---
id: e036bf9518
question: Why does `loss = criterion(outputs, labels)` fail (or give dtype errors)
  when using a PyTorch training loop, and how should I convert labels for `BCEWithLogitsLoss`
  in Homework 8?
sort_order: 33
---

For binary classification, match the dimensions of floating-point labels to the raw logits to `BCEWithLogitsLoss`. If your model outputs `(batch, 1)` and the data loader returns `(batch,)`, convert and reshape the labels once to prevent accidental broadcasting in the accuracy calculation.

```python
logits = model(images)
targets = labels.to(device=logits.device, dtype=logits.dtype).view(-1, 1)
loss = criterion(logits, targets)
correct = ((logits >= 0) == targets.bool()).sum().item()
```

This assumes one output per image. Keep the logits raw for the loss. A logit of zero is a probability of 0.5 after sigmoid. See [PyTorch's BCEWithLogitsLoss documentation](https://docs.pytorch.org/docs/stable/generated/torch.nn.BCEWithLogitsLoss.html).
