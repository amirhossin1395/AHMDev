package main

import (
	"bufio"
	"crypto/sha256"
	"encoding/hex"
	"encoding/json"
	"fmt"
	"os"
	"runtime"
	"strconv"
	"sync"
)

type Request struct {
	Op     string      `json:"op"`
	Values []float64   `json:"values,omitempty"`
	Value  string      `json:"value,omitempty"`
}

type Response struct {
	OK      bool        `json:"ok"`
	Result  any         `json:"result,omitempty"`
	Error   string      `json:"error,omitempty"`
	Version string      `json:"version,omitempty"`
}

func parallelSum(values []float64) float64 {
	if len(values) == 0 {
		return 0
	}
	workers := runtime.GOMAXPROCS(0)
	if workers > len(values) {
		workers = len(values)
	}
	chunk := (len(values) + workers - 1) / workers
	results := make(chan float64, workers)
	var wg sync.WaitGroup
	for start := 0; start < len(values); start += chunk {
		end := start + chunk
		if end > len(values) {
			end = len(values)
		}
		part := append([]float64(nil), values[start:end]...)
		wg.Add(1)
		go func() {
			defer wg.Done()
			var sum float64
			for _, value := range part {
				sum += value
			}
			results <- sum
		}()
	}
	wg.Wait()
	close(results)
	var total float64
	for value := range results {
		total += value
	}
	return total
}

func handle(req Request) Response {
	switch req.Op {
	case "version":
		return Response{OK: true, Version: "AHMDev Go runtime 2.14"}
	case "sum":
		var total float64
		for _, value := range req.Values {
			total += value
		}
		return Response{OK: true, Result: total}
	case "parallel_sum":
		return Response{OK: true, Result: parallelSum(req.Values)}
	case "sha256":
		sum := sha256.Sum256([]byte(req.Value))
		return Response{OK: true, Result: hex.EncodeToString(sum[:])}
	case "parse_int":
		value, err := strconv.ParseInt(req.Value, 10, 64)
		if err != nil {
			return Response{OK: false, Error: err.Error()}
		}
		return Response{OK: true, Result: value}
	default:
		return Response{OK: false, Error: fmt.Sprintf("unsupported operation: %s", req.Op)}
	}
}

func main() {
	in := bufio.NewScanner(os.Stdin)
	encoder := json.NewEncoder(os.Stdout)
	for in.Scan() {
		var req Request
		if err := json.Unmarshal(in.Bytes(), &req); err != nil {
			_ = encoder.Encode(Response{OK: false, Error: err.Error()})
			continue
		}
		_ = encoder.Encode(handle(req))
	}
}
