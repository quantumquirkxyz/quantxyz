# Benchmark protocol

QuantXYZ benchmarks measure engineering behavior; they do not establish
trading performance, capacity, or alpha.

## Measurement contract

Each artifact records:

- workload and configuration hash;
- source commit SHA;
- Python, platform, machine, processor, and package metadata;
- warmup and repetition counts;
- every elapsed-time sample;
- every traced Python-allocation peak;
- median, p95, standard deviation, and median peak memory.

The runner measures only the supplied callable. Setup should be constructed
before the callable is measured. `tracemalloc` reports traced Python
allocations, not resident set size (RSS).

## Usage

```bash
uv run python scripts/benchmark_backtesting.py \
  --events 1000 --orders 100 --warmups 2 --repetitions 7 \
  --commit-sha "$(git rev-parse HEAD)" \
  --output benchmark-artifact.json
```

`make benchmark` runs the same workload and uses an explicit
`local-uncommitted` marker when Git metadata is unavailable.

## Baselines and regression policy

Baselines must use the same benchmark name and workload. A comparison policy
declares the metric, relative threshold, and minimum sample count. Comparisons
are classified as `informational`, `suspected_regression`,
`confirmed_regression`, or `infrastructure_failure`.

Thresholds are study-specific and require review. CI should collect results on
a stable runner; ordinary pull requests should not be blocked by noisy timing
unless a reviewed baseline and noise policy exist.

## CI policy

The scheduled/manual benchmark workflow is separate from the quality gate. It
collects artifacts and does not authorize production execution or claim a
performance improvement by itself.
