x = int(input().split())
k = {}
positives = 0
negatives = 0
zeros = 0
duong = 0
am = 0 
khong = 0
for i in x:
  if x > 0:
    duong += 1
    k[positives] = []
    k[positives].append(duong)
  if x < 0:
    am += 1
    k[negatives] = []
    k[negatives].append(am)
  if x == 0:
    khong += 1
    k[zeros] = []
    k[zeros].append[khong]
print(k)
  
  
  