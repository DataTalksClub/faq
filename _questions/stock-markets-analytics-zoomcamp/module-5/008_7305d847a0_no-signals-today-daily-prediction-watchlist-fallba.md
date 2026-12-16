---
id: 7305d847a0
question: When I run my daily prediction script on the most recent date (today), it
  always outputs “0 trades” / no signals. Why does this happen and how should I handle
  it in production?
sort_order: 8
---

First distinguish an empty scored set from an empty set of alerts. The latest date can't have a forward-return label yet. Exclude rows with missing targets when training. Build the scoring rows with the same feature definitions, using only information available by the prediction date. A missing target shouldn't remove a row from inference.

Check how many rows remain before and after the score threshold. Check for missing feature values. Confirm the model revision and timestamp for the scores. If there are scores but none meet the threshold, report that outcome separately from a missing-data or pipeline failure. Avoid filling all missing values with zero unless that was part of the fitted preprocessing used for the model.
