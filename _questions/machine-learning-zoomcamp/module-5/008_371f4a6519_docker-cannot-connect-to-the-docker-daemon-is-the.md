---
id: 371f4a6519
question: "Why can't Docker connect to the Docker daemon?"
sort_order: 8
---

Start your Docker engine and run `docker info` to verify that the CLI can reach it. `docker --version` only confirms that the client is installed.

On Windows, if the error mentions `npipe:////./pipe/dockerDesktopLinuxEngine`, open Docker Desktop and wait for its Linux engine to start. Try `docker info` again, then `docker run --rm hello-world`. If Docker Desktop can't start with the WSL 2 backend, follow [Docker's WSL 2 troubleshooting guidance](https://docs.docker.com/desktop/features/wsl/).

On Linux, check that your Docker daemon is running and that your account has access to it. See [Docker daemon troubleshooting](https://docs.docker.com/engine/daemon/troubleshoot/).
