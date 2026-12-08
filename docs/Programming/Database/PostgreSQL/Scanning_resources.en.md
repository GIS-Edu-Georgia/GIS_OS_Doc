# PostgreSQL Data Scans — practical documentation

> This sketch briefly and in a structured way explains the most important kinds of data reading (scans) in PostgreSQL, how the planner chooses between them, which parameters influence it, how to tune them and how to read `EXPLAIN`/`EXPLAIN ANALYZE` results. Diagrams (Mermaid) are included to visualise the concepts.

---

## Visual overview (cheat sheet)



**Legend:**

- **Sequential Scan** — reads the table's blocks one after another.
- **Index Scan** — finds the TIDs through the index → a random heap lookup for each hit.
- **Bitmap Index Scan → Bitmap Heap Scan** — builds a bitmap from the index(es), then reads the heap in batches.
- **Parallel Scan** — several workers read portions; the results are collected in **Gather**.
- **Parallel Index Scan** — index-based retrieval in parallel (with limitations; rare in practice).
- **Index‑Only Scan** — every needed column is in the index and the blocks are all‑visible → no heap lookup is done.

---

## 1) A quick overview
To fetch rows from a table, PostgreSQL uses these main scan strategies:

- **Sequential Scan (Seq Scan)** — reads every block of the table one after another.
- **Index Scan** — looks up through the index, then fetches the matching heap rows.
- **Index‑Only Scan (IOS)** — reads only from the index, if the **Visibility Map** allows it.
- **Bitmap Index Scan + Bitmap Heap Scan** — efficiently fetches many matching tuples in batches.
- **TID Scan (ctid)** — access directly by physical address.
- **Parallel** variants — parallel Seq/Bitmap plans for large tables.

### The planner's choice, very briefly
- On small tables or with a broad filter → often a **Seq Scan**.
- On very selective WHERE/join conditions → an **Index Scan** or **IOS**.
- At "intermediate" selectivity or with multiple conditions → **Bitmap** plans.
- If you know only a few specific `ctid`s → a **TID Scan**.

---

## 2) Heap, page and visibility (very brief basics)
A PostgreSQL table stores its rows in a **heap** file (8KB blocks). Each row has a physical address `ctid = (block, offset)`. Visibility (MVCC) is computed from the transaction snapshot; the **Visibility Map (VM)** marks the blocks where every row is visible (all‑visible) — this is needed for an **Index‑Only Scan** to avoid going to the heap.

```mermaid
flowchart LR
  A[Query] --> B{Optimizer/Planner}
  B -->|stats, costs| C[Execution Plan]
  C --> D[Buffer Manager]
  D -->|read| E[(Shared Buffers)]
  E -->|hit/miss| F[(OS Page Cache)]
  F -->|miss| G[(Disk)]
```

---

## 3) Sequential Scan
Every block is read in order. The *per‑tuple* cost is cheap, but it also reads a lot that is not needed.

**When it is better:**

- small tables, or the `WHERE` filters practically nothing.
- a large part of the table is needed anyway (e.g. `SELECT COUNT(*)` without an index).

```sql
EXPLAIN ANALYZE
SELECT * FROM orders WHERE created_at >= now() - interval '7 days';
```

```mermaid
flowchart LR
  A[Seq Scan] --> B[Block 0]
  A --> C[Block 1]
  A --> D[Block 2]
  A --> E[...]
```

**Cost drivers:** `seq_page_cost`, the effective cache.

---

## 4) Index Scan
The planner uses the index to find the matching keys, then for each hit it goes to the heap (random I/O), checks MVCC visibility and returns the row.

**When it is better:** very selective conditions, an `ORDER BY` compatible with the index order, a small `LIMIT`.

```sql
CREATE INDEX ON orders (customer_id, created_at);
EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE customer_id = 42
ORDER BY created_at DESC
LIMIT 10;
```

