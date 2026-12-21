def move_zeros(s):
    i = 0
    for j in range(len(s)):
        if s[j] != 0:
            s[i], s[j] = s[j], s[i]
            i += 1 
    return s

assert move_zeros([0,1,0,3,12]) == [1,3,12,0,0]
assert move_zeros([0,0,1]) == [1,0,0]
assert move_zeros([1,2,3]) == [1,2,3]
assert move_zeros([0,0,0]) == [0,0,0]
print("All tests passed")