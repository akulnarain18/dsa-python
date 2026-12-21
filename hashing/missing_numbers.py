def missing_numbers(a,b):
    a = set(a)
    b = set(b)
    for num in a:
        if num not in b:
            return num
    return None
assert missing_numbers([1,2,3,4,5],[2,3,1,5]) == 4
assert missing_numbers([10,20,30],[10,20,30]) is None
assert missing_numbers([1,2,3],[4,5,6]) == 1
assert missing_numbers([1,2,3,4,5],[5,4,3,2]) == 1
print("All tests passed")