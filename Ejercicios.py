#Ejercicio 1: Escribir un programa que pida una palabra y la muestre en pantalla 10 veces

P = input("Ingrese una palabra ")
for x in range(0, 10): 
    print(P)
    
#Ejercicio 2: Escribir un que pregunte el usuario su edad y muestre por pantalla todos los años que ha cumplido (desde 1 hasta su edad) y al final le muestre un mensaje si es mayor o menor de edad.

E = int(input("Ingrese su edad "))
for x in range(0, E):
    print(x + 1)
if (E<18):
        print("Ud es menor de edad")
else:
        print("Ud es mayor de edad")
        
#Ejercicio 3: Escribir un programa que pida al usuario un numero entero positivo y muestre por pantalla los numeros impares desde 1 hasta ese numero separados por comas.

Num = int(input("Ingrese un numero "))
if (Num > 0): 
    for x in range (0, Num + 1):
        if x % 2 != 0:
            print(x, end=", ")

#Ejercicio 4: Escribir un programa que pida al usuario un numero entero y mmuestre por pantalla la tabla de multiplicar del 1 al 10. Multiplicados por el numero ingresado.

num = int(input("Ingrese numero " ))
for x in range (1, 11,):
    Mul = num * x
    print (num, " por ", x, " = ", Mul)
    