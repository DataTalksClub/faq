---
id: 3d9118aa26
question: How can I find out when the course materials are updated?
sort_order: 7
---

You can run the notebooks in WSL so they can find the `nebius` command.

1) On Windows, install the VS Code “WSL” extension by Microsoft.
2) In an Ubuntu (WSL) terminal, install `uv` and make the `nebius` command available:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
exec bash
uv tool install awscli
ln -sf ~/.nebius/bin/nebius ~/.local/bin/nebius
```

3) From your project folder, create a separate Linux environment and register it as a Jupyter kernel:

```bash
export UV_PROJECT_ENVIRONMENT=~/venvs/module2
uv sync
~/venvs/module2/bin/python -m ipykernel install --user --name module2 --display-name "Module2 (WSL)"
```

4) Open the folder in a WSL window (`code .`), install the Python and Jupyter extensions there, and select the “Module2 (WSL)” kernel.

Before using a GPU, verify the tools are visible:

```python
import shutil
print(shutil.which("nebius"), shutil.which("aws"))
```

If `nebius` is found, the notebook can run with the correct Nebius tooling, which helps you pull/verify the latest course materials.