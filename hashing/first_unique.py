def first_unique(s):
    count = {}
    for char in s:
        count[char] = count.get(char,0) + 1
    for char in s:
        if count[char] == 1:
            return char
    return None

assert first_unique("swiss") == "w"
assert first_unique("reappear") is None
assert first_unique("aabbcc") is None
print("All tests passed")
