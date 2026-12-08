---
icon: material/emoticon-happy 
---

# Variables

You can try the Python code shown here on cloud computing platforms, without installing anything on your computer.

[![image](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/GIS-Edu-Georgia/GIS_OS_Doc/blob/master/docs/Programming/Python_for_geographers/notebooks/ipynb/01_variables.ipynb)

(The table below is real data: Georgia's regions, with their names in Georgian (NAMN1) and in two Latin transliterations.)

| **HCODE** | **NAMN1**                  | **NAMA1**                     | **NAML1**                      |
|:---------:|:--------------------------:|:-----------------------------:|:------------------------------:|
| GE-TB     | თბილისი                    | Tbilisi                       | tbilisi                        |
| GE-SZ     | სამეგრელო-ზემო სვანეთი     | Samegrelo-Zemo Svaneti        | samegrelo-zemo svaneti         |
| GE-MM     | მცხეთა-მთიანეთი            | Mtskheta-Mtianeti             | mtskheta-mtianeti              |
| GE-KA     | კახეთი                     | Kakheti                       | k'akheti                       |
| GE-GU     | გურია                      | Guria                         | guria                          |
| GE-RL     | რაჭა-ლეჩხუმი-ქვემო სვანეთი | Racha-Lechkhumi-Kvemo Svaneti | rach'a-lechkhumi-kvemo svaneti |
| GE-KK     | ქვემო ქართლი               | Kvemo Kartli                  | kvemo kartli                   |
| GE-SJ     | სამცხე-ჯავახეთი            | Samtskhe-Javakheti            | samtskhe-javakheti             |
| GE-AJ     | აჭარა                      | Adjara                        | ach'ara                        |
| GE-IM     | იმერეთი                    | Imereti                       | imereti                        |
| GE-SK     | შიდა ქართლი                | Shida Kartli                  | shida kartli                   |
| GE-AB     | აფხაზეთი                   | Apkhazeti                     | apkhazeti                      |




## Text data - Strings 


A string is a sequence of letters, numbers and punctuation marks - **text_123**


In Python you can create text data in single or double quotes



```py title="strings" linenums="1"
city = 'Chiatura'
region = 'Imereti'
print(city, region)

#the print function prints >  Chiatura Imereti
```

```python title="strings" linenums="1"
print(city +' '+region)

#the print function prints, with an extra space in between >  Chiatura Imereti 
```

```python title="strings" linenums="1"
print(city + ',' + region)

#the print function prints, with a comma in between  >  Chiatura,Imereti 
```
    

## Numeric data - Numbers

Python works with different types of numbers; the most common of them are:

- **int**, integers, for example 100,
- **float**, also decimals,  0.5


```python title="Numbers" linenums="1"
population = 12049
latitude =  42.289449
longitude =  43.284585

print(type(latitude))

#the print function prints the type of the data in the latitude variable 
#42.289449, i.e. a decimal <class 'float'>
```

```python
area_sqkm = 54.5
density = population / area_sqkm
print(density)

#the print function prints the population density 221.08256880733944
```
