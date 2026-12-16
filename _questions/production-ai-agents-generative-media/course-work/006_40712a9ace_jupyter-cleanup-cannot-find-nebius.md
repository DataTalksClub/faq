---
id: 40712a9ace
question: "Why does Jupyter cleanup fail with FileNotFoundError for nebius?"
sort_order: 6
---

Put the directory containing the Nebius CLI on the notebook kernel's PATH, then run Clean up again. Keep the current kernel if the notebook still has its list of resources. Run `command -v nebius` in the working terminal to find the CLI. This example uses the default Linux path. Change it if your terminal shows a different directory.

```python
import os
import shutil
from pathlib import Path

cli_dir = Path.home() / ".nebius" / "bin"
os.environ["PATH"] = str(cli_dir) + os.pathsep + os.environ.get("PATH", "")
print(shutil.which("nebius"))
```

If the kernel has already restarted or cleanup still fails, find the resources from your run in the correct Nebius project and region. Check the Endpoints and Jobs in the console or with `nebius ai endpoint list` and `nebius ai job list`. Delete the Endpoints created by that run and cancel any unfinished Jobs. See [Module 2 cleanup](https://github.com/DataTalksClub/production-ai-agents-for-media-generation/blob/main/02-multi-agent-media-workflows/03-gpu-tools.md).
