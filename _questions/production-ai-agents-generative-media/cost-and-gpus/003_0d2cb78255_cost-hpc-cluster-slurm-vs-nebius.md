---
id: 0d2cb78255
question: How do I cost a generative media run on a shared HPC cluster instead of
  Nebius?
sort_order: 3
---

You can run the Module 1 pipeline as a Slurm batch job on any cluster that gives you a GPU, and cost it by the rate of a comparable GPU in Nebius AI Cloud (so you’re comparing model/run economics, not local electricity or cluster rental).

What you run depends on the GPU’s VRAM:
- `Wan2.2-I2V-A14B` needs at least 80 GB of VRAM, so use an H100/H200 path and don’t run it on 48 GB cards.
- On 48 GB cards, switch to `Wan2.2-TI2V-5B` (the course measured it on an L40S, with ~157.49 s per clip and ~27.89 GB peak VRAM).

For a concrete endpoint-vs-batch comparison, the course notes `fal.ai` sells the corresponding model at $0.15 per video.

Example measurement approach (HPC → cost comparison)
- Measured on the KENET CHUI cluster with: one Slurm batch job, one NVIDIA L40S, one startup, one model load per model, and ten animations in one job.
- Two runs four days apart gave a median clip time of 186.7 s, a marginal cost of $0.0700 per asset using a $1.35 per GPU-hour L40S rate, and a breakeven of 2 assets per run vs the $0.15 endpoint (the H100 path breakeven was 15 assets).
- The breakeven is sensitive to model load time into GPU memory; for this specific card/model the course doesn’t publish the load time—your run timing should measure it.

Three common reasons for wrong results on shared clusters
1) Use the partition table, not `sinfo`.
   - If `sinfo` prints a header line over its rows, a check can misread it and conclude there’s no GPU in the partition, ending the job even though `nvidia-smi` inside the job shows GPUs.
2) Fetch model weights from the login node.
   - Many compute nodes have no outbound internet. If your job downloads weights during the first minutes, it can fail due to networking.
3) Treat “startup” as mostly filesystem cold-cache time.
   - On a shared cluster, startup can vary a lot (e.g., 105 s vs 423 s for the same pipeline) while marginal per-asset cost barely changes. Prefer the median of several runs.

Use the same metrics schema and cost engine as the Nebius run
- The metrics file the job writes uses the same schema as Nebius, so you can use the same cost engine and analysis command, just pointing it at your run’s metrics file.