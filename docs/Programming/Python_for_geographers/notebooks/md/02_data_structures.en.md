# Data structures



### Tuples

A tuple is a sequence of objects; it can contain any <br>
number of items. Tuples are written in round brackets **()**. 
   
```py title="Tuples" linenums="1"
latitude =  42.289449
longitude =  43.284585
altitude = 500
coordinates = (latitude, longitude, altitude)
print(coordinates)

#the print function prints > (42.289449, 43.284585, 500)
```
Each of them can be accessed by its position, its "index". <br>
In programming, counting starts from 0. So the first object's index is 0, the next one's 1, and so on. <br>
The index must be in square brackets **[]**.

```py title="Tuples" linenums="1"

y = coordinates[0]
x = coordinates[1]
print(x, y)
print(coordinates[1])

#the first print function prints, from this line 
#coordinates = (latitude, longitude, altitude)
# X and Y > 43.284585 42.289449 
#the second print function prints the item at index 1 from the same line > 43.284585
```

### Lists


A **list** is similar to a tuple - but with a key difference. With tuples, once created, they cannot be changed, i.e. they are immutable. But lists are mutable. You can add, delete or change elements within a list.  In Python, lists are written with square brackets **[]**

```py title="Tuples" linenums="1"

cities = ['Chiatura', 'Zestafoni', 'Kutaisi', 'Samtredia']
print(cities)

#the print function prints > ['Chiatura', 'Zestafoni', 'Kutaisi', 'Samtredia']
```

It is possible
