l1 = set([5, 6, 7, 8, 9])
l2 = set([1, 2, 3, 6, 7])

print(f"Elements that didn't change {l1 & l2}")
print(f"New elements {l2 - l1}")
print(f"Deleted elements {l1 - l2}")
