so = list(input().split())
tu = (input()
a = []
for i in so:
    if len(a) < tu:
       if so[i] > so[i+1]:
          a.append(so[i])
print(a)
