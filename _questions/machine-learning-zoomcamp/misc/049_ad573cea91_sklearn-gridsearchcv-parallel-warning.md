---
id: ad573cea91
question: "Why does GridSearchCV warn about sklearn.utils.parallel.delayed when I never call it?"
sort_order: 49
---

For the intermittent warning reported with nested `GridSearchCV` and `RandomForestClassifier` parallelism, keep parallelism on one level. Leave `n_jobs=-1` on the grid search and set `n_jobs=1` on the forest. This avoids starting a thread pool for every parallel estimator fit.

If your code calls `Parallel` and `delayed` directly, import both from `sklearn.utils.parallel` so worker configuration can propagate. The nested estimator case can occur even with correctly paired wrappers and is covered by [scikit-learn issue #35089](https://github.com/scikit-learn/scikit-learn/issues/35089). On affected Python 3.14 environments, setting `PYTHON_CONTEXT_AWARE_WARNINGS=1` before starting Python is another workaround to test. Prefer a release that fixes the underlying issue when one is available.

If it persists, record the full traceback and the package versions. Include the estimator and both `n_jobs` settings. See [scikit-learn's parallelism guide](https://scikit-learn.org/stable/computing/parallelism.html) and [Python's warnings documentation](https://docs.python.org/3/library/warnings.html).
