class AHMDevError(Exception):
    """Base class for AHMDev errors."""

class AHMDevSyntaxError(AHMDevError):
    def __init__(self, message, line=1, column=1):
        self.message, self.line, self.column = message, line, column
        super().__init__(f"{message} (line {line}, column {column})")

class AHMDevRuntimeError(AHMDevError):
    def __init__(self, message, line=1, column=1):
        self.message, self.line, self.column = message, line, column
        super().__init__(f"{message} (line {line}, column {column})")
