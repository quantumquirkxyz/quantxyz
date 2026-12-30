# Choosing the Compute Boundary

Vectorization is the first optimization because NumPy delegates regular
arithmetic to optimized native kernels. Numba is useful when a measured
loop has branch-heavy scalar logic. Rust or C++ is justified when the hot path
needs explicit ownership, predictable latency, or an existing native
ecosystem. JAX and PyTorch are appropriate when automatic differentiation or
accelerators are central to the model.

| Observation | Preferred tool | Reason |
|---|---|---|
| Whole-array arithmetic | NumPy | SIMD-friendly native kernels |
| Branch-heavy numeric loop | Numba | JIT while retaining Python workflow |
| Stable low-latency service boundary | Rust/C++ | explicit memory and deployment contract |
| Differentiable simulation on GPU/TPU | JAX/PyTorch | autodiff and accelerator compilation |

The intuition is cache locality: contiguous arrays let a CPU fetch nearby
values in cache lines, while Python objects require pointer chasing. A faster
kernel cannot repair a bad algorithm, a copied dataset, or a stale benchmark.

Profile before changing languages:

```python
import numpy as np

returns = np.asarray(returns, dtype=np.float64)
volatility = returns.std(axis=0, ddof=1)
```

For a Rust boundary, expose a narrow function with a typed input/output schema
and test it against a reference Python implementation. PyO3 and maturin are
packaging tools, not substitutes for numerical validation. Record compiler,
BLAS, CPU, and GPU versions in benchmark results.
