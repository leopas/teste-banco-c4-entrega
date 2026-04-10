import http from "k6/http";
import { check, sleep } from "k6";

const BASE_URL = __ENV.LANCAMENTOS_BASE_URL || "http://localhost:8000";
const TOKEN = __ENV.LANCAMENTOS_TOKEN || "";

export const options = {
  stages: [
    { duration: "2m", target: 20 },
    { duration: "16m", target: 20 },
    { duration: "2m", target: 0 },
  ],
  thresholds: {
    http_req_failed: ["rate<0.05"],
    http_req_duration: ["p(95)<1200"],
  },
};

export default function () {
  const payload = JSON.stringify({
    business_date: "2026-04-09",
    tipo_lancamento_id: "tipo-venda",
    valor: 100.5,
    descricao: "k6 carga escrita",
    idempotency_key: `idem-${__VU}-${__ITER}`,
  });

  const res = http.post(`${BASE_URL}/api/lancamentos`, payload, {
    headers: {
      "Content-Type": "application/json",
      ...(TOKEN ? { Authorization: `Bearer ${TOKEN}` } : {}),
    },
  });

  check(res, {
    "status 201 ou 401/403 controlado": (r) => [201, 401, 403, 422].includes(r.status),
  });
  sleep(0.2);
}
