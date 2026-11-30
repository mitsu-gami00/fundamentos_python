lista_vacia = []
lista_compras = ['tomate', 'pan', 'queso', 'jamón']
# A diferencia de otros lenguajes, las listas en Python pueden tener distintos tipos de datos, cadenas, números, inclusive otras listas o tuplas.

lista_especial = [1, 2, ['a', 'b', 'c'], True]
# Otra característica interesante de las listas en Python es que puedes combinarlas y duplicar valores de una manera muy sencilla utilizando los operadores + y *. Si “sumas” dos listas, se creará una nueva lista que contiene todos los valores de ambas listas combinadas. De igual manera, si “multiplicas” una lista por un número entero, copiará todos los valores esa cantidad de veces y creará una nueva lista con todos los valores copiados. Veamos el siguiente ejemplo:

verso1 = ['dale', 'a', 'tu', 'cuerpo']
verso2 = ['alegria', 'macarena']
estrofa = verso1 + verso2
print(estrofa)
cancion = 3 * estrofa
print(cancion)

# A través de concatenación y multiplicación de listas,
#escribe la canción “Dale a tu cuerpo alegría, Macarena” completa 

#estructura de la canción:
#coro x3
#estrofa x2
#coro x4

Nverso1 = ['Macarena', 'tiene', 'un', 'novio', 'que', 'se', 'llama', 'Que', 'se', 'llama', 'de', 'apellido', 'Vitorino']
Nverso2 = ['Y', 'en', 'la', 'jura', 'de', 'bandera', 'del', 'muchacho', 'Se', 'la', 'dio', 'con', 'dos', 'amigos', 'ay']
estrofa = Nverso1 + Nverso2
coro = ['dale', 'a', 'tu', 'cuerpo', 'alegria', 'macarena', ' que', 'tu', 'cuerpo', 'es', 'pa', 'darle', 'alegria', 'y', 'cosa', 'buena', 'dale', 'a', 'tu', 'cuerpo', 'alegria', 'macarena', 'hey', 'macarena' ' ']
Ncancion = 3 * ' '.join(coro) + 2 * ' '.join(estrofa) + 4 * ' '.join(coro)
print(Ncancion)


# 🗂️ Acceder a los valores
# Regresando a la analogía de la cajonera, cada cajón está numerado comenzando por el 0. Nuestro primer cajón (índice 0) tiene “pantalones”, el segundo cajón (índice 1) tiene “camisas”, y así por cada cajón. Cada cajón está representado por un número, al cual lo conocemos como índice; este sirve como dirección/posición única que apunta a cada ítem dentro del mueble. Para acceder a ellos lo haremos de la siguiente manera:

cajonera = ["pantalones", "camisetas", "calcetines"]
print(cajonera[0]) #Accedemos al cajón con índice 0. Imprime: "pantalones"
print(cajonera[1]) #Accedemos al cajón con índice 1. Imprime: "camisetas"
print(cajonera[2]) #Accedemos al cajón con índice 2. Imprime: "calcetines"
cajonera[1] = "sueters" #Cambiamos el valor del cajón con índice 1
print(cajonera) #Imprime: ['pantalones', 'sueters', 'calcetines']
# 🧰 Manipular listas
# Como mencionamos anteriormente, las listas son dinámicas, por lo que a través de la función .append() podemos agregar elementos. Esta función agrega un nuevo elemento al final de la lista dada.

cajonera.append("vestidos") #Agregamos "vestidos" al final de la lista
print(cajonera) #Imprime: ['pantalones', 'sueters', 'calcetines', 'vestidos']
# ✂️ Slicing
# Algo de gran utilidad en Python es algo llamado Slicing o “Troceado”, que nos permite regresar una copia de parte de nuestra lista en base a índices específicos. La síntaxis utilizada es: [x:y], donde x es el índice inicial y y el índice final.
# añadir 4 elementos más a la cajonera.

cajonera.append("blusas")
cajonera.append("faldas")
cajonera.append("plugs")
cajonera.append("mallas")

