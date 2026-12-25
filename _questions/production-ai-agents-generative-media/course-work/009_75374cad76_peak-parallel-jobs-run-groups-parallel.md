---
id: 75374cad76
question: Do I have to run the groups in parallel? What is “peak parallel Jobs”?
sort_order: 9
---

No—you can run one group at a time if you have one Spot GPU available (and for Question 2, answering `1` is valid).

A new Nebius account starts with 2 preemptible VMs per region, so you may be able to run two jobs at once if nothing else is using your quota. Running in parallel finishes sooner, but GPU cost stays about the same because you pay per GPU-hour for the same amount of work.

Example from one sequential run: 9 jobs in ~70.5 minutes, about $0.90 including recovery and the 200 picture reviews, with 0 redrawn pictures after an interruption.