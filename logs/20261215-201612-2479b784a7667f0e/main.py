m = list(map(int, input().split()))
n = int(input())
find = []
for i in range(len(m)):
  for l in range(i+1, len(m)):
    if m[i] + m[l] == n:
      cap = (m[i],m[l])
      if cap not in find:
        find.append(cap)
print(sorted(find))
  