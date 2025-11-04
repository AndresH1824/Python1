print ("Menu")
print ("1. Primera pregunta")
print ("2. Segunda pregunta")
print ("3. Tercera pregunta")
print ("4. Salir")
OPC = int(input("Ingrese su opcion "))
if (OPC == 1):
        print ("Cual es tu color favorito?")
        Rpt = input ("Responder: ")
        print ("Su color favorito es el: ", Rpt)
elif (OPC == 2):
        print ("Cual es tu comida favorita?")
        Rpt = input ("Responder: ")
        print ("Su comida favorita es: ", Rpt)
elif (OPC == 3):
        print ("Cual es tu animal favorito?")
        Rpt = input ("Responder: ")
        print ("Su animal favorito es el:", Rpt)
else: 
        print ("Usted ha salido")