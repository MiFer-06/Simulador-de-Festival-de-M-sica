# NOMBRE: Fernanda Michelle Solano Sánchez                        
# No.CONTROL: 24150931

En este codigo ponemos en practica la herencia y el polimorfismo, en una simulacion donde se guardan los artistas apresentarse con sus datos, como genero musical, nombre, numero de participantes en la bannda y 
se menciona la cancion mas famosa del artista.

La herencia se usa cuando creamos subclases que heredan de la clase base Artista.
O seá que las subclases reciben todos los atributos y métodos de la clase Artista y pueden agregar cosas nuevas
** Todas  hereda de Artista **
class Cantante(Artista):  
class DJ(Artista):        
class Banda(Artista):     


El polimorfismo ocurre cuando llamamos al mismo método en distintos objetos, pero cada uno se comporta diferente según su clase.
En otras palabras, usamos el mismo nombre de método (actuar()), pero cada tipo de artista tiene su propia versión.

artista.actuar() es polimórfico porque:

Si artista es un Cantante, imprime:
"canta su éxito ..."

Si artista es un DJ, imprime:
"mezcla temas de estilo ..."

Si artista es una Banda, imprime:
"toca un poderoso solo de guitarra"
