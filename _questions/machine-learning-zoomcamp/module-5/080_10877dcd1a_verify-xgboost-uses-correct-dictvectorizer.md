---
id: 10877dcd1a
question: How can I verify that my deployed XGBoost model is using the correct saved
  `DictVectorizer`?
sort_order: 80
---

Save the fitted DictVectorizer with the model. Record the version of both artifacts. In the serving process, load the saved vectorizer from the same training run. Compare its feature names and order against the saved training schema. Matching only the number of columns can hide a feature mismatch.

Pass one reference input through training-time preprocessing and through the service. Compare the encoded features before comparing scores. If the encoded features differ, verify the vectorizer revision and the incoming JSON's keys and types. If the features match but the score changes, verify the model revision and serving dependencies.
