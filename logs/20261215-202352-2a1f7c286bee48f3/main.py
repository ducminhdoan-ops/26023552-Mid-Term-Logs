a = list(map(int,input(),split()))
n = len(a)
dem1 = 0
dem2 = 0
for i in range(n):
  if a[i] == a[i+1]:
    dem1 += 1:
  for l in range(n):
    if a[l] == a[l+1]:
      dem2 += 1
if dem1 > dem2:
  print(a[i])
if dem1 < dem2:
  print(a[l]):
if dem1 == dem2:
  if a[i] < a[l]:
    print(a[i])
  else:
    print(a[l])