```mermaid
sequenceDiagram
  participant Q as Query
  participant IDX as B‑Tree Index
  participant HP as Heap
  Q->>IDX: locate matching keys
  IDX-->>Q: tids (ctid list)
  Q->>HP: fetch rows via tids
  HP-->>Q: visible tuples
```

**Cost drivers:** `random_page_cost`, selectivity statistics, clustering correlation (`pg_statistic.correlation`).

---

## 5) Index‑Only Scan (IOS)
If the requested columns are entirely in the index **and** the matching blocks are **all‑visible in the VM**, the executor does not have to go to the heap.

**The benefit:** much less I/O + better cache locality.

```sql
-- Covering index: every needed column is in the index
CREATE INDEX CONCURRENTLY idx_orders_cov
  ON orders (customer_id, created_at) INCLUDE (status, amount);

EXPLAIN ANALYZE
SELECT customer_id, created_at, status, amount
FROM orders
WHERE customer_id = 42;
```

```mermaid
flowchart LR
  A[Index‑Only Scan]
  A --> B[Read leaf pages]
  B --> C[Check Visibility Map]
  C -->|all-visible| D[Return from index]
  C -->|not all-visible| E[Fallback to heap lookup]
```

**Practical tips:**

- use `INCLUDE` to make the index "covering".
- keep **vacuum** and **autovacuum** running, so that the Visibility Map stays up to date.

---

## 6) Bitmap Index Scan + Bitmap Heap Scan
The index produces a **bitmap** (which offsets in which blocks we are interested in). Then the **Bitmap Heap Scan** visits the blocks in batches (I/O batching). This is good when there are many hits, but not "all of them".

```sql
EXPLAIN ANALYZE
SELECT *
FROM events
WHERE kind IN ('click','view')
  AND created_at >= date_trunc('day', now()) - interval '30 days';
```

```mermaid
flowchart LR
  A[Bitmap Index Scan (idx_kind)] --> B[(Bitmap)]
  C[Bitmap Index Scan (idx_created_at)] --> B
  B --> D[Bitmap Heap Scan → batched page reads]
```

**Cost drivers:** `work_mem` (for the size of the bitmap), the number/sparseness of the hits, combining multiple indexes.

---

## 7) TID Scan (ctid)
If you know specific physical addresses (`ctid`), you can fetch the rows directly. Rarely done by hand; more often an internal planner decision.

```sql
-- Example: ctids obtained beforehand, in a temporary table
SELECT *
FROM big_table b
JOIN tmp_ctids t ON b.ctid = t.ctid;
```

---

## 8) Parallel plans
- **Parallel Seq Scan** — large tables, low selectivity.
- **Parallel Bitmap Heap Scan** — when the bitmap is large/medium-sized.

```sql
SET max_parallel_workers_per_gather = 4;
EXPLAIN ANALYZE
SELECT count(*) FROM fact_logs WHERE ts >= now() - interval '3 days';
```

```mermaid
flowchart LR
  A[Gather] --> B[Worker 1: page range]
  A --> C[Worker 2: page range]
  A --> D[Worker 3: page range]
  A --> E[Worker 4: page range]
```

> Note: support for a parallel Index Scan is limited and depends on the index type/version; in practice it is relatively rare. The most efficient parallel plans are often the Seq/Bitmap variants.

---

## 9) How the planner chooses

```mermaid
flowchart TD
  Q[Query + Stats] --> S{Predicate selectivity?}
  S -->|highly selective| IS[Index Scan]
  S -->|medium| BM[Bitmap Scan]
  S -->|low| SEQ[Seq Scan]
  IS --> O{Covered by index?}
  O -->|yes & all-visible| IOS[Index‑Only Scan]
  O -->|no| H[Heap lookups]
```

The main metrics/parameters:

