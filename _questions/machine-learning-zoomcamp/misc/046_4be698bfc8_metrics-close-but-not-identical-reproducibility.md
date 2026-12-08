---
id: 4be698bfc8
question: My baseline and augmented metrics are close to the reference values but
  not identical (e.g., 0.804 vs 0.808). Did I do something wrong?
sort_order: 46
---

Usually not. Even if you set `torch.manual_seed(42)` and enable `torch.use_deterministic_algorithms(True)`, floating-point results can still shift in the last digits depending on CPU model, BLAS backend, thread counts, and the specific PyTorch wheel build.

Large drift typically comes from one of these issues:

- Seeding at the wrong time: if you call `torch.manual_seed(...)` after creating the model or after creating the `DataLoader`, you’ll get different initial weights and/or different shuffle order. Seed first, then build the model and `DataLoader`.
- Using `num_workers > 0` in the `DataLoader`: this can change the effective batch order.
- Forgetting the `DataLoader` generator when shuffling: use something like `DataLoader(..., shuffle=True, generator=torch.Generator().manual_seed(SEED))`.
- Changing evaluation setup: e.g., augmenting the evaluation set, or rebuilding/retraining the model between “phases”.
- Aggregation differences: averaging per-batch values instead of computing over examples can change the final metric slightly.

The homework’s tolerance thresholds are meant to absorb small environment differences—so if your metric is within the stated bounds, it should be considered correct.