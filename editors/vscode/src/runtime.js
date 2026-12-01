const { execFile } = require("node:child_process");
const path = require("node:path");

function quoteForShell(value, platform = process.platform) {
  const text = String(value);
  if (platform === "win32") return "'" + text.replace(/'/g, "''") + "'";
  return "'" + text.replace(/'/g, "'\\''") + "'";
}

function parseDiagnostic(output) {
  const text = String(output || "").replace(/\u001b\[[0-9;]*m/g, "").trim();
  const match = text.match(/\((?:line|خط)\s+(\d+),\s*(?:column|ستون)\s+(\d+)\)/i)
    || text.match(/(?:line|خط)\s+(\d+),\s*(?:column|ستون)\s+(\d+)/i);
  if (!match) return null;
  const line = Math.max(0, Number(match[1]) - 1);
  const column = Math.max(0, Number(match[2]) - 1);
  const message = text.replace(match[0], "").replace(/^(?:خطا\s*\/\s*)?Error:\s*/i, "").trim();
  return { line, column, message: message || "AHMDev error" };
}

function exec(command, args, cwd) {
  return new Promise((resolve) => {
    execFile(command, args, { cwd, windowsHide: true, maxBuffer: 1024 * 1024, encoding: "utf8" },
      (error, stdout, stderr) => resolve({
        error,
        code: error && typeof error.code === "number" ? error.code : (error ? 1 : 0),
        stdout: stdout || "",
        stderr: stderr || ""
      }));
  });
}

async function resolveRuntime(config, cwd) {
  const cli = config.get("cliPath", "ahm");
  const python = config.get("pythonPath", "python");
  const cliProbe = await exec(cli, ["--version"], cwd);
  if (!cliProbe.error) return { command: cli, prefixArgs: [], versionOutput: cliProbe.stdout.trim() };
  const pyProbe = await exec(python, ["-m", "ahmdev", "--version"], cwd);
  if (!pyProbe.error) return { command: python, prefixArgs: ["-m", "ahmdev"], versionOutput: pyProbe.stdout.trim() };
  const detail = [cliProbe.error.message, pyProbe.stderr, pyProbe.error.message].filter(Boolean).join("\n");
  const error = new Error(
    "AHMDev CLI پیدا نشد. ابتدا نسخهٔ 2.18 را نصب کن یا مسیر ahmdev.cliPath و ahmdev.pythonPath را در تنظیمات تعیین کن.\n" + detail
  );
  error.code = "AHMDEV_NOT_FOUND";
  throw error;
}

function buildTerminalCommand(runtime, subcommand, filePath, platform = process.platform) {
  const args = [...runtime.prefixArgs, subcommand, filePath].map((arg) => quoteForShell(arg, platform));
  return [quoteForShell(runtime.command, platform), ...args].join(" ");
}

module.exports = { quoteForShell, parseDiagnostic, exec, resolveRuntime, buildTerminalCommand };
