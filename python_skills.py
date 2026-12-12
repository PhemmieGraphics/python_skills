#QUESTION 1

numbers = [2, 3, 6]

result = 1

for number in numbers:
    result = result * number

print(result)


#QUESTION 2

tuples = [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]

tuples.sort(key=lambda x: x[-1])

print(tuples)



#QUESTION 3


d1 = {'a': 100, 'b': 200, 'c': 300}
d2 = {'a': 300, 'b': 200, 'd': 400}

result = d1.copy()

for key, value in d2.items():
    result[key] = result.get(key, 0) + value

print(result)


#QUESTION 4

n = int(input("Enter a number: "))

result = {}

for i in range(1, n + 1):
    result[i] = i * i

print(result)


#QUESTION 5


items = [('item1', '12.20'), ('item2', '15.10'), ('item3', '24.5')]

items.sort(key=lambda x: float(x[1]), reverse=True)

print(items)


#QUESTION 6



my_set = {0, 1, 2, 3, 4}

# Add a new member
my_set.add(5)

print("After adding:", my_set)

# Remove a member
my_set.remove(2)

print("After removing:", my_set)

