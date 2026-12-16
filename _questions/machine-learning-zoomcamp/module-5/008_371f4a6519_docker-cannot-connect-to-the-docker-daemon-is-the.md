---
id: 371f4a6519
question: "Why can't Docker connect to the Docker daemon?"
sort_order: 8
---

Start your Docker engine and run `docker info` to verify that the CLI can reach it. `docker --version` only confirms that the client is installed.

On Windows, if the error mentions `npipe:////./pipe/dockerDesktopLinuxEngine`, open Docker Desktop and wait for its Linux engine to start. Try `docker info` again, then `docker run --rm hello-world`. If Docker Desktop can't start with the WSL 2 backend, follow [Docker's WSL 2 troubleshooting guidance](https://docs.docker.com/desktop/features/wsl/).

Inside WSL, enable Docker Desktop integration for the distribution you actually use. Open a fresh WSL shell after changing the setting.

On Linux with systemd, check the service with `sudo systemctl status docker` and start it with `sudo systemctl start docker` if it's stopped. If the service is running but your account can't connect, follow your system administrator's Docker access setup. See [Docker daemon troubleshooting](https://docs.docker.com/engine/daemon/troubleshoot/).
