#Solo pone la primera letra a mayucula
print ("Menu")
print ("GET")
print ("POST")
print ("PUT")
print ("DELETE")
print ("SALIR")
method = input("Ingrese opcion: ").capitalize()

match method: 
     case "Case":
         print ("Creating resource...")
     case "Post":
         print ("Creating resource...")
     case "Put":
         print ("Creating resource...")
     case "Delete":
         print ("Creating resource...")
     case _:
         print ("Creating resource...")