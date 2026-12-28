from collections import deque
def generate_binary(n):
    if n <= 0:
        return []
    result = []
    q = deque()
    q.append("1")
    while len(result) < n:
        current = q.popleft()
        result.append(current)
        q.append(current + "0")
        q.append(current + "1")
    return result

assert generate_binary(5) == ["1", "10", "11", "100", "101"]
assert generate_binary(1) == ["1"]
assert generate_binary(0) == []
assert generate_binary(10) == ["1", "10", "11", "100", "101", "110", "111", "1000", "1001", "1010"]
print("All tests passed")
