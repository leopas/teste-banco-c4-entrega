import http from "k6/http";
import { check } from "k6";

const BASE_URL = __ENV.CONSOLIDADO_BASE_URL || "http://localhost:8001";
const BUSINESS_DATE = __ENV.BUSINESS_DATE || "2026-04-09";

export const options = {
  scenarios: {
    consolidado_geral: {
      executor: "constant-arrival-rate",
      rate: 30,
      timeUnit: "1s",
      duration: "10m",
      preAllocatedVUs: 30,
      maxVUs: 150,
      exec: "readGeral",
    },
    consolidado_filial: {
      executor: "constant-arrival-rate",
      rate: 20,
      timeUnit: "1s",
      duration: "10m",
      preAllocatedVUs: 20,
      maxVUs: 100,
      exec: "readFilial",
    },
  },
  thresholds: {
    http_req_failed: ["rate<0.05"],
    http_req_duration: ["p(95)<800"],
  },
};

export function readGeral() {
  const res = http.get(`${BASE_URL}/api/consolidado?business_date=${BUSINESS_DATE}`);
  check(res, { "geral status 200": (r) => r.status === 200 });
}

export function readFilial() {
  const res = http.get(
    `${BASE_URL}/api/consolidado/filiais/filial-centro?business_date=${BUSINESS_DATE}`,
  );
  check(res, { "filial status 200": (r) => r.status === 200 });
}
