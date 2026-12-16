---
id: c5ad522dca
question: The Pod is running and the Service exists, but port-forwarding gives connection
  refused and `kubectl get endpoints <service>` shows `<none>` — what’s missing?
sort_order: 36
---

Compare the Service selector with the actual Pod labels, then check whether the matching Pods are ready. A Running Pod can still be unready or fail to match the selector.

```bash
kubectl get service subscription -o jsonpath='{.spec.selector}'
kubectl get pods --show-labels
kubectl get endpointslices -l kubernetes.io/service-name=subscription
```

Run the commands in the namespace that contains the Service and Pods. Once you see a ready backend, verify that the Service's `targetPort` resolves to the port the process actually listens on. In `kubectl port-forward service/subscription 8080:80`, 8080 is the local port and 80 is the Service port.

See [Debug Services in the Kubernetes documentation](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/).
