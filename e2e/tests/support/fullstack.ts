import { execSync, spawn, ChildProcess } from "node:child_process";
import fs from "node:fs";
import http from "node:http";
import net from "node:net";
import path from "node:path";

type FullStackHarness = {
  uiUrl: string;
  lancamentosUrl: string;
  consolidadoUrl: string;
  start: () => Promise<void>;
  stop: () => Promise<void>;
};

const workspaceRoot = path.resolve(process.cwd(), "..");
const uiDir = `${workspaceRoot}/ui`;
const lancamentosDir = `${workspaceRoot}/services/lancamentos`;
const consolidadoDir = `${workspaceRoot}/services/consolidado`;

function httpGetStatus(url: string, socketTimeoutMs: number): Promise<number> {
  const u = new URL(url);
  if (u.protocol !== "http:") {
    return fetch(url).then((r) => r.status);
  }
  const port = u.port ? Number(u.port) : 80;
  return new Promise((resolve, reject) => {
    const req = http.get(
      {
        hostname: u.hostname,
        port,
        path: `${u.pathname}${u.search}`,
        timeout: socketTimeoutMs,
      },
      (res) => {
        res.resume();
        resolve(res.statusCode ?? 0);
      },
    );
    req.on("error", reject);
    req.on("timeout", () => {
      req.destroy();
      reject(new Error("socket timeout"));
    });
  });
}

async function waitFor(url: string, timeoutMs = 30000, socketTimeoutMs = 15_000): Promise<void> {
  const deadline = Date.now() + timeoutMs;
  let lastStatus: number | undefined;
  let lastErr: string | undefined;
  while (Date.now() < deadline) {
    try {
      const status = await httpGetStatus(url, socketTimeoutMs);
      lastStatus = status;
      if (status >= 200 && status < 300) {
        return;
      }
    } catch (err) {
      lastErr = err instanceof Error ? err.message : String(err);
    }
    await new Promise((resolve) => setTimeout(resolve, 500));
  }
  throw new Error(
    `Servico nao ficou pronto: ${url} (ultimo HTTP: ${lastStatus ?? "n/a"}, erro: ${lastErr ?? "n/a"})`,
  );
}

function freeLocalPortWindows(port: number): void {
  if (process.platform !== "win32") {
    return;
  }
  try {
    execSync(
      `powershell -NoProfile -NonInteractive -Command "Get-NetTCPConnection -LocalPort ${port} -State Listen -ErrorAction SilentlyContinue | ForEach-Object { Stop-Process -Id $_.OwningProcess -Force -ErrorAction SilentlyContinue }"`,
      { stdio: "ignore", windowsHide: true },
    );
  } catch {
    /* ignore */
  }
}

function waitForListenPort(port: number, host: string, timeoutMs: number): Promise<void> {
  const deadline = Date.now() + timeoutMs;
  return new Promise((resolve, reject) => {
    const attempt = (): void => {
      const socket = net.connect({ port, host }, () => {
        socket.end();
        resolve();
      });
      socket.on("error", () => {
        socket.destroy();
        if (Date.now() >= deadline) {
          reject(new Error(`Porta ${host}:${port} nao aceitou conexao em ${timeoutMs}ms`));
        } else {
          setTimeout(attempt, 400);
        }
      });
    };
    attempt();
  });
}

function startProcess(command: string, args: string[], cwd: string, env: NodeJS.ProcessEnv): ChildProcess {
  if (process.platform === "win32" && command !== "python") {
    // shell:true preserva argumentos apos `--` (cmd /c "npm run ..." corta no primeiro `--`)
    return spawn(command, args, {
      cwd,
      env,
      stdio: "ignore",
      shell: true,
    });
  }
  return spawn(command, args, {
    cwd,
    env,
    stdio: "ignore",
  });
}

export function createFullStackHarness(): FullStackHarness {
  const lancamentosPort = 8300;
  const consolidadoPort = 8301;
  const uiPort = 3300;

  let lancamentosProcess: ChildProcess | undefined;
  let consolidadoProcess: ChildProcess | undefined;
  let uiProcess: ChildProcess | undefined;

  return {
    uiUrl: `http://127.0.0.1:${uiPort}`,
    lancamentosUrl: `http://127.0.0.1:${lancamentosPort}`,
    consolidadoUrl: `http://127.0.0.1:${consolidadoPort}`,
    async start() {
      freeLocalPortWindows(lancamentosPort);
      freeLocalPortWindows(consolidadoPort);
      freeLocalPortWindows(uiPort);

      lancamentosProcess = startProcess(
        "python",
        [
          "-c",
          [
            "import sys, uvicorn",
            `sys.path.insert(0, r'${lancamentosDir}/src')`,
            "from app.main import app",
            `uvicorn.run(app, host='127.0.0.1', port=${lancamentosPort})`,
          ].join("; "),
        ],
        lancamentosDir,
        {
          ...process.env,
          PYTHONPATH: `${lancamentosDir}/src`,
          APP_STORAGE_MODE: "memory",
          APP_BROKER_MODE: "memory",
        },
      );

      consolidadoProcess = startProcess(
        "python",
        [
          "-c",
          [
            "import sys, uvicorn",
            `sys.path.insert(0, r'${consolidadoDir}/src')`,
            "from app.main import app",
            `uvicorn.run(app, host='127.0.0.1', port=${consolidadoPort})`,
          ].join("; "),
        ],
        consolidadoDir,
        {
          ...process.env,
          PYTHONPATH: `${consolidadoDir}/src`,
          APP_STORAGE_MODE: "memory",
          APP_BROKER_MODE: "memory",
        },
      );

      const nextCli = path.join(uiDir, "node_modules", "next", "dist", "bin", "next");
      const uiEnv: NodeJS.ProcessEnv = {
        ...process.env,
        NEXT_PUBLIC_LANCAMENTOS_API_URL: `http://127.0.0.1:${lancamentosPort}`,
        NEXT_PUBLIC_CONSOLIDADO_API_URL: `http://127.0.0.1:${consolidadoPort}`,
      };
      freeLocalPortWindows(uiPort);
      const logDir = path.join(process.cwd(), "artifacts");
      fs.mkdirSync(logDir, { recursive: true });
      const logPath = path.join(logDir, "next-dev.log");
      fs.writeFileSync(logPath, `--- harness ${new Date().toISOString()} ---\n`);
      const logFd = fs.openSync(logPath, "a");
      uiProcess = spawn(process.execPath, [nextCli, "dev", "-p", String(uiPort)], {
        cwd: uiDir,
        env: uiEnv,
        stdio: ["ignore", logFd, logFd],
      });

      await waitFor(`http://127.0.0.1:${lancamentosPort}/health`, 30000, 8000);
      await waitFor(`http://127.0.0.1:${consolidadoPort}/health`, 30000, 8000);
      await waitForListenPort(uiPort, "127.0.0.1", 120000);
      await waitFor(`http://127.0.0.1:${uiPort}/login`, 600_000, 180_000);
    },
    async stop() {
      for (const proc of [uiProcess, lancamentosProcess, consolidadoProcess]) {
        if (proc && !proc.killed) {
          proc.kill();
        }
      }
    },
  };
}