- **Statistics:** `ANALYZE`, `default_statistics_target`, histograms/MCV.
- **Switches:** `enable_seqscan`, `enable_indexscan`, `enable_bitmapscan` (temporarily, for tuning/diagnostics).
- **Costs:** `random_page_cost`, `seq_page_cost`, `cpu_tuple_cost`, `cpu_index_tuple_cost`.
- **Cache:** `effective_cache_size` (tells the planner how much is available through the cache).
- **Correlation:** if the table is correlated with the index order, random I/O effectively becomes more sequential (see `pg_stats.correlation`).

---

## 10) Practical `EXPLAIN` examples

### 10.1) A selective filter → Index Scan
```sql
EXPLAIN (ANALYZE, BUFFERS)
SELECT * FROM users WHERE email = 'a@b.c';
```
The likely plan: `Index Scan using users_email_key on users ...` + few heap hits.

### 10.2) Many hits → Bitmap
```sql
EXPLAIN (ANALYZE, BUFFERS)
SELECT * FROM orders WHERE status IN ('paid','shipped');
```
The likely plan: `Bitmap Index Scan` + `Bitmap Heap Scan`, with high shared read/heap hit batching.

### 10.3) Covering → Index‑Only
```sql
EXPLAIN (ANALYZE, BUFFERS)
SELECT order_id, created_at FROM orders WHERE customer_id = 42;
```
The likely plan: `Index Only Scan using ...` and `Heap Fetches: 0` if the VM is all‑visible.

---

## 11) Tuning tips
- **Create the right indexes:** filters, join keys, sorting keys; consider `INCLUDE`.
- **The order of multi‑column indexes:** order the columns by selectivity/filters/sorting.
- **The "right" random_page_cost:** 1.1–1.5 on SSD, higher on HDD. Test it.
- **`effective_cache_size`:** bring it close to the system's real OS cache.
- **`work_mem`:** raising it helps Bitmap/Sort/Hash operations, but it applies per node; be careful!
- **Automatic maintenance:** `autovacuum`, `vacuum freeze`, `reindex` (rarely), `CLUSTER` or `pg_repack` to raise the correlation.

---

## 12) Diagnosing problems (checklist)
- `EXPLAIN (ANALYZE, BUFFERS, VERBOSE)` — look at the real times, rows, loops.
- Estimates are off? → improve the statistics (`ANALYZE`, raise `default_statistics_target`).
- High Heap Fetches on an IOS? → check the Visibility Map (`VACUUM`/`ANALYZE`).
- Many random reads on an Index Scan? → consider `CLUSTER` on the index or a `pg_repack` reorder.
- Multiple conditions and many hits? → encourage a Bitmap plan (`enable_indexscan=off` for testing).
- Throttling on large tables? → `max_parallel_workers_per_gather`, `maintenance_work_mem` (VACUUM).

---

## 13) Useful views/extensions
- `pg_stat_user_tables`, `pg_stat_all_indexes` — I/O/scan counters.
- `pg_statio_user_tables`, `pg_statio_user_indexes` — block-level statistics.
- `pg_buffercache` (extension) — which blocks are in the cache.
- `auto_explain` — logging the plans of slow queries.

---

## 14) Quick recipes
- **A small lookup called often:** a `PRIMARY KEY`/`UNIQUE` index + IOS.
- **Range queries on time:** a `(ts)` btree, or BRIN on very large, monotonic tables.
- **Many flags/categories:** separate indexes + a Bitmap combination.
- **Reporting COUNT(*) on a huge table:** `approx_count_distinct`/HyperLogLog? Or materialized summary tables.

---

## 15) A short "FAQ"
- **Why does it do a Seq Scan instead of using the index?** — Either it is not selective, or the statistics are off, or the cache/cost parameters push the planner towards Seq.
- **Why is it not Index‑Only?** — The index does not "cover" every column, or the VM is not all‑visible.
- **What other indexes are there?** — B‑Tree (the default), Hash, GIN, GiST, SP‑GiST, BRIN — the choice depends on the operators/the nature of the data.

---

_This document is meant as a practical guide. If you wish, I can add a detailed discussion of specific `EXPLAIN ANALYZE` logs and indexing recommendations for your schema._
