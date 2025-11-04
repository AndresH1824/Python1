#Convierte todo a mayusculas
print ("Menu")
print ("GET")
print ("POST")
print ("PUT")
print ("DELETE")
print ("SALIR")

method = input("Ingrese opcion: ").upper()

match method: 
     case "CASE":
         print ("Creating resource...")
     case "POST":
         print ("Creating resource...")
     case "PUT":
         print ("Creating resource...")
     case "DELETE":
         print ("Creating resource...")
     case _:
         print ("Creating resource...")