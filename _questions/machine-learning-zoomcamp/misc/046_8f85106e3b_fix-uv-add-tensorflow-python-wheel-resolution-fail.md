---
id: 8f85106e3b
question: How do I fix `uv add tensorflow` failing with "No solution found... all
  versions of tensorflow have no wheels with a matching Python version tag"?
sort_order: 46
---

Check both the project's `requires-python` and the Python versions for which the TensorFlow release publishes a wheel. uv resolves for the full range the project declares. A Python version outside TensorFlow's supported range can make the lock fail even when your current interpreter is supported.

If this is your own project and you intend to support only Python 3.12, set `requires-python = ">=3.12,<3.13"` in `pyproject.toml`, then run `uv python pin 3.12` and `uv add tensorflow`. Choose the Python version specified by the course if you're in a course folder with a course setup.

See [TensorFlow's install requirements](https://www.tensorflow.org/install/pip) and [uv's resolution rules](https://docs.astral.sh/uv/concepts/resolution/).
