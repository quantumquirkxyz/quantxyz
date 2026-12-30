# Time-Series Storage for Quant Research

Storage must match access patterns. Daily panels favor simple Parquet datasets;
billions of ticks require partitioning, compression, schema evolution, and
careful point-in-time reconstruction.

| Format or store | Strength | Main trade-off |
|---|---|---|
| Parquet | portable columnar files | partition design matters |
| HDF5 | mature hierarchical arrays | weaker cloud interoperability |
| Zarr | chunked cloud-native arrays | query layer is external |
| DuckDB | local analytical SQL | not an exchange matching engine |
| ClickHouse | distributed OLAP ingestion | operational complexity |
| kdb+ concepts | time-series joins and vector language | specialized ecosystem |

For ticks, partition by venue and trading date, preserve exchange timestamps
and receive timestamps separately, and retain sequence numbers. A replay should
be able to distinguish a late packet from a genuine market event. For daily
research, partitioning by date and asset class is usually sufficient.

Never overwrite raw data with corrected data. Store immutable raw partitions,
corporate-action adjustments, and a versioned transformation manifest. This
prevents a future backtest from silently using information that was unavailable
at the original decision time.
