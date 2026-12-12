---
id: c97a265d99
question: Why can a Nebius endpoint cost more than I estimate from image generation
  time alone?
sort_order: 3
---

When estimating cost from image generation time only, you can miss other billed time components in a Nebius endpoint—especially startup/provisioning, model loading, troubleshooting, and any idle time between requests.

Check the endpoint’s billed usage in the Nebius console:
- “Request latency” is how long the client waits per image.
- Endpoint startup time can dominate cost for small batches.

From a Module 1 `Z-Image-Turbo` run, the median request time was about `1.42s` per image, while the endpoint took roughly `8m 21s` from provisioning start until the application was ready. With only ~10 images, that startup time can substantially change the cost per image.

For larger batches, estimate using:
1) the average request time after the endpoint is warm, and
2) startup and idle time separately.

Then stop the endpoint when finished and compare your estimate with the usage recorded in the Nebius console.