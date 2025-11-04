tareas = ["Tarea 1: estudiar python", "Tarea 2: estudiar java", "Tarea 3: estudiar c++"]

#archivo = open("tareas3.txt", "w")

#for tarea in tareas:
#    archivo.write(tarea + "\n")
    
#archivo.close()

''' 
"r" -> read -> leer
"w" -> write -> escribir
"a" -> append -> agregar
"x" -> create -> crear
"b" -> binary -> binario
"t" -> text -> texto
"+" -> update -> actualizar
"r+" -> read and write -> leer y escribir
"w+" -> write and read -> escribir y leer
"a+" -> append and read -> agregar y leer
"x+" -> create and read -> crear y leer
"b+" -> binary and read -> binario y leer
"t+" -> text and read -> texto y leer
"u+" -> update and read -> actualizar y leer
'''


with open("tareas3.txt", "r") as archivo:
    #lineas = archivo.readlines()
    #print(lineas)
    for linea in archivo:
        print(linea.strip())
    
nueva_tarea = "tarea 4: ir al parque 😊"
with open("tareas3.txt", "a", encoding="utf-8") as archivo2:
    archivo2.write(nueva_tarea + "\n")