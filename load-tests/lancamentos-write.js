import http from "k6/http";
import { check, sleep } from "k6";

const BASE_URL = __ENV.LANCAMENTOS_BASE_URL || "http://localhost:8000";
const TOKEN = __ENV.LANCAMENTOS_TOKEN || "";
const BUSINESS_DATE = __ENV.BUSINESS_DATE || "2026-04-09";
const TIPO_ID = __ENV.TIPO_LANCAMENTO_ID || "tipo-venda";
const WRITE_VUS = Number(__ENV.WRITE_VUS || 20);
const WRITE_DURATION = __ENV.WRITE_DURATION || "20m";

export const options = {
  vus: WRITE_VUS,
  duration: WRITE_DURATION,
  thresholds: {
    http_req_failed: ["rate<0.05"],
    http_req_duration: ["p(95)<1200"],
  },
};

export default function () {
  const payload = JSON.stringify({
    business_date: BUSINESS_DATE,
    tipo_lancamento_id: TIPO_ID,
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
    "status 201": (r) => r.status === 201,
  });
  sleep(0.2);
}
