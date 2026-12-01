const test = require("node:test");
const assert = require("node:assert/strict");
const {
  quoteForShell,
  parseDiagnostic,
  buildTerminalCommand
} = require("../src/runtime");

test("quotes paths safely for POSIX shells", () => {
  assert.equal(quoteForShell("/tmp/a file.ahmdev", "linux"), "'/tmp/a file.ahmdev'");
  assert.equal(quoteForShell("a'b", "linux"), "'a'\\''b'");
});

test("quotes paths safely for Windows PowerShell", () => {
  assert.equal(quoteForShell("C:\\work\\my file.ahmdev", "win32"), "'C:\\work\\my file.ahmdev'");
  assert.equal(quoteForShell("a'b", "win32"), "'a''b'");
});

test("builds CLI and Python fallback commands", () => {
  assert.equal(
    buildTerminalCommand({ command: "ahm", prefixArgs: [] }, "run", "/tmp/hello.ahmdev", "linux"),
    "'ahm' 'run' '/tmp/hello.ahmdev'"
  );
  assert.equal(
    buildTerminalCommand({ command: "python", prefixArgs: ["-m", "ahmdev"] }, "run", "/tmp/hello.ahmdev", "linux"),
    "'python' '-m' 'ahmdev' 'run' '/tmp/hello.ahmdev'"
  );
});

test("parses English and Persian-style line and column diagnostics", () => {
  assert.deepEqual(parseDiagnostic("Error: unexpected token (line 4, column 7)"), {
    line: 3, column: 6, message: "unexpected token"
  });
  assert.deepEqual(parseDiagnostic("خطا / Error: نماد نامعتبر (خط 2, ستون 5)"), {
    line: 1, column: 4, message: "نماد نامعتبر"
  });
  assert.equal(parseDiagnostic("generic process failure"), null);
});
