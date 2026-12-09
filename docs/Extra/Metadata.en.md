# Metadata: Standards, Formats and Licenses

!!! abstract "What you will learn"
    - What metadata is and why it is an integral part of spatial data
    - What **ISO 19115**, **INSPIRE**, **NATIONAL** and **GEMET – INSPIRE** mean and who created them
    - Which formats datasets are published in, and why
    - What "other restrictions", "license", "intellectual property rights" and "copyright" mean
    - Which **Creative Commons** licenses exist
    - How metadata is written in open source GIS (QGIS, GeoNetwork, pycsw)

!!! info "Source"
    Statistics are taken from the statistics page of Georgia's National Spatial Data Infrastructure (NSDI):
    [nsdi.gov.ge/en/statistics](https://nsdi.gov.ge/en/statistics) (filter: "All", viewed 2026-12-09).
    The numbers change over time, so open the original page for current figures.

---

## 1. What is metadata?

**Metadata** is "data about data". It answers these questions:

| Question | Metadata element |
|---|---|
| **What is it?** | Title, abstract, topic category |
| **Who created it?** | Organization, contact person, role (owner, publisher...) |
| **When?** | Creation, publication and update dates |
| **Where?** | Geographic extent (bounding box), coordinate reference system (CRS) |
| **How reliable is it?** | Lineage, accuracy, scale |
| **What format is it in?** | Format, download link, service |
| **What rights apply?** | License, access and use restrictions |

Without metadata a layer is just a file: we do not know who owns it, how current it is or whether we may use it.
That is why national geoportals ([nsdi.gov.ge](https://nsdi.gov.ge)) publish data in a **catalogue** as metadata records.

---

## 2. Thematic classification schemes

On the NSDI statistics page, published resources are grouped by **themes and categories**. Four schemes appear:

```
ISO 19115   |   INSPIRE   |   NATIONAL   |   GEMET – INSPIRE
```

### 2.1 ISO 19115

- **What it is:** the international standard for geographic information metadata.
- **Who created it:** **ISO/TC 211** (*Geographic information / Geomatics*), the technical committee of the International Organization for Standardization that develops geospatial standards. First edition: 2003; current: **ISO 19115-1:2014**.
- **What it defines:** the structure of a metadata record (which elements are mandatory, how constraints, quality and distribution are described).
- **Topic category** (`MD_TopicCategoryCode`): a short, general list of about 20 values, for example `farming`, `biota`, `boundaries`, `inlandWaters`, `elevation`, `environment`, `planningCadastre`, `transportation`.
- **XML encoding:** ISO 19139 (older), ISO 19115-3 (newer).
- **Related standards:** ISO 19110 (feature catalogues), ISO 19157 (data quality), ISO 19119 (services).

### 2.2 INSPIRE

- **What it is:** the European Union directive **2007/2/EC** (*Infrastructure for Spatial Information in the European Community*).
- **Who created it:** the European Parliament and the Council of the EU. The technical side is coordinated by the European Commission's **JRC** (*Joint Research Centre*); the environmental side by the **EEA** (European Environment Agency).
- **What it defines:** 34 spatial data themes in three annexes (**Annex I, II, III**), for example *Cadastral Parcels*, *Hydrography*, *Protected Sites*, *Land Use*, *Elevation*.
- **Metadata:** Regulation No 1205/2008 and the "Technical Guidelines for Metadata", a profile built on ISO 19115/19119. It makes, for example, the **INSPIRE theme**, **conformity** and **constraints** mandatory.
- **Why it matters here:** under the Association Agreement with the EU, Georgia builds its national infrastructure to be compatible with INSPIRE.

### 2.3 NATIONAL

- **What it is:** a national list of thematic categories reflecting the country's needs (for example, areas that do not fit neatly into the 34 INSPIRE themes).
- **Who defines it:** the body managing the National Spatial Data Infrastructure (NSDI) together with the data-owning entities.

!!! warning "Please verify"
    The exact content of the national list and its legal basis should be checked on [nsdi.gov.ge](https://nsdi.gov.ge).
    This page only describes the purpose of the scheme.

### 2.4 GEMET – INSPIRE

- **GEMET** = *GEneral Multilingual Environmental Thesaurus*.
- **Who created it:** the **EEA** (European Environment Agency) within **EIONET**, with the involvement of a European Topic Centre (ETC).
- **GEMET – INSPIRE** is the part of GEMET that reflects the INSPIRE themes. It is used as a **controlled vocabulary** for keywords: one term, one meaning, in many languages (Georgian included, where a translation is available).
- **Why:** so two organizations describe the same topic with the same word and a search finds all results.

??? tip "At a glance"
    | Scheme | Creator | Scope | Purpose |
    |---|---|---|---|
    | ISO 19115 | ISO/TC 211 | Worldwide | Metadata structure + general topic categories |
    | INSPIRE | European Union (EC, JRC, EEA) | Europe | 34 themes, metadata profile |
    | NATIONAL | National NSDI | Georgia | Local thematic grouping |
    | GEMET – INSPIRE | EEA / EIONET | Europe | Multilingual keywords |

---

## 3. Datasets by format

Datasets on NSDI are published in these formats:

| Format | What it is | Creator / standard | Open? |
|---|---|---|---|
| **ESRI Shapefile** (`.shp`, `.shx`, `.dbf`, `.prj`) | Vector format made of several files | Esri (de facto standard, ~1990s) | Partly (specification is public) |
| **GML** | XML-based geographic markup language | **OGC** and **ISO 19136** | Yes |
| **KML** | XML format for visualization (Google Earth) | Keyhole → Google; **OGC** standard since 2008 | Yes |
| **KMZ** | Zipped KML | Same | Yes |
| **CSV** | Plain-text table (with X, Y or WKT columns) | RFC 4180 | Yes |
| **ESRI Personal Geodatabase** (`.mdb`) | Microsoft Access-based database | Esri | No (legacy, tied to Windows) |
| **ESRI File Geodatabase** (`.gdb`) | Folder-based database | Esri | No (readable via GDAL) |
| **GeoJSON (ZIP)** | JSON-based vector format | **IETF RFC 7946** (2016) | Yes |

### Why so many formats, and who asks for what?

- **GIS professionals** (QGIS/ArcGIS) usually ask for **Shapefile** or **Geodatabase**, the most widespread exchange formats.
- **Web developers** choose **GeoJSON**, which works directly in the browser (Leaflet, MapLibre).
- **INSPIRE** requires **GML** because it is open and preserves the schema and attribute structure.
- **Non-specialists** and **journalists** use **CSV** (Excel) or **KML/KMZ** (Google Earth).
- **Open data principle:** an open, non-proprietary format is recommended so that any software can read the data.

!!! tip "Practical advice"
    Shapefile has limits: field names up to **10 characters**, file size up to **2 GB**, and Georgian text needs correct encoding (`UTF-8`, `.cpg`). For new projects prefer **GeoPackage** (`.gpkg`, an OGC standard), which is a single file and has none of these limits.

!!! note "Number of datasets per format"
    The format distribution is shown as a chart on the page. For exact numbers open
    [Statistics → Datasets](https://nsdi.gov.ge/en/statistics) and choose a year in the filter.

---

## 4. Published metadata statistics

According to the statistics page (all years):

| Indicator | Value |
|---|---|
| Resource type | **96 datasets** (77.4%) and **28 services** (22.6%) |
| Status | **166 published** (58.9%) and **116 to be published** (41.1%) |
| Datasets supported by a download service | **61 / 96** (64%) |
| Users registered in the metadata editor | 29 |
| Network service usage | Search: **279,630**, View: **241,953**, Download: **9,327** |

The most active entity is the **National Agency of Public Registry** (398,983 interactions), followed by the
**National Agency for Cultural Heritage Preservation** (18,440), the **Ministry of Environmental Protection and Agriculture** (11,641),
the **National Wine Agency** (7,874) and the **Agency of Protected Areas** (5,981).

The number of published metadata records per entity is shown on an interactive chart:
[nsdi.gov.ge/en/statistics](https://nsdi.gov.ge/en/statistics) → **Metadata**.

---

## 5. Metadata formats (especially in open source GIS)

Metadata can be stored in different forms:

| Format | Description | Where used |
|---|---|---|
| **ISO 19139 / 19115-3 XML** | Full standard XML | Catalogues, CSW, INSPIRE |
| **QMD** (`.qmd`) | QGIS's own metadata file, based on ISO 19115 | QGIS |
| **Sidecar XML** (`*.shp.xml`) | Esri metadata stored next to the file | ArcGIS, GDAL |
| **Dublin Core** | Simple, 15 elements | General libraries, simple CSW |
| **DCAT** | Vocabulary for open data portals (W3C) | data.europa.eu, open data portals |
| **FGDC CSDGM** | Older US standard | Legacy American data |
| **GDAL metadata domains** | Key-value pairs (rasters, GeoPackage) | `gdalinfo`, `ogrinfo` |

### Open source tools

| Tool | What it does |
|---|---|
| **QGIS** | Layer Properties → **Metadata** tab. Fill in title, abstract, keywords, contacts and **Rights** (license, constraints). Save to `.qmd` or GeoPackage, export to XML |
| **GeoNetwork opensource** | Metadata catalogue and editor, ISO 19139/19115-3, INSPIRE validation, **CSW** |
| **pycsw** | Lightweight Python CSW server, ISO/Dublin Core |
| **GeoServer** | Service (WMS/WFS) metadata: title, abstract, keywords |
| **GDAL/OGR** | Read and write metadata with `gdalinfo` and `ogrinfo` |
| **PostgreSQL / PostGIS** | `COMMENT ON TABLE ... IS '...'` for simple descriptions |

**CSW** (*Catalogue Service for the Web*) is the standard OGC service used to search and publish metadata in a catalogue.

### Example: filling in metadata in QGIS

1. In the Layers panel double-click a layer → **Properties**.
2. Open the **Metadata** tab.
3. Fill in **Identification** (title, abstract), **Keywords** (vocabulary: `GEMET` or `INSPIRE themes`) and **Contacts**.
4. Under **Rights** enter the license, for example `CC BY 4.0`.
5. Use **Validation** to see which mandatory fields are empty.
6. **Save to File** → `.qmd`, or **Save to Default Location**.

!!! tip "Student assignment"
    Choose any vector layer, fill in its metadata in QGIS and save it to a `.qmd` file.
    Then open the file in a text editor and find where the license and keywords are stored.

---

## 6. Access and use conditions

On the NSDI statistics page, datasets are grouped by four columns. They correspond to the **legal constraint** codes (`MD_LegalConstraints`) of ISO 19115.

| Column | Meaning |
|---|---|
| **Other restrictions** (*otherRestrictions*) | Any restriction that does not fit the categories below. A text explanation is required (e.g. "with the consent of the Public Registry") |
| **License** (*license*) | The owner **formally grants** the user the right to use the data under conditions (e.g. CC BY 4.0). A license is an agreement: **what is allowed, what is not and under which condition** |
| **Intellectual property rights** (*intellectualPropertyRights*) | A broad term: exclusive rights over data, a database or its structure (patent, trademark, database right, trade secret) |
| **Copyright** (*copyright*) | The author's exclusive right to an original work (map, text, photo). It arises automatically at creation. Using the work requires the author's permission or a license |

!!! example "A simple example"
    - **Copyright** says: "This map is mine."
    - **License** says: "You may use it if you credit me."
    - **Intellectual property rights** is the general concept covering both.
    - **Other restrictions** is whatever does not fit this frame (e.g. "state agencies only").

### Published datasets by constraint

| Entity | Other restrictions | License | IP rights | Copyright |
|---|---:|---:|---:|---:|
| Municipal Services Development Agency (NNLE) | 2 | 2 | 0 | 0 |
| Ministry of Environmental Protection and Agriculture | 3 | 3 | 0 | 0 |
| Ministry of Culture | 0 | 1 | 0 | 0 |
| Ministry of IDPs from the Occupied Territories, Labour, Health and Social Affairs | 1 | 1 | 0 | 0 |
| Nuclear and Radiation Safety Agency | 1 | 1 | 0 | 0 |
| National Environmental Agency | 6 | 6 | 6 | 6 |
| Agency of Protected Areas | 3 | 3 | 0 | 0 |
| National Forestry Agency | 1 | 1 | 0 | 0 |
| National Agency for Sustainable Land Management and Land Use Monitoring | 1 | 1 | 0 | 0 |
| National Archives of Georgia | 1 | 1 | 0 | 0 |
| National Agency for Cultural Heritage Preservation | 7 | 7 | 0 | 0 |
| Public Service Development Agency | 1 | 1 | 0 | 0 |
| **National Agency of Public Registry** | **132** | **106** | 0 | 2 |
| National Wine Agency | 2 | 2 | 0 | 0 |
| Digital Governance Agency | 1 | 1 | 0 | 0 |
| LLC Georgian Amelioration | 1 | 0 | 0 | 1 |

!!! note
    One dataset can carry several constraints, so the columns should not be added together.

---

## 7. License types: Creative Commons

**Creative Commons (CC)** is a non-profit organization (founded 2001; founders: **Lawrence Lessig**, **Hal Abelson**, **Eric Eldred**) that gives authors standard, legally sound licenses.
Version **4.0** was released in 2013 and is designed for international use (no national adaptation is needed).

CC licenses are built from four **modules**:

| Icon | Code | Meaning |
|---|---|---|
| :material-account: | **BY** (*Attribution*) | The author must be credited |
| :material-currency-usd-off: | **NC** (*NonCommercial*) | Commercial use is prohibited |
| :material-sync: | **SA** (*ShareAlike*) | Derivatives must be shared under the **same** license |
| :material-cancel: | **ND** (*NoDerivatives*) | Modifying the data and creating derivatives is prohibited |

### List of licenses

| License | Credit required | Commercial use | Modify / derivatives | Same license | Summary |
|---|:---:|:---:|:---:|:---:|---|
| **CC0 1.0** | No | ✅ | ✅ | No | **Public domain.** The author waives all rights; completely free |
| **CC BY 4.0** | ✅ | ✅ | ✅ | No | Free use with credit. **The most open** license that keeps attribution |
| **CC BY-SA 4.0** | ✅ | ✅ | ✅ | ✅ | Like BY, but derivatives must carry the same license (*copyleft*, like OpenStreetMap's ODbL) |
| **CC BY-ND 4.0** | ✅ | ✅ | ❌ | No | Sharing allowed, **no modification** |
| **CC BY-NC 4.0** | ✅ | ❌ | ✅ | No | Modification allowed, **no commercial use** |
| **CC BY-NC-SA 4.0** | ✅ | ❌ | ✅ | ✅ | Non-commercial + same license |
| **CC BY-NC-ND 4.0** | ✅ | ❌ | ❌ | No | **The most restrictive**: download and share only, with credit |

```mermaid
flowchart LR
    A[CC0<br/>rights waived] --> B[CC BY]
    B --> C[CC BY-SA]
    B --> D[CC BY-NC]
    B --> E[CC BY-ND]
    D --> F[CC BY-NC-SA]
    D --> G[CC BY-NC-ND]
    E --> G
    style A fill:#2e7d32,color:#fff
    style G fill:#c62828,color:#fff
```

!!! info "Left to right: from more open to more restricted"
    CC0 is the freest, CC BY-NC-ND the most restricted.

### How it is used on Georgia's NSDI

Published datasets by license type (totals from the entity rows):

| License | Datasets (approx.) | Main entities |
|---|---:|---|
| CC0 1.0 | 8 | National Agency for Cultural Heritage Preservation (7), IDPs Ministry (1) |
| CC BY 4.0 | 3 | Public Registry (2), Municipal Services Development Agency (1) |
| CC BY-SA 4.0 | 0 | — |
| CC BY-ND 4.0 | 3 | Public Registry (2), Nuclear and Radiation Safety Agency (1) |
| **CC BY-NC 4.0** | **107** | **Public Registry (99)**, Ministry of Environment (3), other agencies (one each) |
| CC BY-NC-SA 4.0 | 0 | — |
| CC BY-NC-ND 4.0 | 17 | National Environmental Agency (6), Public Registry (6), Wine Agency (2), others |

!!! warning "What this means in practice"
    Most datasets are published under **CC BY-NC 4.0**: you may use them for **non-commercial** purposes **with attribution**.
    That is enough for teaching, research and student work, but a commercial product needs separate permission from the owner.
    **Always check the license in the metadata before using data.**

### How to credit the author (BY)

A good attribution contains the **TASL** elements:

- **T**itle
- **A**uthor / owner
- **S**ource (link)
- **L**icense (with link)

> Example: *"Administrative boundaries", National Agency of Public Registry, [nsdi.gov.ge](https://nsdi.gov.ge), license: [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).*

---

## 8. Summary

- **Metadata** = data about data. It builds trust, findability and legal clarity.
- **ISO 19115** (ISO/TC 211) defines the structure, **INSPIRE** (EU) the themes and profile, **GEMET** (EEA) the multilingual vocabulary, **NATIONAL** the national themes.
- For exchange choose an **open format** (GeoJSON, GML, GeoPackage, CSV); use Shapefile/Geodatabase when the consumer requires it.
- **Copyright**, **intellectual property**, **license** and **other restrictions** are distinct concepts, each filled in separately in the metadata.
- **Creative Commons** = combinations of the BY, NC, SA, ND modules, from CC0 to CC BY-NC-ND.
- In open source GIS you create metadata in **QGIS**, publish it with **GeoNetwork** or **pycsw** and harvest it via **CSW**.

## Useful links

- [NSDI: Statistics](https://nsdi.gov.ge/en/statistics)
- [ISO/TC 211](https://committee.iso.org/home/tc211)
- [INSPIRE Knowledge Base](https://knowledge-base.inspire.ec.europa.eu/)
- [GEMET thesaurus](https://www.eionet.europa.eu/gemet/)
- [Creative Commons licenses](https://creativecommons.org/share-your-work/cclicenses/)
- [GeoNetwork opensource](https://geonetwork-opensource.org/)
- [pycsw](https://pycsw.org/)
- [QGIS: Metadata](https://docs.qgis.org/latest/en/docs/user_manual/introduction/general_tools.html)
