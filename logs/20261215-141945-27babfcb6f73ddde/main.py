so = list(input().split())
tu = int(input())
a = []
if len(a) < tu:
  for i in so:
     if so[i] > so[i+1]:
        a.append(so[i])
print(a)
