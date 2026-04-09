import { NextRequest } from "next/server";

import { proxyRequest } from "@/lib/server-proxy";

export async function PATCH(
  request: NextRequest,
  context: { params: Promise<{ tipoId: string }> },
) {
  const { tipoId } = await context.params;
  return proxyRequest(request, "lancamentos", `/api/tipos-lancamento/${tipoId}`);
}
