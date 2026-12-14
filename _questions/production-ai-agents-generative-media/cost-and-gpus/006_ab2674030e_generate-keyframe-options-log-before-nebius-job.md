---
id: ab2674030e
question: Why does `generate_keyframe_options` log a tool call before any Nebius Job
  appears?
sort_order: 6
---

`generate_keyframe_options` can log the agent’s `tool` call before a Nebius GPU `Job` is created because the agent attempt is logged earlier than the tool’s argument validation/execution.

In the Module 2 GPU tools notebook, the tool accepts one to four prompts per call. If the list of prompts passed to `generate_keyframe_options` is longer than allowed, the call raises `ModelRetry` during argument checking—so execution never reaches the `ns.Job(...).create()` step.

To verify what happened, look at the next logged tool call: it will show how the agent retried with a smaller prompt list (up to `MAX_OPTIONS`). After the run, check `len(options)` to see how many images were added by the successful calls.