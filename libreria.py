import random
#generar el numero random
numa = random.randint(1 ,50)
#pedir al usuario  el numero
num = int(input("ingrese un numero del 1 al 50  "))

if num == numa:
    print("felicidades gano la rifa")
else:
    print("lo lamento usted no gano nada,el numero ganador es  ",numa)