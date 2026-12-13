---
id: 40712a9ace
question: 'Why does the “Clean up” cell fail in Jupyter with `FileNotFoundError: ...
  ''nebius''` even though `nebius` works in my terminal?'
sort_order: 6
---

Jupyter is started without the Nebius CLI install directory being on its `PATH` (for example, you opened the terminal/Jupyter in a different environment before installing Nebius).

1) Don’t restart the kernel yet. In a terminal, run `which nebius` to find the path.
2) Add a cell before the “Clean up” cell that appends that folder to `PATH`, then verify `nebius` is discoverable, for example (adjust the printed path if needed):

```python
import os, shutil
os.environ["PATH"] += os.pathsep + os.path.expanduser("~/.nebius/bin")
print(shutil.which("nebius"))  # should print a path, not None
```
3) Run “Clean up” again.
4) In a terminal, confirm there are no running jobs:

```bash
nebius ai endpoint list
nebius ai job list
```

Next time, start Jupyter from a new terminal where the Nebius CLI is on `PATH` (for example with `uv run jupyter lab`).