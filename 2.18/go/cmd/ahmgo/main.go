package main

import (
	"bufio"
	"crypto/sha256"
	"encoding/hex"
	"encoding/json"
	"fmt"
	"os"
	"runtime"
	"sort"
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

func parallelMapSquare(values []float64) []float64 {
    output := make([]float64, len(values))
    if len(values) == 0 { return output }
    workers := runtime.GOMAXPROCS(0)
    if workers > len(values) { workers = len(values) }
    type task struct { index int; value float64 }
    tasks := make(chan task)
    var wg sync.WaitGroup
    for worker := 0; worker < workers; worker++ {
        wg.Add(1)
        go func() {
            defer wg.Done()
            for item := range tasks { output[item.index] = item.value * item.value }
        }()
    }
    for index, value := range values { tasks <- task{index: index, value: value} }
    close(tasks)
    wg.Wait()
    return output
}

func numberStats(values []float64) map[string]float64 {
    if len(values) == 0 {
        return map[string]float64{"count": 0, "sum": 0, "min": 0, "max": 0, "mean": 0}
    }
    minValue, maxValue := values[0], values[0]
    var total float64
    for _, value := range values {
        total += value
        if value < minValue { minValue = value }
        if value > maxValue { maxValue = value }
    }
    return map[string]float64{"count": float64(len(values)), "sum": total, "min": minValue, "max": maxValue, "mean": total / float64(len(values))}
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
	case "parallel_map_square":
		if len(req.Values) > 100000 { return Response{OK: false, Error: "too many values"} }
		return Response{OK: true, Result: parallelMapSquare(req.Values)}
	case "stats":
		if len(req.Values) > 100000 { return Response{OK: false, Error: "too many values"} }
		return Response{OK: true, Result: numberStats(req.Values)}
	case "sort_numbers":
		if len(req.Values) > 100000 { return Response{OK: false, Error: "too many values"} }
		values := append([]float64(nil), req.Values...)
		sort.Float64s(values)
		return Response{OK: true, Result: values}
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
