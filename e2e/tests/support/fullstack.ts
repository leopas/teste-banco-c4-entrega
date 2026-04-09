import { spawn, ChildProcess } from "node:child_process";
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

async function waitFor(url: string, timeoutMs = 30000): Promise<void> {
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

function startProcess(command: string, args: string[], cwd: string, env: NodeJS.ProcessEnv): ChildProcess {
  if (process.platform === "win32" && command !== "python") {
    const comspec = process.env.ComSpec ?? "C:\\Windows\\System32\\cmd.exe";
    return spawn(comspec, ["/d", "/s", "/c", `${command} ${args.join(" ")}`], {
      cwd,
      env,
      stdio: "ignore",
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

      uiProcess = startProcess(
        "npm",
        ["run", "dev", "--", "--port", String(uiPort)],
        uiDir,
        {
          ...process.env,
          NEXT_PUBLIC_LANCAMENTOS_API_URL: `http://127.0.0.1:${lancamentosPort}`,
          NEXT_PUBLIC_CONSOLIDADO_API_URL: `http://127.0.0.1:${consolidadoPort}`,
        },
      );

      await waitFor(`http://127.0.0.1:${lancamentosPort}/health`, 30000);
      await waitFor(`http://127.0.0.1:${consolidadoPort}/health`, 30000);
      await waitFor(`http://127.0.0.1:${uiPort}/login`, 90000);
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
