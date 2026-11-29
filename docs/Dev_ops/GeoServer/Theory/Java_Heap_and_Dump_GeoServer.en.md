# Java heap memory and dumps — an in-depth explanation

> **Java | GeoServer | DevOps | memory management**

---

## 📋 Contents

1. [What is heap memory?](#what_is_heap_memory)
2. [JVM memory structure](#jvm_memory_structure)
3. [Inside the heap: generations](#inside_the_heap_generations)
4. [The garbage collector and the heap](#the_garbage_collector_and_the_heap)
5. [Heap parameters: `-Xms` and `-Xmx`](#heap_parameters)
6. [What is a memory dump?](#what_is_a_memory_dump)
7. [Types of dump](#types_of_dump)
8. [GeoServer and heap memory](#geoserver_and_heap_memory)
9. [Configuring the GeoServer heap](#configuring_the_geoserver_heap)
10. [Analysing a GeoServer memory dump](#analysing_a_geoserver_memory_dump)
11. [Out of memory: symptoms and solutions](#out_of_memory_symptoms_and_solutions)
12. [Monitoring and tools](#monitoring_and_tools)

---

## 🧠 What is heap memory?

The **heap** is the **allocated memory area** of the JVM (Java Virtual Machine) where all **objects and arrays** live while a program runs.

```
Computer RAM
┌──────────────────────────────────────────────────┐
│  OS (Linux/Windows)                              │
│  ┌────────────────────────────────────────────┐  │
│  │  JVM process (GeoServer / Tomcat)          │  │
│  │  ┌──────────────┐  ┌────────────────────┐  │  │
│  │  │  HEAP        │  │  NON-HEAP          │  │  │
│  │  │  (objects)   │  │  (code, meta...)   │  │  │
│  │  └──────────────┘  └────────────────────┘  │  │
│  │  ┌──────────────┐                           │  │
│  │  │  Stack       │  (method calls)           │  │
│  │  └──────────────┘                           │  │
│  └────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────┘
```

### Heap vs stack — the main differences

| | **Heap** | **Stack** |
|--|---------|---------|
| **Stores** | objects, class instances | primitives, method call frames |
| **Lifetime** | until GC | until the method returns |
| **Size** | large (configurable) | small, fixed |
| **Speed** | relatively slow | fast |
| **Error** | `OutOfMemoryError` | `StackOverflowError` |
| **Sharing** | shared between threads | separate for each thread |

---

## 🏗️ JVM memory structure

JVM memory is divided into **several parts**:

```
┌─────────────────────────────────────────────────────┐
│                    JVM Memory                        │
│                                                     │
│  ┌──────────────────────────────────────────────┐   │
│  │                  HEAP                         │   │
│  │  ┌─────────────────┐  ┌────────────────────┐ │   │
│  │  │  Young Generation│  │  Old Generation    │ │   │
│  │  │  ┌────┐ ┌─────┐ │  │  (Tenured Space)   │ │   │
│  │  │  │Eden│ │S0,S1│ │  │  long-lived        │ │   │
│  │  │  └────┘ └─────┘ │  │  objects           │ │   │
│  │  └─────────────────┘  └────────────────────┘ │   │
│  └──────────────────────────────────────────────┘   │
│                                                     │
│  ┌──────────────────────────────────────────────┐   │
│  │              NON-HEAP (Metaspace)             │   │
│  │  class metadata, statics, code               │   │
│  └──────────────────────────────────────────────┘   │
│                                                     │
│  ┌────────────────┐   ┌──────────────────────────┐  │
│  │  Stack (Threads)│   │  Code Cache (JIT comp.)  │  │
│  └────────────────┘   └──────────────────────────┘  │
└─────────────────────────────────────────────────────┘
```

---

## 🔬 Inside the heap: generations

Inside, the heap is divided into **"generations"** — this is the basis of GC optimization:

### Young Generation

```
Young Generation
┌──────────────────────────────────────────┐
│                                          │
│   Eden Space          Survivor Spaces    │
│  ┌─────────────┐  ┌──────────┬────────┐ │
│  │ new         │  │  S0      │  S1    │ │
│  │ objects     │→ │(survivor)│(surviv)│ │
│  │ are born    │  │          │        │ │
│  └─────────────┘  └──────────┴────────┘ │
│         ↓ Minor GC (fast)               │
└──────────────────────────────────────────┘
```

- **Eden Space** — every new object is born here
- **Survivor S0 / S1** — objects that survived a Minor GC
- **Minor GC** — fast, frequent, cleans only the Young Generation

### Old Generation (Tenured Space)

- An object that survived Minor GC **N times** → moves to the Old Generation
- **Major GC** (Full GC) — slow, infrequent, cleans the whole heap
- GeoServer's layer cache, catalog and WMS session objects **live here**

### Metaspace (Java 8+)

- Class **structure**, static fields, method bytecode
- **Not part of the heap** — comes directly from OS memory
- In Java 7 it was called **PermGen** (in older GeoServer versions)

---

## ♻️ The garbage collector and the heap

**GC** — the automatic memory manager. It cleans up objects that no longer have any **reference**.

```
object created → in Eden → Minor GC → S0/S1 → Minor GC (N times) → Old Gen → Full GC → removed
```

### GC types in Java

| GC | Flag | Use | GeoServer |
|----|--------|-----------|------------|
| **Serial GC** | `-XX:+UseSerialGC` | small JVMs | ❌ not used |
| **Parallel GC** | `-XX:+UseParallelGC` | throughput | 🔶 older versions |
| **G1 GC** | `-XX:+UseG1GC` | low pause | ✅ the default since Java 9 |
| **ZGC** | `-XX:+UseZGC` | <1ms pause | ✅ Java 17+ |
| **Shenandoah** | `-XX:+UseShenandoahGC` | low latency | ✅ Red Hat JDK |

> 💡 GeoServer 2.24+ with Java 17 → **G1GC or ZGC** — the best combination.

### GC pauses — a problem in GeoServer

During a Full GC the JVM **stops** ("Stop-the-World"):

```
WMS GetMap request → ... → Full GC → ⏸️ the JVM stops for 2-30 seconds → Timeout!
```

That is why **correct heap configuration** is critical.

---

## ⚙️ Heap parameters

### `-Xms` and `-Xmx`

```bash
-Xms<size>   # minimum heap (starting heap size)
-Xmx<size>   # maximum heap (maximum heap size)
```

| Unit | Symbol | Example |
|---------|---------|---------|
| Megabyte | `m` | `-Xms512m` |
| Gigabyte | `g` | `-Xmx4g` |

```bash
# start GeoServer with a 4GB heap
java -Xms512m -Xmx4g -jar geoserver.jar

# or in Tomcat's CATALINA_OPTS
export CATALINA_OPTS="-Xms1g -Xmx4g -XX:+UseG1GC"
```

### Why `-Xms` = `-Xmx`?

```bash
# ✅ recommended in production
-Xms4g -Xmx4g
```

- **Resizing the heap** is a slow operation for the JVM (it requests memory from the OS)
- Equal `-Xms` / `-Xmx` → **the heap is allocated up front** and its size does not change → stable

### Other important JVM flags

```bash
# G1GC — for GeoServer (Java 11+)
-XX:+UseG1GC
-XX:MaxGCPauseMillis=200          # max pause target (ms)
-XX:G1HeapRegionSize=16m          # region size

# Metaspace
-XX:MetaspaceSize=256m            # initial
-XX:MaxMetaspaceSize=512m         # maximum

# GC logging (Java 11+)
-Xlog:gc*:file=/opt/geoserver/logs/gc.log:time,uptime,level,tags

# automatic heap dump on OOM
-XX:+HeapDumpOnOutOfMemoryError
-XX:HeapDumpPath=/opt/geoserver/dumps/
```

---

## 💾 What is a memory dump?

A **memory dump** (heap dump) is a **complete snapshot of the JVM's memory**, which records:

- every object (class, size, references)
- the state of every thread
- the GC roots (which objects are "alive")

```
JVM heap (in RAM)          Heap dump (a file)
┌──────────────┐   dump   ┌──────────────────────┐
│ Object A 4KB │ ───────→ │ heap_dump.hprof       │
│ Object B 2MB │          │ (binary format)       │
│ Object C 1KB │          │ size: ≈ 1:1 with heap │
│ ...          │          │ e.g. 4GB heap → 4GB  │
└──────────────┘          └──────────────────────┘
```

---

## 📂 Types of dump

### 1. Heap dump (`.hprof`)

A snapshot of **every object** in memory.

```bash
# by hand — from a running JVM (the PID is needed)
jmap -dump:format=b,file=/tmp/heap.hprof <PID>

# or with jcmd (Java 9+, recommended)
jcmd <PID> GC.heap_dump /tmp/heap.hprof

# automatically on OOM (JVM flags)
-XX:+HeapDumpOnOutOfMemoryError
-XX:HeapDumpPath=/opt/geoserver/dumps/heap_dump.hprof
```

### 2. Thread dump

The **stack trace of every thread** — who is doing what at this moment.

```bash
# with jstack
jstack <PID> > /tmp/thread_dump.txt

# with jcmd
jcmd <PID> Thread.print > /tmp/thread_dump.txt

# with a kill signal (Linux)
kill -3 <PID>    # → goes to stdout
```

```
# an example thread dump
"http-nio-8080-exec-1" #25 daemon prio=5 os_prio=0
   java.lang.Thread.State: WAITING (parking)
        at sun.misc.Unsafe.park(Native Method)
        at org.geoserver.wms.GetMapRequest.execute(GetMapRequest.java:142)
        ...
```

### 3. Core dump

An OS-level **snapshot of the whole process** — when the JVM crashes.

```bash
# automatically on a JVM crash
-XX:+CreateCoredumpOnCrash

# the crash file on Linux
/proc/sys/kernel/core_pattern
```

### 4. GC log

**The history of garbage collection** — how the heap changes over time.

```bash
# Java 11+
-Xlog:gc*:file=/logs/gc.log:time,uptime,level,tags:filecount=5,filesize=20m
```

```
# an example GC log
[2025-01-15T10:23:41.123+0000] GC(142) Pause Young (Normal) (G1 Evacuation Pause)
[2025-01-15T10:23:41.123+0000] GC(142)   Eden regions: 150→0(150)
[2025-01-15T10:23:41.123+0000] GC(142)   Heap: 2048M(4096M)->1024M(4096M)
[2025-01-15T10:23:41.187+0000] GC(142) Pause Young (Normal) 64ms
```

---

## 🗺️ GeoServer and heap memory

GeoServer is a **Java web application** — it runs inside Tomcat or Jetty. That is why managing the heap is **critical** for its stability.

### What uses GeoServer's heap

```
GeoServer Heap
┌──────────────────────────────────────────────────┐
│                                                  │
│  ┌───────────────┐  Feature Cache                │
│  │  Layer Catalog│  (WFS GetFeature results)     │
│  │  (~50-200MB)  │                               │
│  └───────────────┘  ┌──────────────────────────┐ │
│                     │ GeoWebCache Tile Buffer   │ │
│  ┌───────────────┐  │ (~100MB - 2GB)            │ │
│  │  WMS Rendering│  └──────────────────────────┘ │
│  │  Buffers      │                               │
│  │  (~200-500MB) │  ┌──────────────────────────┐ │
│  └───────────────┘  │ PostGIS Connection Pool   │ │
│                     │ Query Results (~100MB+)   │ │
│  ┌───────────────┐  └──────────────────────────┘ │
│  │  SLD Style    │                               │
│  │  Cache        │  ┌──────────────────────────┐ │
│  │  (~20-100MB)  │  │ HTTP Session Objects      │ │
│  └───────────────┘  │ (user sessions)           │ │
│                     └──────────────────────────┘ │
└──────────────────────────────────────────────────┘
```

### GeoServer's heap requirements

| Scenario | Minimum | Recommended |
|---------|---------|--------------|
| Development / testing | 512MB | 1GB |
| Small production | 1GB | 2GB |
| Medium production | 2GB | 4GB |
| Heavy load / many layers | 4GB | 8GB+ |
| GeoServer cluster (per node) | 2GB | 4-8GB |

> ⚠️ **Important:** `-Xmx` **must not exceed** **50-60%** of the server's RAM — the OS and other processes need memory too.

---

## ⚙️ Configuring the GeoServer heap

### Tomcat — `setenv.sh` (Linux)

```bash
# /opt/tomcat/bin/setenv.sh

export JAVA_OPTS="\
  -server \
  -Xms2g \
  -Xmx4g \
  -XX:+UseG1GC \
  -XX:MaxGCPauseMillis=200 \
  -XX:G1HeapRegionSize=16m \
  -XX:MetaspaceSize=256m \
  -XX:MaxMetaspaceSize=512m \
  -XX:+HeapDumpOnOutOfMemoryError \
  -XX:HeapDumpPath=/opt/geoserver/dumps/ \
  -Xlog:gc*:file=/opt/geoserver/logs/gc.log:time,uptime:filecount=5,filesize=20m \
  -DGEOSERVER_DATA_DIR=/opt/geoserver/data_dir"
```

### Tomcat — `setenv.bat` (Windows)

```batch
:: C:\tomcat\bin\setenv.bat

set JAVA_OPTS=-server ^
  -Xms2g ^
  -Xmx4g ^
  -XX:+UseG1GC ^
  -XX:MaxGCPauseMillis=200 ^
  -XX:+HeapDumpOnOutOfMemoryError ^
  -XX:HeapDumpPath=C:\geoserver\dumps\ ^
  -DGEOSERVER_DATA_DIR=C:\geoserver\data_dir
```

### Docker / Podman

```yaml
# docker-compose.yml / podman-compose.yml
services:
  geoserver:
    image: kartoza/geoserver:2.24.0
    environment:
      INITIAL_MEMORY: "2G"
      MAXIMUM_MEMORY: "4G"
      JAVA_OPTS: >-
        -XX:+UseG1GC
        -XX:MaxGCPauseMillis=200
        -XX:+HeapDumpOnOutOfMemoryError
        -XX:HeapDumpPath=/opt/geoserver/dumps/
    volumes:
      - ./dumps:/opt/geoserver/dumps
```

### From the GeoServer web UI

```
GeoServer Admin → Server → JVM → Memory Usage
                              → there is no option to change the heap
                              → it is for viewing only
```

> 💡 The heap cannot be changed from the web UI — **JVM flags** are required.

---

## 🔍 Analysing a GeoServer memory dump

### Taking a heap dump from a running GeoServer

```bash
# 1. find GeoServer's PID
ps aux | grep geoserver
# or
jps -l | grep -i tomcat

# 2. heap dump
jcmd 12345 GC.heap_dump /tmp/geoserver_heap.hprof

# 3. check the file size (≈ the heap size)
ls -lh /tmp/geoserver_heap.hprof
# → 3.8G  (for a 4G heap)
```

### Analysing a heap dump — Eclipse MAT

The **Eclipse Memory Analyzer Tool (MAT)** is the most widely used tool:

```bash
# open MAT
./MemoryAnalyzer /tmp/geoserver_heap.hprof
```

**What to look for in MAT:**

```
Leak Suspects Report → "One instance of org.geoserver.catalog.impl..."
                         retained: 2.1 GB (52% of heap)

Dominator Tree → the largest objects
  → org.geoserver.wms.map.RenderedImageMapResponse  1.2GB
  → org.geowebcache.layer.TileLayerDispatcher       800MB

Histogram → by class
  → byte[]              2,450,000 instances   1.8GB
  → char[]                120,000 instances   400MB
  → RenderedImage[]         3,200 instances   600MB
```

### Common memory leaks in GeoServer

```
problem → cause → solution

1. WMS rendering buffer leak
   → large GetMap requests (high resolution)
   → limit it: maxRequestMemory in the GeoServer config

2. GeoWebCache tile cache
   → tiles stored in the heap (instead of on disk)
   → move them: gwc-gs.xml → diskQuota

3. PostGIS feature iterator left open
   → a transaction/iterator that is never closed
   → try-finally or try-with-resources

4. SLD style rendering
   → complex SLD + many layers → the heap fills up
   → simplify the SLD, use scale denominators

5. Catalog XML parsing
   → many layers → catalog objects in Old Gen
   → use a PostgreSQL catalog (JDBCConfig)
```

---

## 🚨 Out of memory: symptoms and solutions

### Symptoms

```
GeoServer log:
java.lang.OutOfMemoryError: Java heap space
    at java.awt.image.DataBufferByte.<init>(DataBufferByte.java:75)
    at org.geoserver.wms.map.RenderedImageMapResponse...

or:
java.lang.OutOfMemoryError: GC overhead limit exceeded
    (GC spends >98% of the time and frees only <2% of memory)

or:
java.lang.OutOfMemoryError: Metaspace
    (Metaspace is full — too many classes loaded)
```

### Diagnosis

```bash
# 1. follow the GeoServer log
tail -f /opt/geoserver/logs/geoserver.log | grep -i "OutOfMemory\|heap\|GC"

# 2. JVM heap statistics while running
jstat -gcutil <PID> 5000
# output:
# S0    S1    E     O     M     CCS  YGC  YGCT  FGC  FGCT  CGC  CGCT   GCT
# 0.00  85.3  72.1  91.4  95.2  89.1  142  4.231   8  12.45   -    -   16.68

# O=91.4% → the Old Generation is 91% full → a Full GC is coming!

# 3. real-time heap monitoring
jcmd <PID> VM.native_memory summary
```

### Solutions

```bash
# ✅ 1. increase the heap
-Xmx4g → -Xmx8g

# ✅ 2. switch to G1GC
-XX:+UseG1GC -XX:MaxGCPauseMillis=200

# ✅ 3. GeoWebCache disk quota
# gwc-gs.xml:
<diskQuota>
  <enabled>true</enabled>
  <cacheSize>10</cacheSize>
  <cacheMode>Least Frequently Used</cacheMode>
</diskQuota>

# ✅ 4. limit WMS requests
# web.xml or GeoServer Admin:
maxRequestMemory = 65536  # KB (64MB per request)

# ✅ 5. PostGIS pagination
# for large layers: max features = 10000

# ✅ 6. GeoServer restart schedule (cron)
0 3 * * * systemctl restart tomcat  # every night at 03:00
```

---

## 📊 Monitoring and tools

### Built-in JVM tools

```bash
# jps — list of JVM processes
jps -l
# → 12345 org.apache.catalina.startup.Bootstrap

# jstat — GC statistics (real time)
jstat -gcutil 12345 2000    # every 2 seconds

# jmap — heap info
jmap -heap 12345            # heap configuration
jmap -histo 12345 | head -30  # class histogram

# jcmd — everything in one place (Java 9+)
jcmd 12345 help             # list of commands
jcmd 12345 VM.flags         # JVM flags
jcmd 12345 GC.run           # run GC by hand
jcmd 12345 GC.heap_info     # heap info
```

### Graphical tools

| Tool | Purpose | Use |
|------------|------------|-----------|
| **VisualVM** | real-time heap + threads + CPU | development |
| **Eclipse MAT** | heap dump analysis, leak suspects | investigating OOM |
| **JConsole** | JMX monitoring | basic monitoring |
| **GCViewer** | GC log visualization | performance tuning |
| **Grafana + JMX Exporter** | production monitoring | DevOps/SRE |
| **Prometheus JMX** | metrics scraping | container environments |

### GeoServer + Prometheus (Docker)

```yaml
# docker-compose.yml
services:
  geoserver:
    image: kartoza/geoserver:2.24.0
    environment:
      JAVA_OPTS: >-
        -Xms2g -Xmx4g
        -XX:+UseG1GC
        -javaagent:/opt/jmx_exporter.jar=9090:/opt/jmx_config.yml

  prometheus:
    image: prom/prometheus
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml

  grafana:
    image: grafana/grafana
    ports:
      - "3000:3000"
```

```yaml
# prometheus.yml
scrape_configs:
  - job_name: 'geoserver_jvm'
    static_configs:
      - targets: ['geoserver:9090']
```

**On the Grafana dashboard:**

```
JVM Heap Used       → alert if > 85%
GC Pause Time       → alert if > 500ms
Old Gen Usage       → alert if > 90%
Thread Count        → alert if > 200
```

---

## 📌 Summary

```
HEAP
 └── Young Gen (Eden + S0/S1)   → new objects, Minor GC
 └── Old Gen (Tenured)          → long-lived, Full GC
 └── Metaspace                  → classes, statics

DUMP
 ├── Heap dump (.hprof)         → OOM diagnosis, analysis with MAT
 ├── Thread dump (.txt)         → deadlock and performance investigation
 ├── GC log                     → analysing GC behaviour over time
 └── Core dump                  → investigating a JVM crash

GEOSERVER
 ├── -Xmx         → the heap limit (at most 60% of RAM)
 ├── G1GC         → a low-pause GC (Java 11+)
 ├── HeapDumpOnOutOfMemoryError → automatic dump on OOM
 ├── GeoWebCache diskQuota      → the tile cache outside the heap
 └── maxRequestMemory           → limiting WMS requests
```

---

## 📚 Resources used

- [Oracle JVM Tuning Guide](https://docs.oracle.com/en/java/javase/17/gctuning/)
- [GeoServer Production Considerations](https://docs.geoserver.org/stable/en/user/production/index.html)
- [Eclipse Memory Analyzer (MAT)](https://eclipse.dev/mat/)
- [GCViewer](https://github.com/chewiebug/GCViewer)
- [Prometheus JMX Exporter](https://github.com/prometheus/jmx_exporter)
