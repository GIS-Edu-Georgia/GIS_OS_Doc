# Cloud computing models in GIS
### Discussion material for students

---

## 🎯 Which field does it belong to?

This topic sits at the intersection of several disciplines:

| Field | Connection to the topic |
|---|---|
| **Cloud computing** | the underlying technology field — the SaaS, PaaS, IaaS and FaaS models |
| **GIS / geoinformatics** | storing, processing and publishing spatial data in the cloud |
| **DevOps / SysAdmin** | managing infrastructure, servers, containerization |
| **Software engineering** | developing Web-GIS applications and APIs |
| **Data engineering** | pipelines for large spatial data (DTM, Lidar, orthophotos) |

**In short:** this is **Cloud GIS / GeoIT** — the intersection of geoinformatics and cloud infrastructure.

---

## 👨‍💻 Which profession does it belong to?

| Profession | What they do in this context |
|---|---|
| **GIS Developer / Engineer** | builds Web-GIS, PostGIS + GeoServer + a tile server in the cloud |
| **Cloud / DevOps Engineer** | manages IaaS/PaaS infrastructure, containers, CI/CD |
| **Geospatial Data Engineer** | builds serverless (FaaS) pipelines for data conversion/tiling |
| **Solutions Architect** | chooses the right model (SaaS vs IaaS) for a given task |
| **GIS Analyst** | uses ready-made SaaS tools (ArcGIS Online, Carto) for analysis |

---

## ☁️ Division of responsibility

The models differ in what the **user** manages and what the **provider** manages:

```
On-Premise → IaaS → PaaS → FaaS → SaaS
   more control ──────────────► less control
   less convenience ──────────► more convenience
```

---

## 📦 The models in detail

### 1. SaaS (Software as a Service)
**What it is:** ready-made web tools, with no server administration.

- **Proprietary:** ArcGIS Online, Mapbox Studio, Carto
- **🟢 Open-source alternatives:** **QGIS Cloud**, **GeoNode**, **Kepler.gl**, **uMap** (on OpenStreetMap), a **Felt** alternative with GeoNode
- **When:** when you need to publish maps quickly, dashboards or simple analytics

### 2. IaaS (Infrastructure as a Service)
**What it is:** virtual servers, storage, networking — full control over the OS and the software.

- **Platform:** AWS EC2/S3, GCP, Azure VM (or self-hosting — a Fedora/Ubuntu server)
- **🟢 An open-source GIS stack on a VM:**
  - **Database:** PostGIS (PostgreSQL)
  - **Server:** GeoServer, QGIS Server, MapServer, pygeoapi
  - **Tiles:** Martin, TileServer GL, MapProxy, pg_tileserv
  - **Frontend:** OpenLayers, Leaflet, MapLibre GL
  - **Containers:** Docker / Podman
  - **Reverse proxy:** Caddy, Nginx
- **When:** your own Web-GIS infrastructure, large data (DTM, orthophotos, Lidar)

### 3. PaaS (Platform as a Service)
**What it is:** a platform for developers — the provider manages the infrastructure, you only upload code and data.

- **Proprietary:** Google Earth Engine, Firebase/Heroku GIS API
- **🟢 Open-source alternatives:** **Sentinel Hub / openEO** (open API), **STAC** catalogues, **TiTiler** (for Cloud-Optimized GeoTIFF), **Dask / Datacube** for remote sensing
- **When:** global remote sensing analysis, custom Web-GIS API development

### 4. FaaS (Function as a Service / serverless)
**What it is:** small functions that run only when triggered.

- **Platform:** AWS Lambda, Azure Functions
- **🟢 Open-source serverless:** **OpenFaaS**, **Knative**, **Apache OpenWhisk** — running **GDAL/OGR** conversion, **Fiona/Shapely/GeoPandas** processing, **Rasterio** for rasters
- **When:** automation — conversion when a file is uploaded (GDAL), tile generation, geocoding (Nominatim, Pelias)

### 5. On-Premise
**What it is:** traditional local infrastructure.

- **🟢 A fully open-source stack:** QGIS Desktop + PostGIS + GeoServer + GeoNetwork (metadata) + pgAdmin — all with no licence fees
- **When:** in government agencies with strict security regulations, where data cannot go to the cloud (e.g. NSDI-type geoportals)

---

## ⚖️ Which is better?

| Goal | Best choice |
|---|---|
| Lightweight web maps, quick results | **SaaS** |
| Large-scale Web-GIS, your own GeoServer + PostGIS | **IaaS** |
| Global RS analysis with code | **PaaS** |
| Automation, triggers | **FaaS** |
| Strict security, local data | **On-Premise** |

---

## 🟢 An open-source GIS glossary (the key words in the field)

