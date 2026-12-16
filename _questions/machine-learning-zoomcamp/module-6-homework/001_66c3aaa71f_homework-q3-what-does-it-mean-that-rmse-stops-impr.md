---
id: 66c3aaa71f
question: "Homework 6 Q3: How should I compare RMSE across n_estimators?"
sort_order: 1
---

Compare mean RMSE across the full estimator grid in your cohort's instructions. Use the same train/validation splits and settings across the runs. The first increase alone doesn't tell you what happens at later values.

If your ranking differs from a reference run, check that you used the exact settings in the [2026 assignment](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2026/homework/06-trees/homework.md). Check the vectorizer setting, random seed and splits in particular. Keep the unrounded scores for comparison. If a mismatch remains, share your vectorizer and split code. Include the package versions and complete RMSE table so others can reproduce it.
