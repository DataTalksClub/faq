---
id: c86f51d120
question: In 2026 Homework 8, how should I average evaluation loss and accuracy when
  the last batch has fewer images?
sort_order: 34
---

Average over examples, not batches.

In PyTorch, with the default `reduction="mean"`, `BCEWithLogitsLoss` returns the mean loss over the batch. If the last batch is smaller, an unweighted mean of batch losses would overweight that last batch.

Compute each batch's loss mean, multiply by the number of examples in the batch, sum across batches, then divide by the total number of examples. For accuracy, sum the number of correct predictions across all batches and divide by the total number of examples.

Example:

```python
total_loss = 0.0
correct = 0
total = 0
model.eval()
with torch.no_grad():
    for images, labels in evaluation_loader:
        images = images.to(device)
        targets = labels.to(device).float().view(-1, 1)
        logits = model(images)

        # BCEWithLogitsLoss(reduction="mean") gives a batch mean
        loss = criterion(logits, targets)
        batch_size = targets.size(0)

        total_loss += loss.item() * batch_size
        correct += ((torch.sigmoid(logits) >= 0.5) == targets.bool()).sum().item()
        total += batch_size

evaluation_loss = total_loss / total
evaluation_accuracy = correct / total
```

If you use `reduction="sum"` instead, don't multiply the loss by `batch_size` again (because it's already a sum over the batch).
