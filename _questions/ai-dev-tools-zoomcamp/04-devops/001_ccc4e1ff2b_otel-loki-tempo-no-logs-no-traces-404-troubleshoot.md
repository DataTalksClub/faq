---
id: ccc4e1ff2b
question: Grafana Explore shows "No logs volume available" for my service and Tempo
  TraceQL returns 404—what’s missing with OTEL_ENABLED and the OTEL collector?
sort_order: 1
---

Check log export and trace export independently. For logs, verify that the application started with telemetry enabled. Check that the loggers in use have an OpenTelemetry handler and that the collector exports logs to Loki. Then check the Loki data source and the selected time range in Grafana.

For traces, match the collector exporter to the Tempo receiver in your compose configuration. OTLP/gRPC commonly uses port 4317, whereas Grafana queries Tempo's HTTP API, commonly on 3200. Sending gRPC traffic to the HTTP API can produce `http2: frame too large`. Point the OTLP exporter to the configured receiver and verify its address is reachable. Look at collector logs and run a test request.

See [Tempo's OTLP configuration](https://grafana.com/docs/tempo/latest/configuration/) and [OpenTelemetry Collector pipelines](https://opentelemetry.io/docs/collector/configuration/).
