---
id: 8c9fc427e2
question: Why do two different customers sometimes get exactly the same churn probability
  from my Flask + XGBoost API (using `DictVectorizer`)?
sort_order: 33
---

Different customers can receive the same score when their encoded features send them to the same leaves in the boosted trees. To check for a deployment mistake, transform the two request bodies with the fitted `DictVectorizer` saved during training and compare the vectors. Also confirm that the API loads the model and vectorizer from the same training run.

If the encoded vectors are identical despite meaningful differences in the input, check feature names, data types, and unknown categories. If offline and API scores agree for each input but the two scores are equal, the equality alone is expected model behavior.

See [XGBoost prediction options](https://xgboost.readthedocs.io/en/stable/prediction.html) and the [scikit-learn DictVectorizer reference](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.DictVectorizer.html).
