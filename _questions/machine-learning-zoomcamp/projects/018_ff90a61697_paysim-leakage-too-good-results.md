---
id: ff90a61697
question: My model gets extremely high PR-AUC/accuracy on the PaySim synthetic fraud
  dataset—am I hitting a dataset-specific leakage trap?
sort_order: 18
---

Audit the prediction timeline before trusting the score. If your model is meant to flag a transfer before it executes, exclude fields that can only be observed afterward, including `newbalanceOrig` and `newbalanceDest`. Check features derived from those fields and workflow flags such as `isFlaggedFraud` against the data actually available when you plan to score.

Compare models with and without those fields on the same held-out split. A large drop is a useful diagnostic. A small drop doesn't rule out other leakage, such as using the label to choose features or allowing future data into training. Report the task, feature availability, split, and score for the version you could run at prediction time.

See [scikit-learn's guidance on data leakage](https://scikit-learn.org/stable/common_pitfalls.html#data-leakage) and the [PaySim simulator source](https://github.com/EdgarLopezPhD/PaySim).
