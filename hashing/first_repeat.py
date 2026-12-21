def first_repeat(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return num
        seen.add(num)
    return None

assert first_repeat([1, 2, 3, 2, 4]) == 2
assert first_repeat([5, 6, 7, 8, 9]) is None
assert first_repeat([10, 11, 12, 10, 13]) == 10
print("All tests passed")