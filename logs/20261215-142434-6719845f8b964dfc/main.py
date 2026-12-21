so = list(input().strip())
tu = int(input())
a = []
if len(a) < tu:
  for i in range(len(so)-1):
     if so[i] > so[i+1]:
        a.append(so[i])
b = a.split()
print(b)
