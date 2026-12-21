def most_frequent_number(arr):
    if not arr:
        return None
    count = {}
    for i in arr:
        count[i] = count.get(i,0) + 1
    max_count = max(count.values())
    return max_count, [k for k,v in count.items() if v == max_count]

assert most_frequent_number([1,2,3,2,1,2]) == (3, [2])
assert most_frequent_number([1,1,2,2,3,3]) == (2, [1, 2, 3])
assert most_frequent_number([]) == None
assert most_frequent_number([5,5,5,5]) == (4, [5])
print("All tests passed")