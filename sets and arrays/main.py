# Symmetric Difference using sets

set1 = set(input("Enter elements of first set separated by spaces: ").split())
set2 = set(input("Enter elements of second set separated by spaces: ").split())

# Finding symmetric difference
result = set1.symmetric_difference(set2)

print("First Set:", set1)
print("Second Set:", set2)
print("Symmetric Difference:", result)