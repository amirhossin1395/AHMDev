const vscode = require("vscode");
const path = require("node:path");
const {
  exec,
  resolveRuntime,
  buildTerminalCommand,
  parseDiagnostic
} = require("./src/runtime");

const KEYWORDS = [
  ["let", "بگذار"], ["fn", "تابع"], ["if", "اگر"], ["else", "وگرنه"],
  ["while", "تاوقتی"], ["for", "برای"], ["in", "در"], ["return", "بازگردان"],
  ["break", "بشکن"], ["continue", "ادامه"], ["print", "چاپ"], ["true", "درست"],
  ["false", "نادرست"], ["null", "تهی"], ["and", "و"], ["or", "یا"], ["not", "نه"],
  ["try", "تلاش"], ["catch", "بگیر"], ["finally", "درنهایت"], ["throw", "پرتاب"],
  ["import", "وارد"], ["as", "به_عنوان"], ["class", "کلاس"], ["struct", "ساختار"]
];

const BUILTINS = [
  "len", "str", "int", "float", "type", "range", "input", "keys", "values",
  "has", "push", "append", "pop", "remove", "contains", "sum", "min", "max",
  "abs", "round", "sorted", "json_parse", "json_stringify", "sha256",
  "طول", "رشته", "عددصحیح", "عدداعشاری", "نوع", "بازه", "ورودی", "کلیدها",
  "مقدارها", "دارد", "افزودن", "حذف_آخر", "حذف", "جمع", "کمینه", "بیشینه"
];

function isAHMDevDocument(document) {
  return document && (document.languageId === "ahmdev" || document.fileName.endsWith(".ahmdev"));
}

