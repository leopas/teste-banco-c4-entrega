import { NextRequest } from "next/server";

import { proxyRequest } from "@/lib/server-proxy";

export async function GET(request: NextRequest) {
  return proxyRequest(request, "lancamentos", "/api/tipos-lancamento");
}

export async function POST(request: NextRequest) {
  return proxyRequest(request, "lancamentos", "/api/tipos-lancamento");
}
