# AHMDev Go Runtime

The Go layer is an optional systems/runtime companion for AHMDev 2.14.

It is deliberately small and deterministic: the worker communicates through
newline-delimited JSON on stdin/stdout and exposes only explicit operations.
No arbitrary shell command or source-code execution is provided.

Supported operations:

- `version`
- `sum`
- `parallel_sum` using goroutines and channels
- `parallel_map_square` using a bounded worker pool and indexed result collection
- `stats` for count, sum, min, max and mean
- `sort_numbers` for deterministic numeric sorting
- `sha256`
- `parse_int`

Build:

```bash
go build -o ahmgo ./cmd/ahmgo
```

Then:

```bash
echo '{"op":"parallel_sum","values":[1,2,3,4]}' | ./ahmgo
```

The Python bridge in `src/ahmdev/go_bridge.py` can locate this worker when
`AHMDEV_GO_BINARY` is set or when a local build is available.
