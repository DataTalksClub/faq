---
id: 4903bf776c
question: How can I run the Module 2 notebooks in VS Code on Windows when the Nebius
  CLI is installed in WSL?
sort_order: 6
---

Run the notebook kernel inside WSL, so it can find the `nebius` command.

1. In VS Code on Windows, install the "WSL" extension by Microsoft.
2. In the Ubuntu terminal, install `uv` and AWS CLI, and make `nebius` visible to the notebook:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
exec bash
uv tool install awscli
ln -sf ~/.nebius/bin/nebius ~/.local/bin/nebius
```

3. From your project folder (with `jupyter` in its dependencies), create a separate Linux environment, which keeps your Windows `.venv` intact, and register it as a kernel:

```bash
export UV_PROJECT_ENVIRONMENT=~/venvs/module2
uv sync
~/venvs/module2/bin/python -m ipykernel install --user --name module2 --display-name "Module2 (WSL)"
```

4. Run `code .` to open the folder in a WSL window. Install the Python and Jupyter extensions there, then choose the "Module2 (WSL)" kernel.

Before starting a GPU, check in a cell that both tools are found:

```python
import shutil
print(shutil.which("nebius"), shutil.which("aws"))
```