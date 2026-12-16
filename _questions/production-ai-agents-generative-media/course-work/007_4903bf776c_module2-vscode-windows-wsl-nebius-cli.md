---
id: 4903bf776c
question: "How do I run the Module 2 notebooks in VS Code when the Nebius CLI is installed in WSL?"
sort_order: 7
---

Run VS Code and the notebook kernel in the same WSL distribution as the Nebius CLI. Install the [WSL extension](https://code.visualstudio.com/docs/remote/wsl) and open your project from that distribution's terminal with `code .`. In the WSL window, install the Python and Jupyter extensions. Follow the [Module 2 setup](https://github.com/DataTalksClub/production-ai-agents-for-media-generation/blob/main/02-multi-agent-media-workflows/03-gpu-tools.md#setup) for the CLI and course dependencies.

If you also work on the project from Windows, use a separate path for the WSL environment.

Run the following command from the project folder in WSL.

```bash
export UV_PROJECT_ENVIRONMENT="$HOME/venvs/mediagen-module2"
uv sync
```

In the notebook, use Select Kernel > Python Environments and select that environment's Python interpreter.

Check that the kernel can find both commands before you start a GPU.

```python
import shutil

print(shutil.which("nebius"))
print(shutil.which("aws"))
```

See the [VS Code kernel guide](https://code.visualstudio.com/docs/datascience/jupyter-kernel-management) if the interpreter doesn't appear.
