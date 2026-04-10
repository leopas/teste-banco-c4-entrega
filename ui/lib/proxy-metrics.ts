import { Counter, Histogram, Registry } from "prom-client";

const register = new Registry();

export const uiProxyRequestsTotal = new Counter({
  name: "ui_proxy_requests_total",
  help: "Total de requests no proxy server-side do Next.",
  labelNames: ["method", "route", "target", "status_code"] as const,
  registers: [register],
});

export const uiProxyRequestDurationSeconds = new Histogram({
  name: "ui_proxy_request_duration_seconds",
  help: "Latencia de requests no proxy server-side do Next em segundos.",
  labelNames: ["method", "route", "target"] as const,
  buckets: [0.01, 0.025, 0.05, 0.1, 0.2, 0.5, 1, 2, 5],
  registers: [register],
});

export async function renderPrometheusMetrics(): Promise<string> {
  return register.metrics();
}
