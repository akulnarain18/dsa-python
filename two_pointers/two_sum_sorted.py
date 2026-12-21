def two_sum_sorted(number,target):
    left = 0
    right =  len(number) - 1
    while left < right:
        sum = number[left] + number[right]
        if sum == target:
            return [left + 1, right + 1]
        elif sum < target:
            left += 1
        else:
            right -= 1
    return None


assert two_sum_sorted([2,7,11,15], 9) == [1, 2]
assert two_sum_sorted([2,3,4], 6) == [1, 3]
assert two_sum_sorted([-1,0], -1) == [1,2] 
assert two_sum_sorted([1,2,3,4,4,9,56,90], 8) == [4,5]
print("All tests passed")