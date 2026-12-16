---
id: 6a43090d5f
question: "How do I choose a GPU for the project, and do I need Terraform?"
sort_order: 8
---

Run a small batch with your chosen model before scaling up. Keep the GPU type, configuration, and region alongside the measured time and cost per usable output. Use the [serving and batch lesson](https://github.com/DataTalksClub/production-ai-agents-for-media-generation/blob/main/01-consistent-media-generation-on-serverless-gpus/04-serving-vs-batch.md) for a Job example that records this information. Terraform is optional for Standard. Document how others can reproduce your run with the tools you chose. [Standard evaluation criteria](https://github.com/DataTalksClub/production-ai-agents-for-media-generation/blob/main/projects/README.md#standard-evaluation-criteria)
