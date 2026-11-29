# Google Earth — Elevation Profile

An elevation profile in Google Earth Pro is a graphic representation of how the height of the ground surface changes along a line (Path). It shows how the elevation above sea level changes with distance, and lets us understand the steepness of slopes, height differences and other topographic features.

---

## 📍 A general description of the profile

When you select a line (Path) in Google Earth Pro and right-click → **"Show Elevation Profile"**, a graph appears at the bottom of the screen showing how the elevation changes along the line.

The profile consists of two parts:

1. **The upper part** – the map, showing the selected path.
2. **The lower part** – the graph, with distance on the X axis and elevation on the Y axis.

---

## 📊 The main parameters and what they mean

### 1. **Elevation**
- The height of the ground surface above sea level (Above Mean Sea Level).  
- The picture shows three values:  
  **Min, Avg, Max Elevation** — the minimum, average and maximum elevation over the whole profile.  
  *Example:*  
  ```
  Elevation: 763, 883, 988 m
  ```
  - **Min Elevation (763 m):** the lowest point on the line.  
  - **Max Elevation (988 m):** the highest point.  
  - **Avg Elevation (883 m):** the average elevation over the whole route.

### 2. **Distance**
- Shows the length of the whole line, i.e. the total geodetic distance along the profile.  
  *Example:* `Distance: 25 km`

### 3. **Elevation Gain/Loss**
- **Elev Gain** — the sum of all the climbs (how many metres we go up in total).  
- **Elev Loss** — the sum of all the descents (how many metres we go down in total).  
  *Example:*  
  ```
  Elev Gain/Loss: +616 m / -536 m
  ```
  This means that over the whole route we climb 616 metres in total and descend 536 metres.

### 4. **Max Slope**
- Shows the maximum steepness over the whole line, as a percentage (%).  
  *Example:*  
  ```
  Max Slope: 8.1%, -8.4%
  ```
  - +8.1% — the steepest climb  
  - -8.4% — the steepest descent

### 5. **Range Totals**
- This block sums up the whole profile: the distance, the height differences and the slope data.  
  The picture shows:
  ```
  Range Totals: Distance 25 km | Elev Gain/Loss: 616 m / -536 m | Max Slope: 8.1% / -8.4%
  ```

---

## 🧭 Reading the graph

### The horizontal axis (X)
- Shows the distance travelled along the line (in kilometres or metres).
- Each point represents a real location on the map.

### The vertical axis (Y)
- Shows the elevation above sea level (in metres).
- The profile visually shows how the terrain changes — mountains, hills, valleys and descents.

### The graph drawn as a red line
- Shows the height of the ground surface along the path.
- The change in elevation is clearly visible here — a sharp rise points to a climb, and a sharp fall to a descent.

### The coloured shaded area under the graph
- Shows the terrain of the area along which we are moving.
- When you move the mouse over the graph, the matching point is highlighted on the map too — this makes it easy to identify specific sections.

---

## ⚙️ Additional information from the profile window

At the bottom you see detailed data about the current point when you move the cursor over the graph:

- **Distance:** the distance from the start of the line  
- **Elevation:** the elevation of this point  
- **Slope:** the steepness of this section (%)  
- **Cursor marker:** shows on the map exactly where you are along the profile

---

## 📐 How the elevation profile is used in practice

- **Geographic analysis:** assessing slopes and determining the direction of water flow.  
- **Engineering:** planning roads, pipelines or power lines.  
- **Tourism and hiking:** assessing a route's difficulty or height difference.  
- **Environmental modelling:** studying erosion or landscape dynamics.

---

## ⚠️ A note on accuracy

- Google Earth uses global DEM models (for example SRTM), with a resolution of about 30 m.  
- The elevations are given with moderate accuracy, so small local values may differ slightly from reality.  
- For precise engineering purposes, using high-resolution DEM data is recommended.

---

## 🔍 Summary

| Parameter | Description | Unit | Example |
|------------|---------|----------|-----------|
| **Elevation (Min/Avg/Max)** | elevation above sea level | metres | 763 / 883 / 988 |
| **Distance** | the total distance along the line | km | 25 |
| **Elevation Gain / Loss** | elevation gain / loss | metres | +616 / -536 |
| **Max Slope** | the maximum slope | % | +8.1 / -8.4 |
| **Imagery Date** | the date of the satellite image | date | 1/1/2021 |
| **Eye Alt** | the viewing altitude of the camera | km | 98.48 |

---

📘 **Conclusion:**  
Google Earth's Elevation Profile is a simple and powerful tool that gives an accurate visualisation and analysis of the surface terrain. With it you can easily assess elevations, slopes and a route's difficulty, for both geographic and practical purposes.
