def max_sum(arr,k):
    if not arr or k <= 0 or k > len(arr):
        return None
    max_sum = sum(arr[:k])
    current_sum = max_sum
    for i in range(k, len(arr)):
        current_sum += arr[i] - arr[i-k]
        max_sum = max(max_sum, current_sum)
    return max_sum

assert max_sum([2, 1, 5, 1, 3, 2], 3) == 9
assert max_sum([1, 2, 3, 4], 2) == 7
assert max_sum([5], 1) == 5
assert max_sum([-2, -1, -3], 2) == -3
print("All tests passed")