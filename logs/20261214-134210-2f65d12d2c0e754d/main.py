item = input().split()
k = {}
for i in item:
  a, b = i.split(':')
  if a not in k:
     k[a] = []
  k[a].append(b)
print(k)