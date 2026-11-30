import numpy as np

n = int(input())
arr = np.array(list(map(int, input().split())))

print("Maximum:", int(arr.max()))
print("Minimum:", int(arr.min()))
print(f"Mean: {arr.mean():.2f}")
print("Elements at indices 1, 3, 5, ...:", arr[1::2])
print("Array after adding 5:", arr + 5)
