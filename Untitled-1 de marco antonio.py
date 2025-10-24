nombres = ["daniel","enricke","armando","gabriel","ricardo","raul","marco","antonio","mateo",]
vocales = ("a","e","i","o","u",)
inicio_vocal = 0
for nombre in nombres:
    if nombre [0] in vocales:
     inicio_vocal += 1


print("nombres que inician con vocal:", inicio_vocal)

mas_de_10 =0

for nombre in nombres:
    if len(nombre.replace("",""))> 10:
         mas_de_10 +=1
print("nombre con mas de 10 caracteres (sin espacio):", mas_de_10)

nombres_ordenados = sorted(nombres)

print("primeros 3 nombres en orden alfabetico:")
for nombre in nombres_ordenados[:3]:
    print(nombre)
con_y=[]
for nombre in nombres:
                    
     if "g"in nombre:
         con_y.append(nombre)
print("nombre que contienen la letra g:")
for nombre in con_y:
    print(nombre)