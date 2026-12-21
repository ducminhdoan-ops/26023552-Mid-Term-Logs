tu1 = eval(input())
tu2 = eval(input())
kq = tu1.copy()
for k, v in tu2.items():
  if k in tu1:
    kq[k] += v 
  else:
    kq[k] = v
kqsx = dict(sorted(kq.items()))
print(kqsx)
    

    
    
