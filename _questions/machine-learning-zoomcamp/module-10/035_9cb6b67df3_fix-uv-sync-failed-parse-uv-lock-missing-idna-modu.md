---
id: 9cb6b67df3
question: How do I fix `uv sync` failing with “Failed to parse `uv.lock`” (missing
  package like `idna`) in the Module 10 workshop `service/` folder?
sort_order: 35
---

If `uv sync` in `10-kubernetes/workshop/service/` fails with an error like `Failed to parse uv.lock` and says a dependency (e.g., `idna`) has no matching entry in the lockfile, your `uv.lock` is out of sync with `pyproject.toml`.

In `10-kubernetes/workshop/service/`, regenerate the lockfile from `pyproject.toml`:

```bash
cd 10-kubernetes/workshop/service
rm uv.lock
uv lock
```

Then run `uv sync` again.

If you build the Docker image, make sure you keep the regenerated `uv.lock` next to the Dockerfile, because the Dockerfile runs `uv sync --locked` (which expects a complete, consistent lockfile).