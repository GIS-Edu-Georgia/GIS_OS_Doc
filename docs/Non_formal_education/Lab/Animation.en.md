# 🌍 Google Earth Desktop and animation over time

## 🔹 Introduction

**Google Earth Desktop** lets us explore the Earth's surface visually with different kinds of data. One of its powerful features is **animation over time**, which lets us add **data that changes over time** and watch how the map changes over the years or months.

## 🔹 How does the animation work?

If your KML or KMZ file contains data with different **dates or periods**, Google Earth automatically shows the **Time Slider** tool on the top panel.

⏳ The **Time Slider** is a tool that lets us:

- view the data over time (years, months, days)
- play the animation automatically (Play ▶️)
- visualise changes over time

## 🔹 KML and time data

In a KML file you can give a time, so that Google Earth knows when an object should appear or disappear.

### Ex. 1: a single date

```xml
<Placemark>
  <name>Point 2020</name>
  <TimeStamp>
    <when>2020-01-01</when>
  </TimeStamp>
  <Point>
    <coordinates>44.8,41.7,0</coordinates>
  </Point>
</Placemark>
```

### Ex. 2: a period

```xml
<Placemark>
  <name>Period 2020-2021</name>
  <TimeSpan>
    <begin>2020-01-01</begin>
    <end>2021-01-01</end>
  </TimeSpan>
  <Point>
    <coordinates>44.8,41.7,0</coordinates>
  </Point>
</Placemark>
```

## 🔹 What can we use this feature for?

🎓 With animation, pupils can observe:

- the growth of cities over the years
- forests shrinking or growing
- geographic changes over time (drought, floods)
- the progress of construction on different dates

## 🔹 How to add time-based KML files

1. Open Google Earth Desktop (the Pro version)
2. File > Open → choose a KML or KMZ file
3. If the file contains time information, the Time Slider appears automatically
4. Click ▶️ Play to start the animation automatically

## 🔹 Tips for pupils

- use **"Save Place As..."** to save your work
- you can include several layers in the animation at once
- try creating a KML file yourself in a text editor, or export one from Google My Maps

## 🔹 Assignment

A [simulation](https://www.flightradar24.com/blog/flight-tracking-news/major-incident/azerbaijan-airlines-e190-crashes-near-aktau/) of an aircraft being damaged and crashing

J28243-3879c26d.kml

## 🔹 Additional resources

- [Google Earth Help](https://support.google.com/earth/)
- [KML Tutorial](https://developers.google.com/kml/documentation)
- [KML Reference for Time Elements](https://developers.google.com/kml/documentation/time)
