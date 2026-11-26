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
