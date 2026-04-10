import http from "k6/http";
import { check, sleep } from "k6";

const BASE_URL = __ENV.LANCAMENTOS_BASE_URL || "http://localhost:8000";
const TOKEN = __ENV.LANCAMENTOS_TOKEN || "";
const BUSINESS_DATE = __ENV.BUSINESS_DATE || "2026-04-09";
const TIPO_ID = __ENV.TIPO_LANCAMENTO_ID || "tipo-venda";
const VUS = Number(__ENV.RESILIENCE_VUS || 15);
const DURATION = __ENV.RESILIENCE_DURATION || "8m";

export const options = {
  vus: VUS,
  duration: DURATION,
  thresholds: {
    http_req_failed: ["rate<0.2"],
  },
};

export default function () {
  const payload = JSON.stringify({
    business_date: BUSINESS_DATE,
    tipo_lancamento_id: TIPO_ID,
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
    "status 201 durante resiliencia": (r) => r.status === 201,
  });
  sleep(0.3);
}
