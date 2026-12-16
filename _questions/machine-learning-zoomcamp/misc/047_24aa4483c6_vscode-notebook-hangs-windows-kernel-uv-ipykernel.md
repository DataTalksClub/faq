---
id: 24aa4483c6
question: Why does the first cell of the lesson notebook (local) hang in VS Code on
  Windows?
sort_order: 47
---

Check which Python environment the notebook kernel is using. Open the repository folder in VS Code, run the environment setup command given by that module, and choose its Python from the notebook's kernel picker. For a Windows virtual environment, this is commonly `.venv\Scripts\python.exe`.

If no execution number appears, open View → Output → Jupyter and look at the first kernel startup error. If the kernel starts but a particular cell hangs, investigate that cell's network, data, or model loading separately.

See [VS Code's Jupyter kernel guide](https://code.visualstudio.com/docs/datascience/jupyter-kernel-management).
