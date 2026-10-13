import copy

print("=" * 60)
print("1. DIRECT ASSIGNMENT: a = original")
print("=" * 60)

original = [[1, 2], [3, 4]]
a = original

print(f"Before modification:")
print(f"  original: {original}")
print(f"  a:        {a}")
print(f"  a is original: {a is original}")
print(f"  a[0] is original[0]: {a[0] is original[0]}")

a[0][0] = 999
print(f"\nAfter a[0][0] = 999:")
print(f"  original: {original} ❌ Original CHANGED!")
print(f"  a:        {a}")

print("\n" + "=" * 60)
print("2. SHALLOW COPY: a = copy.copy(original)")
print("=" * 60)

original = [[1, 2], [3, 4]]
a = copy.copy(original)

print(f"Before modification:")
print(f"  original: {original}")
print(f"  a:        {a}")
print(f"  a is original: {a is original}")
print(f"  a[0] is original[0]: {a[0] is original[0]}")

a[0][0] = 999
print(f"\nAfter a[0][0] = 999:")
print(f"  original: {original} ❌ Still changed (nested lists shared)!")
print(f"  a:        {a}")

print("\n" + "=" * 60)

print("3. SHALLOW COPY: a = copy.copy(original) with modifications to the outer list")
print("=" * 60) 
original = [[1, 2], [3, 4]]
a = copy.copy(original)
# a: [[1, 2], [3, 4]]

a[0] = [999, 999]
print(f"\nAfter a[0] = [999, 999]:")
print(f"  a:        {a}")
# a: [[999, 999], [3, 4]]

a.append([5, 6])
print(f"\nAfter a.append([5, 6]):")
print(f"  a:        {a}")
# a: [[999, 999], [3, 4], [5, 6]]  ← This is what I showed before

a.pop(0)  # Removes [999, 999]
print(f"\nAfter a.pop(0):")
print(f"  a:        {a}")
# a: [[3, 4], [5, 6]]  ← Final state after pop

print("\n" + "=" * 60)  
print("4. DEEP COPY: a = copy.deepcopy(original)")
print("=" * 60)

original = [[1, 2], [3, 4]]
a = copy.deepcopy(original)

print(f"Before modification:")
print(f"  original: {original}")
print(f"  a:        {a}")
print(f"  a is original: {a is original}")
print(f"  a[0] is original[0]: {a[0] is original[0]}")

a[0][0] = 999
print(f"\nAfter a[0][0] = 999:")
print(f"  original: {original} ✅ Original unchanged!")
print(f"  a:        {a}")