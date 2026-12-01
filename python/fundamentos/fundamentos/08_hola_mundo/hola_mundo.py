# 🎯 Objetivo principal
# Practicar la concatenación de cadenas y la ejecución de archivos en Python, usando distintos métodos para combinar textos y variables.

# ❓ ¿Por qué es importante?
# La mayoría de los lenguajes de programación inician con el clásico “Hola, mundo”. Pero más allá de la tradición, comprender cómo manejar textos y variables es esencial para todo programador o programadora. Podrás mostrar mensajes personalizados, trabajar con datos de usuarios (por ejemplo, en redes sociales o videojuegos) y, en general, comunicarte con quien use tu programa.

# 📝 Instrucciones
# 📄 Crea un nuevo archivo y nómbralo hola_mundo.py

# 🖥️ Abre el archivo en tu editor (VS Code, PyCharm, Replit, o el que prefieras)

# 🧪 Primera prueba:

# Imprime en pantalla el texto Hola, mundo usando una sola línea de código.
# Ejecuta tu archivo para comprobar que el mensaje aparezca correctamente.
# 👋 Saluda con tu nombre (Concatenación con coma y +):

# Declara una variable nombre con tu nombre o apodo.
# Imprime la frase Hola, <tu nombre> de dos maneras distintas. Por una parte, usando la concatenación con comas y por otra la concatenación con el símbolo +.
# Ejecuta el archivo después de cada forma de concatenación para confirmar que funciona.
# 🍀 Presenta tu número de la suerte:

# Declara una variable numero con tu número de la suerte.
# Imprime la frase Mi número de la suerte es el <numero>! de dos maneras distintas. Por una parte, usando la concatenación con comas y por otra la concatenación con el símbolo +.
# Observa que la segunda forma podría lanzar un error si intentas sumar un número con una cadena. Resuélvelo utilizando la conversión de tipo (por ejemplo: str(numero)).
# 🍕 Comparte tus gustos:

# Declara dos variables llamadas comida1 y comida2 que representen tus comidas favoritas.
# Imprime la frase ¡Me encanta comer <comida1> y <comida2>! de dos maneras distintas. Por una parte, usando format() y por otra usando f-strings.
# 💥 Desafío bonus:

# Explora otros métodos de cadenas en Python. Por ejemplo, podrías usar upper(), lower(), replace(), o cualquier otro que te parezca interesante.
# Agrega un par de líneas de código extra en tu archivo hola_mundo.py para mostrar cómo funcionan.
# ▶️ Ejecuta tu archivo y verifica que todos los saludos se vean como esperas. Si encuentras errores, revísalos y corrígelos.

# 💡 Tips
# ▶️ Para ejecutar tu archivo, asegúrate de que estás en la misma carpeta donde se encuentra hola_mundo.py. Luego, en la terminal, escribe python hola_mundo.py o python3 hola_mundo.py, según tu configuración.

# ⚠️ Si obtienes un error del tipo TypeError relacionado con la concatenación, prueba convertir números a cadena usando str().
# 😋 Elige comidas, personajes, números y nombres que te resulten relevantes o divertidos. Así practicarás mientras personalizas tus ejemplos.
# 📚 Contenidos que estás aplicando
# 📝 Creación y ejecución de archivos Python.
# 🔤 Declaración de variables y manipulación de tipos de datos (strings, enteros).
# ➕ Concatenación de cadenas usando comas, el operador +, format(), y f-strings.
# 🔄 Conversión de tipos (ej. int a str).
# 🛠️ Introducción a métodos de cadena como upper(), lower(), replace(), etc.
# 💬 Pregunta guía y reflexión
# ¿Cómo crees que podrías aplicar este manejo de cadenas en un proyecto más grande, como una app de mensajería, un videojuego o una web interactiva?

# 🏁 Resultado esperado 
# Al finalizar, contarás con un archivo hola_mundo.py que demuestre distintas formas de concatenar y mostrar textos y números. Sabrás ejecutar tu programa, interpretar errores comunes y modificar las variables a tu gusto para personalizar tus mensajes.

# 💻 Código fuente
# Archivo hola_mundo.py con instrucciones.

# hola_mundo.py (Versión SIN respuestas)


# 1. Imprime "Hola, mundo"
#    Reemplaza el comentario con el código necesario para que, al ejecutar,
#    aparezca en pantalla la frase "Hola, mundo".
#    Ejemplo de uso: print("Mensaje")
# ---------------------------------------------------------------
# (tu código aquí)

print("Hola, mundo")


# 2. Imprime "Hola, Valeria" con el nombre en una variable
#    a) Concatenación usando comas
#    b) Concatenación usando +
# ---------------------------------------------------------------
nombre = "Valeria"


# a) Usando comas
# (tu código aquí)

print("Hola,", nombre)

# b) Usando +
# (tu código aquí)

print("Hola, " + nombre)


# 3. Imprime "Hola 156!" con el número en una variable
#    a) Usando comas
#    b) Usando + (esto podría dar error si no conviertes el número a str)
# ---------------------------------------------------------------
numero = 156

# a) Usando comas
# (tu código aquí)

print("Hola", numero, "!")
# b) Usando +
# (tu código aquí)
print("Hola " + str(numero) + "!")  # Convertimos numero a str para evitar TypeError
# BONUS: Corrige el error con conversión de tipos si aparece.



# 4. Imprime "Me encanta comer X e Y" con dos de tus comidas favoritas
#    a) Usando .format()
#    b) Usando f-strings
# ---------------------------------------------------------------
comida1 = "pizza"
comida2 = "hamburguesa"


# a) Con .format()
# (tu código aquí)
print("¡Me encanta comer {} y {}!".format(comida1, comida2))

# b) Con f-string
# (tu código aquí)

print(f"¡Me encanta comer {comida1} y {comida2}!")


# Desafío bonus: Usa al menos un método de cadena adicional.
# Ejemplo: .upper(), .lower(), .replace(), etc.
# ---------------------------------------------------------------
# (tu código aquí)
print(f"¡ME ENCANTA COMER {comida1.upper()} Y {comida2.upper()}!")  # Usando .upper() para mostrar las comidas en mayúsculas

letras = ["p", "i", "z", "z", "a", "n", "g"]
print(f"me encanta comer {letras[0] + letras[1] + letras[5] + letras[6] + letras[4]}")

#desafío extra: crear una lista con las letras separadas de la palabra
#"Parangutirimicuaro"
# crear 4 variables con las letras de la palabra y luego imprimir la palabra completa usando concatenación
parangutirimicuaro = ["p", "a", "r", "a", "n", "g", "u", "t", "i", "r", "i", "m", "i", "c", "u", "a", "r", "o"]
rimar = parangutirimicuaro[2] + parangutirimicuaro[8] + parangutirimicuaro[11] + parangutirimicuaro[1] + parangutirimicuaro[2]
parar = parangutirimicuaro[0] + parangutirimicuaro[1] + parangutirimicuaro[2] + parangutirimicuaro[3] + parangutirimicuaro[2]
girar = parangutirimicuaro[5] + parangutirimicuaro[8] + parangutirimicuaro[11] + parangutirimicuaro[1] + parangutirimicuaro[2]
tirar = parangutirimicuaro[7] + parangutirimicuaro[8] + parangutirimicuaro[2] + parangutirimicuaro[1] + parangutirimicuaro[2]

print(f"""Cuando comienzo a {rimar} ya no puedo {parar}
Porque de pronto mi mente comienza a {girar}
Y es que al momento que empiezo a divagar 
Me doy cuenta que no puedo dejar de flow {tirar}""")