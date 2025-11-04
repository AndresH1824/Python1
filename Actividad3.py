Edad = 0
Altura = 0
Nper = int(input("Ingrese numero de personas " ))
if (Nper < 0):
    print("Error, numero invalido")
else:
    for x in range (1, Nper + 1):
        print("Solicitando datos personas #", x)
        Nom = input("Ingrese nombre " )
        Edadp = int(input("Ingrese edad "))
        alt = float(input("Ingrese su altura "))
        Edad = Edad + Edadp
        Altura = Altura + alt
    PromEd = Edad / Nper
    PromA = Altura / Nper
if (Edad < 15 and Altura < 1.55):
    print("Su promedio de edad es:", PromEd, "Su promedio de altura es:", PromA, "Su altura es un poco baja para su edad")
if (Edad > 15 and Altura > 1.55):
    print("Su promedio de edad es:", PromEd, "Su promedio de altura es:", PromA, "Puedes llegar a ser alto")
else:
    print("Su promedio de edad es:", PromEd, "Su promedio de altura es:", PromA, "Tu promedio de altura es bueno")


        
    
    