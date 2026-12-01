#Función, argumentos y parámetros

#A estas alturas, ya te manejas bien con las funciones,
#puesto que sabes cómo invocarlas y declararlas.
#Profundicemos un poco más y descubramos algunas características nuevas de las funciones.

#En primer lugar, conviene diferenciar entre los términos "argumento" y "
#  parámetro " . Los parámetros representan lo que una función
#  acepta; son los nombres que aparecen en la definición de la
#  función. Por otro lado, los argumentos son los valores que
# pasamos a una función al llamarla. Analizaremos tanto los
#  argumentos como los parámetros más adelante.

#Argumentos posicionales
Hay diferentes maneras de asignar argumentos a una función.
En primer lugar, puedes hacerlo simplemente por posición .
 En este caso, los valores se asociarán con los parámetros
 en el orden en que los pasaste a tu función, de izquierda
 a derecha . Estos argumentos se denominan posicionales o no
 son palabras clave .

def subtract(x, y):
    return x - y

subtract(11, 4)  # 7
subtract(4, 11)  # -7

Al intercambiar los números en la segunda llamada a la función,
obtuvimos un resultado diferente. Por lo tanto, se puede
observar que el orden determina cómo se asignan los argumentos.

#Argumentos con nombre

#Otra forma de asignar argumentos es por nombre .
#  A veces, es posible que desee controlar el orden
#  en que se pasan los valores. Ahí es donde entran
# en juego los argumentos con nombre o argumentos de
#  palabra clave .

def greet(name, surname):
    print("Hello,", name, surname)


# Non-keyword arguments
greet("Willy", "Wonka")               # Hello, Willy Wonka

# Keyword arguments
greet(surname="Wonka", name="Willy")  # Hello, Willy Wonka


#El orden no importa aquí, ya que los parámetros se comparan
#  por nombre. Sin embargo, los argumentos con nombre siempre
#  se escriben después de los argumentos sin nombre cuando se
# llama a una función:

greet("Frodo", surname="Baggins")  # Hello, Frodo Baggins
greet(name="Frodo", "Baggins")     # SyntaxError: positional argument follows keyword argument

#Asegúrate de mencionar cada parámetro una sola vez .
#  Para entender por qué esto es importante, pensemos
# en lo que sucede cada vez que llamamos a una función.
#  De hecho, los argumentos se inicializan para que todas
#  las operaciones con los valores de esta función
# comiencen desde cero. No se puede inicializar un
# argumento dos veces, así que si ya se ha pasado un valor
# y se ha asociado con algún parámetro, los intentos de asignar
# otro valor a ese mismo nombre fallarán.

def greet(name, surname):
    print("Hello,", name, surname)


greet("Clementine", name="Rose")
# TypeError: greet() got multiple values for argument 'name'

#Los nombres son importantes

#Hemos cubierto los principales errores que puedes encontrar.
#  Por supuesto, puede haber más parámetros en una función:

def responsibility(developer, tester, project_manager, designer):
    print(developer, "writes code")
    print(tester, "tests the system")
    print(project_manager, "manages the product")
    print(designer, "develops design")

#Tenga en cuenta que cuando utilizamos argumentos con nombre,
#  lo importante son los nombres, no las posiciones. Por lo tanto,
#  el siguiente ejemplo funcionará correctamente:


responsibility(project_manager="Sara", developer="Abdul", tester="Yana", designer="Mark")
# Abdul writes code
# Yana tests the system
# Sara manages the product
# Mark develops design

#Sin embargo, si llamamos a la función con el mismo orden de nombres,
#  pero sin argumentos con nombre , entonces la salida será incorrecta,
#  con responsabilidades mixtas:

responsibility("Sara", "Abdul", "Yana", "Mark")
# Sara writes code
# Abdul tests the system
# Yana manages the product
# Mark develops design

#De esta forma, Python conoce los nombres de los argumentos
# que acepta nuestra función. Podemos pedirle a Python que nos
#  los recuerde mediante la función integrada help().

help(responsibility)
# Help on function responsibility in module __main__:
# responsibility(developer, tester, project_manager, designer)

#Tiempo PEP

#Vuelve a mirar la función declarada y las llamadas a funciones que
# se muestran en este tema: ¿ greet(name="Willy", surname="Wonka")
# Has notado que faltan espacios alrededor del signo de igualdad?
# Su ausencia no es casual. Según la convención de PEP 8 ,
# no se deben poner espacios alrededor =de los argumentos con nombre.

#Resumen
#Ahora que hemos analizado algunas características avanzadas de las funciones, hagamos un resumen:
# Existe una distinción entre parámetros y argumentos .
# Puedes pasar argumentos a una función por posición y por nombre .
#El orden en que se declaran los parámetros es importante, al igual que el orden en que se pasan los argumentos a una función.
#La help()función puede indicarle los argumentos de la función por su nombre.
