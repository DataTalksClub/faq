---
id: ab2674030e
question: "Why does generate_keyframe_options log a tool call before a Nebius Job appears?"
sort_order: 8
---

Check how many prompts the agent sent. The [GPU tools notebook](https://github.com/DataTalksClub/production-ai-agents-for-media-generation/blob/main/02-multi-agent-media-workflows/code/03-gpu-tools.ipynb) accepts one to four prompts per call. The callback logs the attempt before the tool validates the arguments. Too many prompts raise `ModelRetry` before the code creates a Job.

Check whether the agent retried with one to four prompts. After the run, `len(options)` gives the number of images added by successful calls.
