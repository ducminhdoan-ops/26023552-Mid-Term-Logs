items = input().split()
k = {}
for x in items:
  a, b = x.split(':')
  if a not in k:
    k[a] = []
  k.append(b)
print(k)
    