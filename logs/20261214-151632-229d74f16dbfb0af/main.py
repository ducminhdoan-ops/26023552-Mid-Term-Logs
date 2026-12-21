a = map(int,input().split())
for i in a:
  if a+b > c or a+c > b or b+c > a:
    if a == b == c:
      print("Tam giac deu")
    if a == b or b == c or c == a:
      print("Tam giac can")
    else:
      print("Tam giac")
  else:
    print("Khong phai tam giac")