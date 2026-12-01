package main

import (
    "math"
    "testing"
)

func TestParallelSum(t *testing.T) {
    if got := parallelSum([]float64{1, 2, 3, 4}); got != 10 {
        t.Fatalf("parallelSum = %v, want 10", got)
    }
}

func TestParallelMapSquare(t *testing.T) {
    got := parallelMapSquare([]float64{-2, 3, 4})
    want := []float64{4, 9, 16}
    if len(got) != len(want) { t.Fatalf("length = %d, want %d", len(got), len(want)) }
    for i := range want {
        if got[i] != want[i] { t.Fatalf("result[%d] = %v, want %v", i, got[i], want[i]) }
    }
}

func TestNumberStats(t *testing.T) {
    got := numberStats([]float64{2, 4, 6})
    if got["count"] != 3 || got["sum"] != 12 || got["min"] != 2 ||
        got["max"] != 6 || math.Abs(got["mean"]-4) > 1e-12 {
        t.Fatalf("unexpected stats: %#v", got)
    }
}

func TestHandleRejectsOversizedNumericInput(t *testing.T) {
    values := make([]float64, 100001)
    for _, op := range []string{"parallel_map_square", "stats", "sort_numbers"} {
        if response := handle(Request{Op: op, Values: values}); response.OK {
            t.Fatalf("%s accepted oversized input", op)
        }
    }
}
