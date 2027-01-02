fare_1 = 300
fare_2 = 450
fare_3 = 250
print(fare_2)


fares: list[int] = [300,450,250]

#indexsing
print(fares[0])
print(fares[1])
print(fares[2])

#append
fares.append(600)
print(fares)

#length
length = len(fares)
print(length)

# iterate over the list
for item in fares:
    print(item)