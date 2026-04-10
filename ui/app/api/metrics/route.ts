import { NextResponse } from "next/server";

import { renderPrometheusMetrics } from "@/lib/proxy-metrics";

export async function GET() {
  const metrics = await renderPrometheusMetrics();
  return new NextResponse(metrics, {
    status: 200,
    headers: {
      "Content-Type": "text/plain; version=0.0.4; charset=utf-8",
    },
  });
}
