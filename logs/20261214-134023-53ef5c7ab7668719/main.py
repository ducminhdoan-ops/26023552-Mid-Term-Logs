a = input().split()
l = {}
for i in a:
  m, n = i.split(':')
  if m not in l:
    l[m] = []
  l[m].append(n)
print(l)