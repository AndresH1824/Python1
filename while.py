num = int(input("Ingrese numero "))
while (num != 0):
    print ("Su numero ingresado fue: ", num)
    num = int(input("Ingrese otro numero o 0 para salir"))
print ("Ud salio del programa")

#- - - - - - - - - - - - - - - - - - - -

par = int(input("Ingrese un numero "))
par1 = par % 2
while (par1 == 0):
    print ("El numero ", par, " es par " )
    par = int(input("Ingrese un numero "))
    par1 = par % 2
print ("El numero ", par, " es impar " )