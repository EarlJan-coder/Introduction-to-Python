numbers = [2, 2, 4, 6, 3, 4, 6, 1]
unique = []
for n in numbers:
    if n not in unique:
        unique.append(n)
print(unique)


# pop = removes last item in the list
# pop(2) = removes item at index 2
# remove(99) = removes the first occurrence of 99 in the list
# clear() = removes all items in the list
# del numbers[0] = removes item at index 0
# del numbers = deletes the entire list
# del numbers[0:3] = removes items from index 0 to 2 (not including index 3)
# insert(index, value) = inserts value at the specified index
# count(value) = returns the number of occurrences
# index(value) = returns the index of the first occurrence of value
# sort() = sorts the list in ascending order
# reverse() = reverses the order of the list
# copy() = creates a copy of the list
# extend(iterable) = extends the list by appending elements from the iterable