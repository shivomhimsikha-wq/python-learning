import numpy as np

#scaler arithmetic

array = np.array([1,2,3,4])

print(array + 1)
print(array - 2)
print(array * 3)
print(array / 4)
print(array ** 5)

#vectorised math functions

array = np.array([1,2,3,4])
print(np.sqrt(array))

array = np.array([1.023,2.35,3.567,4.0009])
print(np.round(array))

radii = np.array([1,2,3,4])
print(np.pi * radii ** 2)

#element wise arithmetic

array1 = np.array([1,2,3])
array2 = np.array([4,5,6])

print(array1 + array2)
print(array1 - array2)
print(array1 * array2)
print(array1 / array2)
print(array1 ** array2)

#comparison operators

scores = np.array([91,55,100,73,82,64])

print(scores == 100)
print(scores >= 60)
scores[scores < 60] = 0
print(scores)

#broadcasting

array1 = np.array([[1,2,3,4]])
array2 = np.array([[1],[2],[3],[4]])

print(array1.shape)
print(array2.shape)

print(array1 * array2)

arr1 = np.array([[1,2,3,4,5,6,7,8,9,10]])
arr2 = np.array([[1],[2],[3],[4],[5],[6],[7],[8],[9],[10]])

print(arr1.shape)
print(arr2.shape)

print(arr1 * arr2)

#aggregate functioons = summarize data and typically return a single value

array = np.array([[1,2,3,4,5],
                  [6,7,8,9,10]])

print(np.sum(array))
print(np.mean(array))
print(np.median(array))
print(np.std(array))
print(np.var(array))
print(np.min(array))
print(np.max(array))
print(np.argmin(array))
print(np.argmax(array))
print(np.sum(array, axis = 0))
print(np.sum(array, axis = 1))

#filtering = selecting certain elements from an array that match a given condition
ages = np.array([[23,65,24,13,59,54,94,17],
                 [35,67,42,68,82,16,23,20]])

teens = ages[ages < 18]
adults = ages[(ages >= 18) & (ages < 65)]
seniors = ages[ages > 65]
evens = ages[ages % 2 == 0]
odds = ages[ages % 2 != 0]

print(ages)
print(teens)
print(adults)
print(seniors)
print(odds)
print(evens)

adults = np.where(ages > 18 , ages , 0)
print(adults)

#random number generator

rng = np.random.default_rng()

print(rng.integers(1,7))
print(rng.integers(low = 1, high = 101, size = 5))
print(rng.integers(low = 1, high = 101, size = (3,3)))

rng = np.random.default_rng(seed = 2)
print(rng.integers(low = 1, high = 101, size = (3,3)))

rng = np.random.default_rng()
array = [1,2,3,4,5]
rng.shuffle(array)

print(array)

fruits = np.array(["apple","banana","orange","lychee","berry"])
fruit = rng.choice(fruits)
print(fruit)