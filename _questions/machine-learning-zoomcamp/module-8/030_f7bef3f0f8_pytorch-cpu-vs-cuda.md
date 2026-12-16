---
id: f7bef3f0f8
question: "How do I install CPU PyTorch wheels and use them from the right Python environment?"
sort_order: 30
---

The CPU build is enough for Homework 8. Choose a CUDA build for a separate experiment only if you intend to use a supported NVIDIA GPU. Run the installer and your training script with the same Python environment. For example, from the course folder, activate the homework environment and run the following.

```bash
python -m pip install -r requirements-cpu.txt
python -c "import sys, torch; print(sys.executable); print(torch.__version__)"
```

In a notebook, select the same interpreter as the kernel. If `uv pip install` fails to find the required `+cpu` wheel, use the pip command above. You can also configure uv to use the PyTorch CPU index explicitly. Avoid loosening index rules for unrelated packages. See [uv's PyTorch guide](https://docs.astral.sh/uv/guides/integration/pytorch/) and [PyTorch's CPU installation selector](https://pytorch.org/get-started/locally/).
