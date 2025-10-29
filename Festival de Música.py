# Clase base de todos los artistas
class Artista:
    def __init__(self, nombre, genero, popularidad):
        self.nombre = nombre
        self.genero = genero
        self.popularidad = popularidad

    def presentarse(self):
        print(f"¡Hola! Soy {self.nombre} y mi estilo es {self.genero} ")

    def actuar(self):
        print(f"{self.nombre} está dando lo mejor de sí en el escenario...")

    def despedirse(self):
        print(f"¡Gracias por escucharme! Espero que lo hayan disfrutado ")


# Subclase para cantantes
class Cantante(Artista):
    def __init__(self, nombre, genero, popularidad, cancion_mas_popular):
        super().__init__(nombre, genero, popularidad)
        self.cancion_mas_popular = cancion_mas_popular

    def actuar(self):
        print(f"{self.nombre} canta su éxito '{self.cancion_mas_popular}' con toda la energía ")


# Subclase para DJs
class DJ(Artista):
    def __init__(self, nombre, genero, popularidad, estilo):
        super().__init__(nombre, genero, popularidad)
        self.estilo = estilo

    def actuar(self):
        print(f"El DJ {self.nombre} mezcla temas de estilo {self.estilo}, ¡el público no puede dejar de bailar!")


# Subclase para bandas
class Banda(Artista):
    def __init__(self, nombre, genero, popularidad, integrantes):
        super().__init__(nombre, genero, popularidad)
        self.integrantes = integrantes

    def actuar(self):
        print(f"La banda {self.nombre} con {self.integrantes} integrantes toca un poderoso solo de guitarra ")


# Función que hace que todos los artistas actúen
def iniciar_festival(lista_artistas):
    for artista in lista_artistas:
        artista.presentarse()
        artista.actuar()
        artista.despedirse()
        print(" Fin de la actuación \n")


# Programa principal
def main():
    print("¡Bienvenidos al Festival de Música! ")
    lista_artistas = []

    cantidad = int(input("¿Cuántos artistas se presentarán? "))

    for i in range(cantidad):
        print(f"\n--- Artista {i+1} ---")
        tipo = input("Tipo de artista (Cantante/DJ/Banda): ").strip().lower()
        nombre = input("Nombre del artista: ")
        genero = input("Género musical: ")
        popularidad = int(input("Popularidad (1-100): "))

        if tipo == "cantante":
            cancion = input("Canción más popular: ")
            artista = Cantante(nombre, genero, popularidad, cancion)
        elif tipo == "dj":
            estilo = input("Estilo de música: ")
            artista = DJ(nombre, genero, popularidad, estilo)
        elif tipo == "banda":
            integrantes = int(input("Número de integrantes: "))
            artista = Banda(nombre, genero, popularidad, integrantes)
        else:
            print("Tipo no reconocido, se creará un artista genérico.")
            artista = Artista(nombre, genero, popularidad)

        lista_artistas.append(artista)

    print("\n ¡Que comience el festival! \n")
    iniciar_festival(lista_artistas)


# Ejecutar programa
if __name__ == "__main__":
    main()
