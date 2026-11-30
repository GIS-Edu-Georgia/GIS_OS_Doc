# 🐍 Python classes: using them in Geographic Information Systems (GIS)

## 🔹 Introduction  
Python classes are a core element of object-oriented programming (OOP), which lets us write structured, reusable and organised code.  
In GIS, where data often includes complex spatial structures (points, lines, polygons), classes help us model this data effectively.  

👉 This guide is meant for students who are learning Python and are interested in GIS.  

---

## 🔹 What is a class?  
A class is a **"template"** or **"blueprint"** that defines:  

- **attributes** (data, e.g. a point's coordinates)  
- **methods** (functions, e.g. calculating a distance)  

📖 A GIS example: a class can represent  

- a point on a map  
- the line of a river  
- the polygon of a city boundary  

---

## 🔹 Why use classes in GIS?  

- ✅ **Organising data** – structuring complex data  
- ✅ **Reuse** – a class written once is useful in many projects  
- ✅ **Clarity** – the code becomes easier to understand  
- ✅ **Modelling** – modelling real objects (roads, buildings)  

---

## 🔹 The basics of creating a class  

```python
class Point:
    def __init__(self, x, y):
        self.x = x  # x coordinate
        self.y = y  # y coordinate
    
    def describe(self):
        return f"Point with coordinates ({self.x}, {self.y})"
```

- `class Point:` → defines the class's name  
- `__init__` → the constructor, which sets up the object's properties when it is created  
- `self` → refers to the specific object  
- `describe()` → returns a description of the point  

**Usage:**  
```python
tbilisi = Point(44.8, 41.7)
print(tbilisi.describe())
# Result: Point with coordinates (44.8, 41.7)
```

---

## 🔹 A GIS example: calculating a distance  

```python
import math

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def describe(self):
        return f"Point with coordinates ({self.x}, {self.y})"
    
    def distance_to(self, other_point):
        dx = self.x - other_point.x
        dy = self.y - other_point.y
        return math.sqrt(dx**2 + dy**2)
```

**Usage:**  
```python
tbilisi = Point(44.8, 41.7)
batumi = Point(41.6, 41.6)

distance = tbilisi.distance_to(batumi)
print(f"Distance between Tbilisi and Batumi: {distance:.2f} units")
```

👉 This uses the **Euclidean distance**. In real GIS we can also use the haversine formula.  

---

## 🔹 A GIS example: the area of a polygon  

```python
class Polygon:
    def __init__(self, points):
        self.points = points  # a list of points [(x1, y1), (x2, y2), ...]
    
    def describe(self):
        return f"Polygon with {len(self.points)} vertices"
    
    def area(self):
        # Shoelace formula
        n = len(self.points)
        area = 0.0
        for i in range(n):
            j = (i + 1) % n
            area += self.points[i][0] * self.points[j][1]
            area -= self.points[j][0] * self.points[i][1]
        return abs(area) / 2.0
```

**Usage:**  
```python
triangle = Polygon([(0, 0), (4, 0), (0, 3)])
print(triangle.describe())
print(f"Area: {triangle.area()} square units")
```

👉 This uses the **Shoelace formula**, which is widely used in GIS.  

---

## 🔹 A GIS example: inheritance  

```python
class Geometry:
    def __init__(self, name):
        self.name = name
    
    def describe(self):
        return f"Geometric object: {self.name}"

class Point(Geometry):
    def __init__(self, x, y, name):
        super().__init__(name)
        self.x = x
        self.y = y
    
    def describe(self):
        return f"Point {self.name} with coordinates ({self.x}, {self.y})"

class Line(Geometry):
    def __init__(self, start_point, end_point, name):
        super().__init__(name)
        self.start = start_point
        self.end = end_point
    
    def length(self):
        return math.sqrt((self.end.x - self.start.x)**2 + (self.end.y - self.start.y)**2)
```

**Usage:**  
```python
tbilisi = Point(44.8, 41.7, "Tbilisi")
batumi = Point(41.6, 41.6, "Batumi")
road = Line(tbilisi, batumi, "Tbilisi-Batumi")

print(tbilisi.describe())
print(f"Length of line {road.name}: {road.length():.2f} units")
```

👉 `Point` and `Line` inherit from Geometry, but add their own functionality.  

---

## 🔹 Best practices 

- start with **simple classes** (e.g. Point)  
- use **descriptive names**  
- use **inheritance** wisely  
- add comments to the code  
- in GIS, make frequent use of libraries: **geopandas, shapely**  

---

## 🔹 Conclusion  

Python classes in GIS:  

- keep the code organised  
- make modelling spatial objects easier  
- simplify analysis (e.g. distance, area)
