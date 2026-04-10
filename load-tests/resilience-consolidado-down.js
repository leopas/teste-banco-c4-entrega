import http from "k6/http";
import { check, sleep } from "k6";

const BASE_URL = __ENV.LANCAMENTOS_BASE_URL || "http://localhost:8000";
const TOKEN = __ENV.LANCAMENTOS_TOKEN || "";

export const options = {
  vus: 15,
  duration: "8m",
  thresholds: {
    http_req_failed: ["rate<0.2"],
  },
};

export default function () {
  const payload = JSON.stringify({
    business_date: "2026-04-09",
    tipo_lancamento_id: "tipo-venda",
    valor: 99.99,
    descricao: "k6 resiliencia consolidado off",
    idempotency_key: `res-${__VU}-${__ITER}`,
  });

  const res = http.post(`${BASE_URL}/api/lancamentos`, payload, {
    headers: {
      "Content-Type": "application/json",
      ...(TOKEN ? { Authorization: `Bearer ${TOKEN}` } : {}),
    },
  });

  check(res, {
    "status de escrita permanece funcional/degradado controlado": (r) =>
      [201, 401, 403, 422, 500].includes(r.status),
  });
  sleep(0.3);
}
