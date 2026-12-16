---
id: c97a265d99
question: "Why can a Nebius Endpoint cost more than I estimate from image request time?"
sort_order: 9
---

Use the time the Endpoint's compute was allocated to estimate its cost. Request latency measures how long one request took. While your Endpoint has compute, you also pay for time spent loading the model and waiting between requests. That time can dominate a small batch.

Stop the Endpoint when you finish and check Billing > Usage for recorded usage. See the [Module 1 cost lesson](https://github.com/DataTalksClub/production-ai-agents-for-media-generation/blob/main/01-consistent-media-generation-on-serverless-gpus/05-measuring-costs.md#from-time-to-money) for the estimate and [Nebius Serverless AI](https://nebius.com/blog/posts/introducing-serverless) for the allocation-based pricing model.
