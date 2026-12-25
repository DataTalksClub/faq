---
id: ee7c599ed2
question: Do I have to run the groups in parallel? What does “peak parallel jobs”
  mean (Spot GPU / Nebius)?
sort_order: 50
---

No—you don’t have to run the groups in parallel. If you only have one Spot GPU available, running one job (one group) at a time is a valid approach (so an answer of `1` for Question 2 is fine).

A new Nebius account typically starts with a quota of 2 preemptible VMs per region, so you might be able to run two jobs at once if nothing else is consuming quota. Running in parallel usually finishes sooner, but the GPU cost is roughly the same because you’re billed per GPU-hour and the total amount of work doesn’t change.

“Peak parallel jobs” refers to the maximum number of jobs you were able to run at the same time under your available Spot GPU/VM quota.