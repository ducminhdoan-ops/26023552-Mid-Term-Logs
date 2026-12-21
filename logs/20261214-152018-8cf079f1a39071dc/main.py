a = list(map(int,input().split()))
if a[0]+a[1] > a[2] or a[0]+a[2] > a[1] or a[1]+a[2] > a[0]:
  if a[0] == a[1] == a[2]:
    print("Tam giac deu")
    break
  if a[0] == a[1] or a[1] == a[2] or a[0] == a[2]:
    print("Tam giac can")
    break
  else:
    print("Tam giac")
else:
    print("Khong phai tam giac")