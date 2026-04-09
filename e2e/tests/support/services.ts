import { spawn, ChildProcess } from "node:child_process";
import path from "node:path";

type ServiceHarness = {
  lancamentosUrl: string;
  consolidadoUrl: string;
  start: () => Promise<void>;
  stop: () => Promise<void>;
};

const workspaceRoot = path.resolve(process.cwd(), "..");
const lancamentosDir = `${workspaceRoot}/services/lancamentos`;
const consolidadoDir = `${workspaceRoot}/services/consolidado`;

async function waitFor(url: string, timeoutMs = 20000): Promise<void> {
  const deadline = Date.now() + timeoutMs;
  while (Date.now() < deadline) {
    try {
      const response = await fetch(url);
      if (response.ok) {
        return;
      }
    } catch {
      // ignore until timeout
    }
    await new Promise((resolve) => setTimeout(resolve, 500));
  }
  throw new Error(`Servico nao ficou pronto: ${url}`);
}

function startPythonService(cwd: string, port: number): ChildProcess {
  return spawn(
    "python",
    ["-m", "uvicorn", "app.main:app", "--host", "127.0.0.1", "--port", String(port)],
    {
      cwd,
      env: {
        ...process.env,
        PYTHONPATH: `${cwd}/src`,
        APP_STORAGE_MODE: "memory",
        APP_BROKER_MODE: "memory",
      },
      stdio: "ignore",
    },
  );
}

export function createServicesHarness(): ServiceHarness {
  const lancamentosPort = 8300;
  const consolidadoPort = 8301;
  let lancamentosProcess: ChildProcess | undefined;
  let consolidadoProcess: ChildProcess | undefined;

  return {
    lancamentosUrl: process.env.PLAYWRIGHT_LANCAMENTOS_URL ?? `http://127.0.0.1:${lancamentosPort}`,
    consolidadoUrl: process.env.PLAYWRIGHT_CONSOLIDADO_URL ?? `http://127.0.0.1:${consolidadoPort}`,
    async start() {
      lancamentosProcess = startPythonService(lancamentosDir, lancamentosPort);
      consolidadoProcess = startPythonService(consolidadoDir, consolidadoPort);
      await waitFor(`http://127.0.0.1:${lancamentosPort}/health`);
      await waitFor(`http://127.0.0.1:${consolidadoPort}/health`);
    },
    async stop() {
      for (const proc of [lancamentosProcess, consolidadoProcess]) {
        if (proc && !proc.killed) {
          proc.kill();
        }
      }
    },
  };
}
