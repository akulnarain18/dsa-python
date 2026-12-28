from collections import deque
def hot_potato(names, k):
    a = deque(names)
    while len(a) > 1:
        a.rotate(-k)
        a.pop()
    return a[0]
assert hot_potato(["A", "B", "C", "D"], 2) == "A"
assert hot_potato(["A", "B", "C"], 3) == "B"
assert hot_potato(["A", "B"], 1) == "B"
assert hot_potato(["A"], 5) == "A"
assert hot_potato(["A", "B", "C", "D", "E"], 7) == "D"
print("All tests passed")