function activate(context) {
  const output = vscode.window.createOutputChannel("AHMDev");
  const diagnostics = vscode.languages.createDiagnosticCollection("ahmdev");
  const status = vscode.window.createStatusBarItem(vscode.StatusBarAlignment.Left,  an => an);
  status.text = "$(play) AHMDev";
  status.tooltip = "Run current AHMDev file (Ctrl+F5)";
  status.command = "ahmdev.runFile";

  const getDocument = async () => {
    let editor = vscode.window.activeTextEditor;
    if (!editor || !isAHMDevDocument(editor.document)) {
      const picked = await vscode.window.showOpenDialog({
        canSelectMany: false,
        openLabel: "Open AHMDev file",
        filters: { "AHMDev source": ["ahmdev"] }
      });
      if (!picked || !picked[0]) return null;
      const document = await vscode.workspace.openTextDocument(picked[0]);
      editor = await vscode.window.showTextDocument(document);
    }
    await editor.document.save();
    return editor.document;
  };

  const getWorkingDirectory = (filePath) => {
    const folder = vscode.workspace.getWorkspaceFolder(vscode.Uri.file(filePath));
    return folder ? folder.uri.fsPath : path.dirname(filePath);
  };

  const prepare = async (document) => {
    const cwd = getWorkingDirectory(document.uri.fsPath);
    const config = vscode.workspace.getConfiguration("ahmdev");
    try {
      return { cwd, runtime: await resolveRuntime(config, cwd) };
    } catch (error) {
      output.appendLine(error.message);
      output.show(true);
      vscode.window.showErrorMessage("AHMDev CLI در دسترس نیست. راهنمای نصب را در خروجی AHMDev ببین.");
      return null;
    }
  };

  const runFile = async () => {
    const document = await getDocument();
    if (!document) return;
    const config = vscode.workspace.getConfiguration("ahmdev");
    if (config.get("clearDiagnosticsOnRun", true)) diagnostics.delete(document.uri);
    const ready = await prepare(document);
    if (!ready) return;
    const terminal = vscode.window.createTerminal({
      name: "AHMDev",
      cwd: ready.cwd
    });
    terminal.show(config.get("showRunTerminal", true));
    terminal.sendText(buildTerminalCommand(ready.runtime, "run", document.uri.fsPath));
    output.appendLine(`Running: ${document.uri.fsPath}`);
    output.appendLine(ready.runtime.versionOutput || "AHMDev CLI ready");
  };

  const checkFile = async () => {
    const document = await getDocument();
    if (!document) return;
    const ready = await prepare(document);
    if (!ready) return;
    output.appendLine(`Checking: ${document.uri.fsPath}`);
    const result = await exec(
      ready.runtime.command,
      [...ready.runtime.prefixArgs, "check", document.uri.fsPath],
      ready.cwd
    );
    const combined = [result.stdout, result.stderr].filter(Boolean).join("\n").trim();
    if (result.code === 0) {
      diagnostics.delete(document.uri);
      output.appendLine(combined || "Syntax is valid.");
      output.show(true);
      vscode.window.showInformationMessage("ساختار برنامهٔ AHMDev معتبر است. ✓");
      return;
    }
    const parsed = parseDiagnostic(combined);
    if (parsed) {
      const range = new vscode.Range(parsed.line, parsed.column, parsed.line, parsed.column + 1);
      diagnostics.set(document.uri, [
        new vscode.Diagnostic(range, parsed.message, vscode.DiagnosticSeverity.Error)
      ]);
    } else {
      diagnostics.delete(document.uri);
    }
    output.appendLine(combined || `AHMDev check failed (exit ${result.code}).`);
    output.show(true);
    vscode.window.showErrorMessage("بررسی AHMDev ناموفق بود. جزئیات در Problems و Output قرار گرفت.");
  };

  context.subscriptions.push(
    output, diagnostics, status,
    vscode.commands.registerCommand("ahmdev.runFile", runFile),
    vscode.commands.registerCommand("ahmdev.checkFile", checkFile),
    vscode.commands.registerCommand("ahmdev.showOutput", () => output.show(true)),
    vscode.commands.registerCommand("ahmdev.selectInterpreter", async () => {
      const choice = await vscode.window.showQuickPick([
        { label: "AHMDev CLI", description: "Use the 'ahm' executable", value: "cli" },
        { label: "Python module", description: "Use 'python -m ahmdev'", value: "python" }
      ], { placeHolder: "Choose how VS Code runs AHMDev" });
      if (!choice) return;
      const config = vscode.workspace.getConfiguration("ahmdev");
      if (choice.value === "python") {
        const value = await vscode.window.showInputBox({
          prompt: "Python executable path",
          value: config.get("pythonPath", "python")
        });
        if (value) await config.update("pythonPath", value, vscode.ConfigurationTarget.Global);
      } else {
        const value = await vscode.window.showInputBox({
          prompt: "AHMDev CLI executable path",
          value: config.get("cliPath", "ahm")
        });
        if (value) await config.update("cliPath", value, vscode.ConfigurationTarget.Global);
      }
      vscode.window.showInformationMessage("تنظیمات اجرای AHMDev ذخیره شد.");
    }),
    vscode.languages.registerCompletionItemProvider("ahmdev", {
      provideCompletionItems() {
        const items = [];
        for (const [english, persian] of KEYWORDS) {
          const item = new vscode.CompletionItem(english, vscode.CompletionItemKind.Keyword);
          item.detail = `AHMDev keyword · ${persian}`;
          items.push(item);
          const fa = new vscode.CompletionItem(persian, vscode.CompletionItemKind.Keyword);
          fa.detail = `کلیدواژهٔ AHMDev · ${english}`;
          items.push(fa);
        }
        for (const name of BUILTINS) {
          const item = new vscode.CompletionItem(name, vscode.CompletionItemKind.Function);
          item.detail = "AHMDev built-in function";
          items.push(item);
        }
        return items;
      }
    }, ".", "_")
  );

  const updateStatus = () => {
    const editor = vscode.window.activeTextEditor;
    if (editor && isAHMDevDocument(editor.document)) status.show();
    else status.hide();
  };
  context.subscriptions.push(vscode.window.onDidChangeActiveTextEditor(updateStatus));
  updateStatus();
}

function deactivate() {}

module.exports = { activate, deactivate };
