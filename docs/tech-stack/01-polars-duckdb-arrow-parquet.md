# Columnar Quant Data

Pandas is excellent for small, exploratory tables, but a daily research panel
can exceed RAM when every column is materialized as a Python object. Arrow uses
typed, contiguous buffers; Parquet stores those columns in compressed row
groups. Polars can scan them lazily, while DuckDB can query the files without
loading the entire dataset.

```mermaid
flowchart TD
    A[Parquet row groups] --> B[Arrow typed buffers]
    B --> C[Polars lazy plan]
    B --> D[DuckDB SQL]
    C --> E[Filtered research panel]
    D --> E
```

Predicate pushdown means a filter such as `date >= '2025-01-01'` can skip
irrelevant row groups. Projection pushdown means unused columns are never
decoded. These are data-layout advantages, not merely API conveniences.

| Task | pandas | Polars | DuckDB SQL |
|---|---|---|---|
| Read | `read_parquet(path)` | `scan_parquet(path)` | `read_parquet(path)` |
| Filter | `df[df.price > 0]` | `lf.filter(pl.col("price") > 0)` | `WHERE price > 0` |
| Aggregate | `groupby().agg()` | `group_by().agg()` | `GROUP BY` |
| Execution | eager by default | lazy with `collect()` | vectorized SQL |

Zero-copy interoperability is possible when schemas and ownership align, but
crossing into Python object arrays can erase the gain. Keep timestamps explicit,
use stable schemas, and benchmark end-to-end I/O plus computation.
