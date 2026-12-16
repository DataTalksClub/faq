---
id: 66c3aaa71f
question: "Homework 6 Q3: How should I compare RMSE across n_estimators?"
sort_order: 1
---

Compute validation RMSE for each `n_estimators` value in your cohort's grid. Use the same train and validation splits and keep the other model settings fixed. The first increase alone doesn't tell you what happens at later values.

For the [2026 assignment](https://github.com/DataTalksClub/machine-learning-zoomcamp/blob/main/cohorts/2026/homework/06-trees/homework.md#question-3), compare scores to three decimal places to choose the answer. If your ranking differs from a reference run, check that you used `DictVectorizer(sparse=True)`, the specified random seed and the exact splits. Keep full precision when investigating the difference. If a mismatch remains, share your vectorizer and split code, package versions and complete RMSE table so others can reproduce it.
