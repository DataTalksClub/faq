---
id: 4db55f4efd
question: How can I test a Dockerized ML prediction API in GitHub Codespaces and open
  it in my browser?
sort_order: 79
---

In your Codespace, start the container with its app port published, then open the forwarded address from the Ports tab. For the Module 5 API on port 9696, run these commands from the folder with its Dockerfile.

```bash
docker build -t ml-api .
docker run --rm -p 127.0.0.1:9696:9696 ml-api
```

Open the Ports tab in Codespaces and forward port 9696 if it didn't appear automatically. Keep the port private and use its forwarded address in your browser. The app must listen on `0.0.0.0` inside the container for Docker to reach it.

See [GitHub's Codespaces port-forwarding guide](https://docs.github.com/en/codespaces/developing-in-a-codespace/forwarding-ports-in-your-codespace).
