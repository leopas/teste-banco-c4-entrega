import { NextRequest } from "next/server";

import { proxyRequest } from "@/lib/server-proxy";

export async function GET(request: NextRequest, context: { params: Promise<{ filialId: string }> }) {
  const { filialId } = await context.params;
  const search = request.nextUrl.search;
  return proxyRequest(request, "consolidado", `/api/consolidado/filiais/${encodeURIComponent(filialId)}${search}`);
}
