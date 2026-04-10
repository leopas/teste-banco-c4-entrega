import { defineConfig } from "@playwright/test";

export default defineConfig({
  testDir: "./tests",
  timeout: 60_000,
  fullyParallel: false,
  projects: [
    {
      name: "chromium",
      testIgnore: "**/multirole-operacional.spec.ts",
      use: {
        browserName: "chromium",
        trace: "retain-on-failure",
      },
    },
    {
      name: "chromium-evidence",
      testMatch: "**/multirole-operacional.spec.ts",
      outputDir: "artifacts/playwright-output",
      timeout: 900_000,
      use: {
        browserName: "chromium",
        trace: "on",
        video: "on",
      },
    },
  ],
});