print(", ".join(cajonera)) #Imprime: pantalones, sueters, calcetines, vestidos, blusas, faldas, plugs, mallas


lista_grande = [2, 4, 6, 8, 10, 12, 14, 16]
print(lista_grande[3:]) #Imprime:[8, 10, 12, 14, 16]
print(lista_grande[:6]) #Imprime:[2, 4, 6, 8, 10, 12]
print(lista_grande[3:6]) #Imprime:[8, 10, 12]

# Ejercicio: crear una lista de numeros del 3 al 30 de 3 en 3
# y utilizar slicing para imprimir los siguientes numeros:
# 1° Entre 9 y 15
# 2° superiores a 21
# 3° inferiores a 18      troll
# 4° entre 15 y 27

lista_numeros = list(range(3, 31, 3)) 
print(lista_numeros[2:5]) #Imprime: [9, 12, 15]
print(lista_numeros[6:]) #Imprime: [24, 27, 30]
print(lista_numeros[:6]) #Imprime: [3, 6, 9, 12, 15, 18]
print(lista_numeros[4:9]) #Imprime: [15, 18, 21, 24, 27]

# 🛠️ Funciones integradas
# Existen múltiples funciones integradas que pueden utilizarse para secuencias todas las secuencias, incluídas tuplas y cadenas. Pero, ¿a qué nos referimos con secuencia? Piensa en una secuencia como cualquier cosa sobre la que podamos recorrer. A continuación te presentamos una función que utilizarás constantemente:

# len(secuencia) #Regresa la cantidad de elementos en la secuencia.
# vocales = ['a', 'e', 'i', 'o', 'u']
# print(len(vocales)) #Imprime: 5
 
# Ejemplos:
numerosAleatorios = [67, 6767, 676767, 69, 6769, 420, 61]
print(len(numerosAleatorios)) #Imprime: 7
print(max(numerosAleatorios)) #Imprime: 676767
print(min(numerosAleatorios)) #Imprime: 61
print(sorted(numerosAleatorios)) #Imprime: [61, 67, 69, 420, 6767, 6769, 676767]


# 📏 Ejemplos de funciones para secuencias
# len(secuencia) #devuelve la longitud (cantidad de elementos) de una secuencia.
# max(secuencia) #devuelve el valor más alto en una secuencia.
# min(secuencia) #devuelve el valor más bajo en una secuencia.
# sorted(secuencia) #devuelve una secuencia ordenada.
# Encuentra más funciones integradas que te pueden ser de utilidad aquí.
# 🧪 Métodos específicos de Listas
# Ya vimos que con el método .append() agregamos elementos al final de nuestra lista, este es un ejemplo de un método integrado para listas. Los métodos que veremos a continuación son únicamente para listas y no podrán ser utilizados para otros tipos de datos. La sintaxis de estos métodos es colocar primero la lista, seguida de un punto y después el método, como por ejemplo:

frozen = ["Elsa", "Anna", "Olaf"]
frozen.pop() #Sintaxis: nombre_lista.funcion()
print(frozen) #Imprime: ['Elsa', 'Anna']
# Algunos métodos comunes para las listas son:

listaSeries = ['Breaking Bad', 'Game of Thrones', 'The Office', 'Friends', 'Doctor House', 'Gotham', 'the Big Bang Theory']

listaSeries.reverse() #Invierte el orden de los elementos en la lista.
print(listaSeries) #Imprime: ['the Big Bang Theory', 'Gotham', 'Doctor House', 'Friends', 'The Office', 'Game of Thrones', 'Breaking Bad']
listaSeries.append()

# list.append(valor): añade un valor al final de la lista.
# list.pop(índice): elimina un valor en la posición dada. Si no se pasa ningún parámetro, se eliminará el último valor en la lista.
# list.index(valor): devuelve el índice (posición) del valor dado si existe en la lista y genera un error si no existe.
# list.reverse(): invierte el orden de los elementos, en su lugar.*
# list.sort(): ordena los elementos de menor a mayor, o alfabéticamente para cadenas.
# Existen muchísimos métodos más, te invitamos a leer la documentación para aprender más sobre ellos aquí.