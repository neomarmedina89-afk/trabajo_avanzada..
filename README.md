# Sistema de Personajes RPG — POO Avanzada en Python

Este proyecto es una implementación avanzada de **Programación Orientada a Objetos (POO)** en Python.  
Utiliza la analogía de un sistema de personajes de un RPG (videojuego de rol) para demostrar los conceptos críticos de ingeniería de software requeridos en la asignatura de Programación.

---

##  Objetivos del Proyecto

Desarrollar un sistema robusto que integre:

1. **Abstracción** mediante el módulo `abc`.
2. **Herencia Múltiple** para la composición de funcionalidades.
3. **Encapsulamiento** con validación lógica de datos (decoradores `@property` y `@setter`).
4. **Polimorfismo** en la ejecución de métodos heredados.

---

##  Arquitectura del Software

El sistema se divide en **tres capas de clases**:

### 1. Clase Base Abstracta — `personaje_rpg`

Define el **contrato esencial**. Ningún personaje puede existir sin `nombre`, `clase_personaje` y `faccion`.  
Obliga a las clases hijas a implementar:

- `atacar()`: La lógica de combate del personaje.
- `__str__()`: La representación formal de la ficha técnica.

### 2. Módulos de Apoyo (Mixins)

| Clase                    | Atributo clave    | Método aportado      | Descripción                                              |
|--------------------------|-------------------|----------------------|----------------------------------------------------------|
| `habilidades_magicas`    | `escuela_magia`   | `lanzar_hechizo()`   | Gestiona la escuela de magia del personaje (Fuego, Hielo, etc.) |
| `inventario_equipamiento`| `arma`, `armadura`| `equipar()`          | Gestiona el arma y la **armadura encapsulada** con validación |

> **Nota:** `inventario_equipamiento` ya aplica encapsulamiento en su atributo `_armadura`, que solo acepta valores del conjunto: `["Cuero", "Malla", "Placas", "Tela", "Sin armadura"]`.

### 3. Clase Final — `heroe`

Es el **núcleo del sistema**. Hereda de las tres clases anteriores y aplica **Encapsulamiento Robusto** adicional:

- El atributo `_nivel` es privado.
- Se accede mediante `@property` (Getter).
- Se modifica mediante un `@setter` que valida que el nivel esté entre **1 y 100** y sea un entero.


## ▶️ Ejemplo de Uso

```python
# Instanciación de un objeto
heroe1 = heroe("Aldric", "Mago de Combate", "Alianza", "Hielo", "Bastón de Cristal", "Tela", 35)

# Polimorfismo: método abstracto implementado
print(heroe1)
heroe1.atacar()

# Prueba de encapsulamiento — nivel inválido
heroe1.nivel = 150   # Disparará un error de validación
heroe1.nivel = "máximo"  # También disparará error

# Prueba de encapsulamiento — armadura inválida
heroe1.armadura = "Dragón Legendario"  # Disparará un error de validación
```

