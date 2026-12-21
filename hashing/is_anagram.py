def is_anagram(a,b):
    count_a = {}
    count_b = {}
    for char in a:
        count_a[char] = count_a.get(char,0) + 1
    for char in b:
        count_b[char] = count_b.get(char,0) + 1
    return count_a == count_b

assert is_anagram("listen","silent") == True
assert is_anagram("triangle","integral") == True
assert is_anagram("apple","pale") == False
assert is_anagram("aabbcc","abcabc") == True
print("All tests passed")