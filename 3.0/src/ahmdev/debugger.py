"""Interactive statement debugger for AHMDev programs."""
from dataclasses import dataclass


class DebuggerExit(Exception):
    """Raised when the user explicitly quits a debug session."""


@dataclass
class Debugger:
    input_fn: object = input
    output: object = print

    def __post_init__(self):
        self.breakpoints = set()
        self.stepping = True

    def trace(self, node, environment):
        line = node.token.line
        if not self.stepping and line not in self.breakpoints:
            return
        self.output(f"[AHMDev] line {line}: {node.kind}")
        while True:
            try:
                command = self.input_fn("(ahm-debug) ").strip()
            except (EOFError, KeyboardInterrupt):
                self.stepping = False
                return
            if command in ("s", "step", "n", "next", ""):
                self.stepping = True
                return
            if command in ("c", "continue", "cont"):
                self.stepping = False
                return
            if command in ("q", "quit", "exit"):
                raise DebuggerExit()
            if command in ("h", "help", "?"):
                self.output("Commands: s/step, c/continue, b LINE, p NAME, locals, q/quit")
                continue
            if command == "locals":
                visible = {key: value for key, value in environment.items()
                           if not callable(value) and not key.startswith("__")}
                self.output(repr(visible)[:2000])
                continue
            if command.startswith("b ") or command.startswith("break "):
                raw = command.split(maxsplit=1)[1]
                try:
                    target = int(raw)
                    if target < 1:
                        raise ValueError
                    self.breakpoints.add(target)
                    self.output(f"Breakpoint set at line {target}")
                except ValueError:
                    self.output("Breakpoint line must be a positive integer")
                continue
            if command.startswith("p ") or command.startswith("print "):
                name = command.split(maxsplit=1)[1].strip()
                if name in environment:
                    self.output(f"{name} = {repr(environment[name])[:1000]}")
                else:
                    self.output(f"Unknown variable: {name}")
                continue
            self.output("Unknown command. Type 'help' for available commands.")
