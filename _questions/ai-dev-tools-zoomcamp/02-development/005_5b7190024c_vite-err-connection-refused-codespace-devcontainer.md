---
id: 5b7190024c
question: My Vite dev server answers curl inside my Codespace or dev container, but
  the browser on my own machine shows ERR_CONNECTION_REFUSED. Why?
sort_order: 5
---

Check the forwarded port and the address Vite listens on. Inside the dev container, try `curl http://127.0.0.1:5173` and `curl 'http://[::1]:5173'`, using the actual port. If IPv6 works and IPv4 fails, Vite may be listening only on IPv6 while the forwarder uses IPv4.

Run `npm run dev -- --host 127.0.0.1` for an IPv4 loopback listener. If your container setup forwards to the container's network interface, use `npm run dev -- --host 0.0.0.0` and keep the forwarded port private. Open the address shown in the editor's Ports tab and check Vite's output in case it selected a different port.

See [Vite's server.host documentation](https://vite.dev/config/server-options#server-host).
