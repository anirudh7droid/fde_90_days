# O(n) time, O(n) space
def first_repeat(s):
    seen = set()
    for c in s:
        if c in seen:
            return c
        seen.add(c)
    return None

s = input("Enter a word: ")
print(first_repeat(s))