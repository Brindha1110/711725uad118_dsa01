def contains_duplicate(nums):
    seen = set()
    for num in nums:
       if num in seen:      # seen it before: a duplicate
          return True
       seen.add(num)
    return False
    # Brute force: compare every pair of items          -> O(n²)
    # Better: remember the numbers you have seen in a set -> O(n)
    


print(contains_duplicate([1, 2, 3, 1]))
print(contains_duplicate([1, 2, 3, 4]))
