import { NextRequest, NextResponse } from "next/server";

import { appEnv } from "./env";
import { uiProxyRequestDurationSeconds, uiProxyRequestsTotal } from "./proxy-metrics";

type Target = "lancamentos" | "consolidado";

function baseUrl(target: Target): string {
  return target === "lancamentos" ? appEnv.lancamentosApiUrl : appEnv.consolidadoApiUrl;
}

export async function proxyRequest(
  request: NextRequest,
  target: Target,
  targetPath: string,
): Promise<NextResponse> {
  const url = `${baseUrl(target)}${targetPath}`;
  const timer = uiProxyRequestDurationSeconds.startTimer({
    method: request.method,
    route: request.nextUrl.pathname,
    target,
  });
  const headers = new Headers();
  headers.set("Content-Type", "application/json");
  const authorization = request.headers.get("authorization");
  if (authorization) {
    headers.set("Authorization", authorization);
  }

  const response = await fetch(url, {
    method: request.method,
    headers,
    body: ["GET", "HEAD"].includes(request.method) ? undefined : await request.text(),
    cache: "no-store",
  });
  timer();
  uiProxyRequestsTotal.inc({
    method: request.method,
    route: request.nextUrl.pathname,
    target,
    status_code: String(response.status),
  });

  const text = await response.text();
  return new NextResponse(text, {
    status: response.status,
    headers: {
      "Content-Type": response.headers.get("content-type") ?? "application/json",
    },
  });
}
