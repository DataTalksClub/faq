---
id: 2d889f9133
question: "Which price should I use when the Endpoint estimate shows a per-minute and hourly price?"
sort_order: 8
---

For Homework 1, use the hourly rate for the GPU, region, and billing type that your run used. Divide it by 3,600 to get the rate per second. A rounded per-minute display can give a different estimate when you multiply it back to an hourly rate.

Multiply startup and model-load time by the per-second rate for the fixed cost. Multiply the typical generation time by that rate for the cost of each additional asset. Divide the fixed cost by the expected number of assets, then add the cost of one additional asset. Check Billing > Usage for the cost of the run. [Module 1 cost lesson](https://github.com/DataTalksClub/production-ai-agents-for-media-generation/blob/main/01-consistent-media-generation-on-serverless-gpus/05-measuring-costs.md#from-time-to-money)
