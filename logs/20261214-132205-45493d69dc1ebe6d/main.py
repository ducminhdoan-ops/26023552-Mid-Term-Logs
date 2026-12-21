a = tuple(map(int, input().split()))
k = int(input())
if len(a) > 0:
  a = a[k:] + a[:k]
print(a)