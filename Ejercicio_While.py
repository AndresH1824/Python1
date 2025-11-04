print ("Menu")
print ("GET")
print ("POST")
print ("PUT")
print ("DELETE")
print ("SALIR")
Opc = input("Ingrese opcion: ").upper()
while (Opc != "SALIR"):
    match Opc: 
     case "CASE":
         print ("El metodo que eligio fue case")
     case "POST":
         print ("El metodo que eligio fue post")
     case "PUT":
         print ("El metodo que eligio fue put")
     case "DELETE":
         print ("El metodo que eligio fue delete")
     case "GET":
         print ("El metodo que eligio fue get")
    print ("Menu")
    print ("GET")
    print ("POST")
    print ("PUT")
    print ("DELETE")
    print ("SALIR")
    Opc = input("Ingrese opcion: ").upper()
print ("Usted se salio")