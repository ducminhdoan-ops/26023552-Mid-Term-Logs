x = input().split()
k = {}
positives = []
negatives = []
zeros = []
duong = 0
am = 0 
khong = 0
for i in x:
  if int(i) > 0:
    duong += 1
    k[positives] = []
    k[positives].append(duong)
  if int(i) < 0:
    am += 1
    k[negatives] = []
    k[negatives].append(am)
  if int(i) == 0:
    khong += 1
    k[zeros] = []
    k[zeros].append(khong)
print(k)
  
  
  