---
id: 9cb6b67df3
question: How do I fix `uv sync` failing with “Failed to parse `uv.lock`” (missing
  package like `idna`) in the Module 10 workshop `service/` folder?
sort_order: 35
---

Check that `uv.lock` and `pyproject.toml` both match the same revision of the Module 10 workshop's `service/` folder. This error can occur if you copied an incomplete lockfile or have an unresolved merge. If you have local changes, back them up before comparing with the course copy.

If the lockfile parses but is stale after an intentional dependency change, run `uv lock` and `uv sync` from the service folder. If the lockfile won't parse, recover its intact version first, or move the broken local copy aside before regenerating it from the correct `pyproject.toml`. Keep the resulting lockfile beside the Dockerfile when the image builds with `uv sync --locked`.

See [uv's lockfile documentation](https://docs.astral.sh/uv/concepts/projects/sync/).
