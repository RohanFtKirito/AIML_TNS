def is_pangram(s):
    s = s.lower()
    return all(chr(i) in s for i in range(ord('a'), ord('z') + 1))

print(is_pangram("The quick brown fox jumps over a lazy dog"))
