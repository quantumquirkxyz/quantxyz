# Modern Quant Technology Stack

Quant research is a pipeline, not a notebook in isolation. The durable path is:

```mermaid
flowchart LR
    A[Research: Python and Jupyter] --> B[Data: Arrow and Parquet]
    B --> C[Query: Polars and DuckDB]
    C --> D[Compute: NumPy, Numba, JAX]
    D --> E[Production: Rust/C++ and CI]
```

The research layer optimizes iteration. The columnar layer makes data movement
explicit. The compute layer is selected only after profiling. Production code
adds bounded latency, observability, reproducibility, and risk controls.

## Decision rule

1. Start with clear NumPy or Polars code.
2. Measure memory bandwidth, allocation count, and wall-clock time.
3. Use lazy query plans for filtering and joins before writing custom kernels.
4. JIT only the measured hot loop; use Rust or C++ when ownership, latency, or
   integration requirements justify the boundary.
5. Treat seeds, lockfiles, schemas, and benchmark fixtures as research outputs.

The companion pages cover data layout, high-performance kernels, tick storage,
and reproducible environments.
