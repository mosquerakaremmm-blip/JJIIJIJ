

cd=int(input("digite la cantidad de capital"))
ti=int(input("digite la tasa de interes"))
i= cd*ti
if (i>7000) :
  cfd=cd+i
  print("su capital final es" ,cfd)
else:
  print("los intereses no exceden los 7000" ,i)
