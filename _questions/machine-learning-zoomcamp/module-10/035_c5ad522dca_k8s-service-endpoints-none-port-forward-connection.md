---
id: c5ad522dca
question: The Pod is running and the Service exists, but port-forwarding gives connection
  refused and `kubectl get endpoints <service>` shows `<none>` — what’s missing?
sort_order: 35
---

A Kubernetes `Service` routes traffic to Pods selected by its `spec.selector` (labels), not by Pod or deployment name. If the selector matches no Pods, the Service will exist but will have no endpoints, so `kubectl get endpoints <service>` will show `<none>`.

Check both sides match:

1) Verify the Service’s selector:

```bash
kubectl get service subscription -o jsonpath='{.spec.selector}'
```

2) Verify the running Pod labels:

```bash
kubectl get pods --show-labels
```

The selector and the Pod labels must agree on every key/value pair, including case. For example, `app: subscription` does not match `app: Subscription` or `app: subscription-api`.

Then confirm the port chain lines up (these numbers are not interchangeable):

`port-forward <local_port>:<service_port> -> Service port <service_port> -> targetPort <target_port> -> containerPort <container_port>`

In practice, `targetPort` must equal the port the container is actually listening on. After fixing the selector and/or ports, re-check:

```bash
kubectl get endpoints subscription
```

You should see the Pod IP/port instead of `<none>`. The fastest way to spot the mismatch is `kubectl get pods --show-labels`, since it prints the labels next to the Pods that are actually running.