| Term | What it is |
|---|---|
| **QGIS** | desktop GIS — a free alternative to ArcGIS |
| **PostGIS** | the spatial extension for the PostgreSQL database |
| **GeoServer** | a spatial data server (WMS/WFS/WMTS) |
| **QGIS Server** | publishes QGIS projects directly to the web |
| **MapServer** | another open-source map server (UMN) |
| **pygeoapi** | a Python server for the OGC API standards |
| **OpenLayers** | a powerful web-map library (JS) |
| **Leaflet** | a lightweight, simple web-map library |
| **MapLibre GL** | a vector tile renderer (a fork of Mapbox GL) |
| **GDAL/OGR** | the "Swiss army knife" of spatial data conversion |
| **GeoPandas** | vector analysis in Python (Pandas + geometry) |
| **Rasterio / Shapely / Fiona** | raster / geometry / I/O in Python |
| **Martin / pg_tileserv** | vector tile servers straight from PostGIS |
| **MapProxy / TileServer GL** | tile caching and serving |
| **GeoNode** | a ready-made Web-GIS platform (CMS + GeoServer) |
| **GeoNetwork** | a metadata catalogue (for an SDI) |
| **OpenStreetMap (OSM)** | open, free world map data |
| **Nominatim / Pelias** | open-source geocoding |
| **STAC / COG / GeoParquet** | modern open formats for the cloud |
| **TiTiler** | dynamic tiling for COGs |
| **openEO / Sentinel Hub** | open APIs for remote sensing |
| **OpenFaaS / Knative** | open-source serverless platforms |
| **Docker / Podman** | containerization |
| **Caddy / Nginx** | web server and reverse proxy |

---

## 🌍 Real examples — which model is it?

If you deploy the same map in different ways, you end up with different models:

### 📍 Example 1: a lightweight map on GitHub Pages → **SaaS** (static hosting)

When you put a Leaflet/OpenLayers map with an `index.html` on GitHub Pages:

- GitHub hosts your **static files** — you do not manage a server
- you have no backend and no database — only HTML/JS/CSS + GeoJSON
- GitHub Pages itself is a ready-made service, and your map is a static web app deployed on it

> **Example:** `ezdanapak.github.io/my-map` — GeoJSON + Leaflet, with the data read straight from a file.
> 🟢 Leaflet + GeoJSON/PMTiles + GitHub Pages = completely free, with no backend.

---

### 📍 Example 2: Vercel + GitHub together → **PaaS** (+ FaaS)

Two things work together here:

- **GitHub** = the code repository (source)
- **Vercel** = a PaaS platform that connects to GitHub, builds automatically and hosts

The difference from GitHub Pages:

| | GitHub Pages | Vercel |
|---|---|---|
| Static files | ✅ | ✅ |
| Backend / API (serverless) | ❌ | ✅ |
| Automatic CI/CD (push → deploy) | partial | ✅ full |
| Dynamic apps (React + API) | ❌ | ✅ |

> The infrastructure (server, build, scaling) is managed by Vercel — you only upload code and data. This is the exact definition of **PaaS**.
> Vercel's serverless functions are technically **FaaS** too → Vercel = PaaS + FaaS.

---

### 📍 Example 3: hosting on your own laptop → **On-Premise** (self-hosted)

When you run PostGIS + GeoServer + Martin + Caddy with Podman on a laptop:

- **you manage the whole stack** — the OS, the database, the server, the network, security
- no external provider at all — pure self-hosting
- exposing it with a Cloudflare Tunnel **does not change this** — the infrastructure is still yours; Cloudflare only provides the "tunnel"

> **Example:** an offline-first geoportal (`geoportal.local` via Avahi) — classic On-Premise, even if a laptop plays the role of the "server".
> The difference from IaaS: on IaaS you **rent** a virtual machine from AWS; On-Premise it is **your own physical hardware**.

---

### 📊 Summary table

| Example | Model | Who manages the infrastructure |
|---|---|---|
| A Leaflet map on GitHub Pages | **SaaS** (static hosting) | GitHub |
| Vercel + GitHub (React + API) | **PaaS** (+ FaaS) | Vercel |
| PostGIS + GeoServer on a laptop | **On-Premise** / self-hosted | you |
| The same stack on AWS EC2 | **IaaS** | you (above the OS), AWS (the hardware) |

---

## 💬 Discussion questions for students

1. If a school needs a simple interactive map on its website — which model do you choose, and why?
2. Why can state cadastre data often not go to the cloud?
3. What is the difference between PaaS and IaaS from the point of view of deploying GeoServer?
4. You upload a shapefile and want it converted to GeoJSON automatically — which model will serve you?
5. Which model does Google Earth Engine belong to, and why?
