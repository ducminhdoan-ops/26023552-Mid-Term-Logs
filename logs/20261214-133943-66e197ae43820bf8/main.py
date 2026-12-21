a = input().split()
l = {}
for i in a:
  m, n = i.split(':')
  if a not in l:
    l[m] = []
  l[m].append(n)
print(l)