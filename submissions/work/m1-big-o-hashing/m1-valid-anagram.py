def is_anagram(s, t):
    return sorted(s)==sorted(t)
    # Count each letter of s, then take away each letter of t.
    return False


print(is_anagram("anagram", "nagaram"))
print(is_anagram("rat", "car"))
