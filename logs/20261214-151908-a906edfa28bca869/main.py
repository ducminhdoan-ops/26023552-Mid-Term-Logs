a = list(map(int,input().split()))
for i in a:
  if a[0]+a[1] > a[2] or a[0]+a[2] > a[1] or a[1]+a[2] > a[0]:
    if2 a[0] == a[1] == a[2]:
      print("Tam giac deu")
    if a[0] == a[1] or a[1] == a[2] or a[0] == a[2]:
      print("Tam giac can")
    else:
      print("Tam giac")
  else:
    print("Khong phai tam giac")