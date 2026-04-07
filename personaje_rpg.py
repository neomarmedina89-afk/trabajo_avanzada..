from abc import ABC, abstractmethod

class personaje_rpg(ABC):
    def __init__(self, nombre, clase_personaje, faccion):
        self.nombre = nombre
        self.clase_personaje = clase_personaje
        self.faccion = faccion

    @abstractmethod
    def atacar(self):
        pass

    @abstractmethod
    def __str__(self):
        pass

class habilidades_magicas():
    def __init__(self, escuela_magia="Fuego"):
        self.escuela_magia = escuela_magia

    def lanzar_hechizo(self):
        print(f"Lanzando un hechizo de {self.escuela_magia}!")

class inventario_equipamiento():
    def __init__(self, arma="Espada"):
        self.arma = arma

    def equipar(self):
        print(f"Equipando el arma: {self.arma}")

class heroe(personaje_rpg, habilidades_magicas, inventario_equipamiento):
    def __init__(self, nombre, clase_personaje, faccion, escuela_magia, arma, nivel):
        personaje_rpg.__init__(self, nombre, clase_personaje, faccion)
        habilidades_magicas.__init__(self, escuela_magia)
        inventario_equipamiento.__init__(self, arma)

        self._nivel = None
        self.nivel = nivel

    def atacar(self):
        print(f"'{self.nombre}' ({self.clase_personaje}) entra en combate!")
        self.equipar()
        self.lanzar_hechizo()
        print(f"Nivel del héroe: {self.nivel}")

    def __str__(self):
        return f"Héroe: {self.nombre} ({self.clase_personaje}) - Facción: {self.faccion}"

    @property
    def nivel(self):
        return self._nivel

    @nivel.setter
    def nivel(self, valor):
        if not isinstance(valor, int) or valor < 1:
            print(f" Error: El nivel de '{self.nombre}' debe ser un entero mayor a 0.")
        else:
            self._nivel = valor
            print(f"Nivel asignado: {self._nivel}")

if __name__ == "__main__":
    heroe1 = heroe("Aldric", "Mago", "Alianza", "Hielo", "Bastón de Cristal", 35)
    heroe2 = heroe("Seraphina", "Paladín", "Horda", "Luz", "Martillo Sagrado", 72)
    heroe3 = heroe("Zyrax", "Nigromante", "Neutral", "Sombra", "Guadaña Oscura", 50)

    print("\n DEMOSTRACIÓN DE POLIMORFISMO Y MÉTODOS HEREDADOS ---")
    grupo = [heroe1, heroe2, heroe3]

    for personaje in grupo:
        print(f"\n info: {personaje}")
        print(personaje.atacar())

    print("\n prueba de validación")
    print(f"Lectura del nivel de {heroe1.nombre}: {heroe1.nivel}")
    print("\n vamos a actualizar el nivel a 80...")
    heroe1.nivel = 80
    print(f" el nuevo nivel es: {heroe1.nivel}")
    print("\n vamos a actualizar el nivel a -5...")
    heroe1.nivel = -5
    print(f"Lectura tras intento fallido: {heroe1.nivel}")
