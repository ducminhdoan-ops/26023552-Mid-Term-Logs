a = list(map(int,input().split()))
n = len(a)
dem1 = 0
vt = 0
for i in range(n):
  dem2 = 0 
  for j in range(n):
    if a[i] == a[j]:
      dem2 += 1
  if dem2 > dem1:
    dem1 = dem2
    vt = i 
  if dem1 == dem2:
    if a[i] < a[vt]:
      vt = i
print(a[vt])