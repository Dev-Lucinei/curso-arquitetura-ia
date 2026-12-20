// Build local sem SDK da plataforma: Bun.build para o JS/TSX e
// @tailwindcss/cli para o CSS. Saída em dist/ (index.html + app.js + theme.css).
import { copyFileSync, mkdirSync } from "node:fs";
import { spawnSync } from "node:child_process";

mkdirSync("dist", { recursive: true });

const result = await Bun.build({
  entrypoints: ["./src/main.tsx"],
  outdir: "./dist",
  naming: "app.js",
  target: "browser",
  minify: true,
  define: { "process.env.NODE_ENV": '"production"' },
});
if (!result.success) {
  for (const log of result.logs) console.error(log);
  process.exit(1);
}

const css = spawnSync(
  "./node_modules/.bin/tailwindcss",
  [ "-i", "./src/theme.css", "-o", "./dist/theme.css", "--minify"],
  { stdio: "inherit" },
);
if (css.status !== 0) process.exit(css.status ?? 1);

copyFileSync("./index.html", "./dist/index.html");
console.log("build ok: dist/index.html, dist/app.js, dist/theme.css");
