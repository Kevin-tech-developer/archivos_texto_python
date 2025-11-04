import csv
import pandas as pd
'''
with open("estudianntes.csv", "r", encoding="utf-8") as archivo:
    lector = csv.reader(archivo) #lee el archivo como un dataFrame
    for fila in lector:
        print(fila)
        

df = pd.read_csv("estudianntes.csv") #lee el archivo como un dataframe
print(df.head())
print(df.info())
'''

#creacion de una dataframe(x,y)
df2 = pd.DataFrame({
    "nombre": ["ana", "anderson"],
    "edad": [25,30],
    "ciudad": ["ibague", "bogota"]
})

print("dataframe 2")
print(df2)

df2.to_csv("df2.csv", index=False) #guardamos el archivo como un csv
#index=False= esto dice que no guarde la columnas de los indices en el archivo

df = pd.read_csv("estudianntes.csv")

#INSPECCION DE DATOS
#informacion general
df2.info()
 
#estadisticas descriptivas
print(df.describe())

#primeras 5 filas
print(df.head())

#ultimas 5 filas
print(df.tail())

#dimenciones(filasxcolumnas)
print(df.shape)
print(type(df.shape))

#nombres de las columnas
print(df.columns)
print(type(df.columns))

#indices
print(df.index)

#SELECCION DE DATOS
#llama una columna(serie)
print(df["Nombre"])
print(df[["Edad", "Nombre"]])

#seleccionar filas
print(df.iloc[0])
print(df.iloc[0:2])
print(df.loc[df["Edad"] >22])

#filtrar datos
print(df[df["Edad"] > 22])

#df["institucion"] = ["dev senior", "unad", "ibero", "unibague"]
df["institucion"] = "dev senior"

df.drop("Edad", axis=1, inplace=True)
#axis= significa que si 1= afecta columnas y 0=afecta filas
#inplace = significa que afecta el df orifinal si es True y si no devulve una copia pero noa fecta al original

print(df)