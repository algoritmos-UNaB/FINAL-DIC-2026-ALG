# Examen — Pokédex



**Cátedra:** 00184 — Algoritmos y Estructuras de Datos  
**Cuatrimestre:** C2 2026  
**Tema:** Pokédex  
**Lenguaje:** Python 3  
**Puntaje:** 100 puntos

Cada ejercicio corresponde a una fila del mapa del dominio de la consigna (sección 2). Las excepciones no tienen ejercicio propio: se implementan en el ejercicio donde el dominio las necesita.

## Condiciones

- Un archivo por ejercicio, en la carpeta `pokedex/`: `ejercicio1.py` … `ejercicio10.py`. Los ejercicios posteriores pueden importar los anteriores.
- La muestra de especies está en `pokedex/especies.csv`.
- La pregunta teórica se responde en el mismo archivo, en un comentario que empiece con `# TEORIA`.
- Biblioteca estándar de Python. En búsqueda y ordenamiento no se aceptan `sorted`, `list.sort` ni `bisect`.
- `Pila` y `Cola` se apoyan en `ListaSimple`. Un `list` de Python como almacenamiento de esos TAD no cumple el ejercicio.
- Cada excepción propia hereda de `Exception`. El mensaje puede ser breve. No se usa `except:` sin tipo.
- Las clases de un ejercicio se reutilizan en los siguientes. No hace falta redefinirlas.

## Datos de este examen

Especies:

| numero | nombre | primario | secundario | vitalidad | fuerza | resistencia | rapidez | region |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 252 | Treecko | Planta | | 40 | 45 | 35 | 70 | 3 |
| 253 | Grovyle | Planta | | 50 | 65 | 45 | 95 | 3 |
| 254 | Sceptile | Planta | | 70 | 85 | 65 | 120 | 3 |
| 280 | Ralts | Psiquico | Hada | 28 | 25 | 25 | 40 | 3 |
| 281 | Kirlia | Psiquico | Hada | 38 | 35 | 35 | 50 | 3 |
| 282 | Gardevoir | Psiquico | Hada | 68 | 65 | 65 | 80 | 3 |
| 475 | Gallade | Psiquico | Lucha | 68 | 125 | 65 | 80 | 4 |
| 333 | Swablu | Normal | Volador | 45 | 40 | 60 | 50 | 3 |
| 334 | Altaria | Dragon | Volador | 75 | 70 | 90 | 80 | 3 |
| 307 | Meditite | Lucha | Psiquico | 30 | 40 | 55 | 60 | 3 |
| 308 | Medicham | Lucha | Psiquico | 60 | 60 | 75 | 80 | 3 |
| 355 | Duskull | Fantasma | | 20 | 40 | 90 | 25 | 3 |

Evoluciones (`desde` evoluciona a `hasta`):

| desde | hasta |
| --- | --- |
| 252 | 253 |
| 253 | 254 |
| 280 | 281 |
| 281 | 282 |
| 281 | 475 |
| 333 | 334 |
| 307 | 308 |

## Dónde va cada excepción

| Excepción | Ejercicio |
| --- | --- |
| `EspecieAusente` | 2, 3 y 4 |
| `PlantelCompleto` | 4 |
| `PilaSinElementos` | 5 |
| `ColaSinElementos` | 6 |
| `ArchivoMalFormado` | 9 y 10 |

---

## Ejercicio 1 — Entidad del catálogo (8 pts)

Definir la clase `Especie` en `ejercicio1.py`.

Constructor, en este orden: `numero`, `nombre`, `primario`, `secundario`, `vitalidad`, `fuerza`, `resistencia`, `rapidez`, `region`. `secundario` puede ser `""`.

- `__str__` con secundario devuelve `"280 Ralts [Psiquico/Hada]"`. Sin secundario, `"252 Treecko [Planta]"`.
- `__eq__` es verdadero cuando el otro objeto es una `Especie` con el mismo `numero`, aunque el resto de los atributos difiera.

### Pregunta teórica

¿Cuál atributo es la identidad de la especie y cuál es estado? ¿La identidad debería poder cambiar después de construido el objeto? Respondé sí o no, en una oración.

---

## Ejercicio 2 — Catálogo (8 pts)

Definir la clase `Dex` y la excepción `EspecieAusente` en `ejercicio2.py`.

En este ejercicio el catálogo puede guardarse en un `list` de Python. A partir del ejercicio 4 la colección principal del dominio es una lista enlazada propia.

- `anotar(especie)`: si el `numero` ya estaba, reemplaza ese objeto.
- `ficha(numero)`: devuelve la `Especie`. Si no está, lanza `EspecieAusente`.
- `todas()`: devuelve las especies en el orden en que quedaron cargadas.
- `tamano()`: devuelve cuántas hay.

### Pregunta teórica

`ficha` lanza una excepción cuando el numero no está, en lugar de devolver `None`. ¿Qué gana quien llama al método? Una oración.

---

## Ejercicio 3 — Relación recursiva (12 pts)

Definir `linaje(numero, dex, vinculos)` en `ejercicio3.py`.

`vinculos` es una lista de pares `(desde, hasta)`. La función devuelve las especies alcanzables desde `numero`, sin incluirla, en profundidad: cada destino se agrega como `(numero, nombre)` y enseguida se expanden sus propios destinos, antes de pasar al siguiente hermano. El `nombre` sale de la dex. El orden entre hermanos es el de la tabla.

- Caso base: el numero no tiene destinos. El resultado de ese llamado es `[]`.
- `linaje(252, ...)` devuelve `[(253, "Grovyle"), (254, "Sceptile")]`.
- `linaje(280, ...)` devuelve `[(281, "Kirlia"), (282, "Gardevoir"), (475, "Gallade")]`.
- `linaje(355, ...)` devuelve `[]`.
- Si `numero` no está en la dex, o un destino de la tabla no está en la dex, lanza `EspecieAusente`.

### Pregunta teórica

Escribí la traza de `linaje(281)` con los vínculos `(281, 282)` y `(281, 475)`. Alcanza con el `numero` de cada llamado y el orden en que entran, hasta el caso base.

---

## Ejercicio 4 — Colección lineal principal (14 pts)

Definir `Nodo`, `ListaSimple` y `Plantel` en `ejercicio4.py`.

`Nodo` guarda `valor` y `proximo`. `proximo` arranca en `None`.

`ListaSimple` se implementa con nodos. No usa un `list` para guardar los valores.

- `vacia()`, `largo()`
- `poner_al_final(valor)`, `poner_al_inicio(valor)`
- `sacar_cabeza()`: saca el primer nodo y devuelve su valor. Pila y cola se apoyan en este método.
- `quitar_codigo(numero)`: quita el primer nodo cuyo `valor.numero` sea `numero`. Si no está, no cambia la lista y devuelve `False`. Si lo quita, devuelve `True`.
- `hallar(numero)`: devuelve el valor o `None`.
- `__iter__`: un `for` recorre los valores en orden. Vale un generador con `yield` o una clase con `__next__` y `StopIteration`.

`Plantel` guarda las especies en una `ListaSimple`. El máximo es 4.

- `sumar(especie)`: la inserta al final. El quinto intento lanza `PlantelCompleto` y el plantel sigue con 4.
- `sacar(numero)`: la saca. Si ese numero no está en el plantel, lanza `EspecieAusente`.
- `ocupados()`
- `__iter__` recorre el plantel usando el iterador de la lista.

### Pregunta teórica

Para borrar el último nodo hace falta conocer el penúltimo. En esta lista simple, ¿en qué atributo del nodo anterior está esa referencia, y cómo se llega hasta él? Una o dos oraciones.

---

## Ejercicio 5 — Pila (10 pts)

Definir `Pila` y `Bitacora` en `ejercicio5.py`.

`Pila` se implementa sobre `ListaSimple`.

- `empujar(dato)`, `sacar()`, `mirar()`, `sin_elementos()`
- `sacar` y `mirar` sobre una pila vacía lanzan `PilaSinElementos`.

`Bitacora` usa una `Pila` de strings. Cada acción es un texto, por ejemplo `"alta:252"`.

- `registrar(accion)`
- `revertir()`: devuelve la última acción y la saca. Si no hay acciones, lanza `PilaSinElementos`.
- `reciente()`: devuelve la última acción sin sacarla. Si no hay, lanza `PilaSinElementos`.

### Pregunta teórica

Se empujan `"alta"`, después `"baja"`, después `"cambio"`. Se saca una vez. ¿Qué queda en el tope? ¿Cómo se llama esta disciplina?

---

## Ejercicio 6 — Cola (10 pts)

Definir `Cola` y `Turnera` en `ejercicio6.py`.

`Cola` se implementa sobre `ListaSimple`.

- `entrar(dato)`, `salir()`, `ver_primero()`, `sin_elementos()`
- `salir` y `ver_primero` sobre una cola vacía lanzan `ColaSinElementos`.

`Turnera` usa una `Cola` de `Especie`.

- `formar(especie)`
- `atender()`: devuelve la especie que espera hace más tiempo y la saca. Si no hay nadie, lanza `ColaSinElementos`.
- `en_espera()`: la muestra sin sacarla. Si no hay nadie, lanza `ColaSinElementos`.

### Pregunta teórica

Se hacen entrar `"Roca"`, después `"Agua"`, después `"Fuego"`. El primer `salir` devuelve `"Roca"`. ¿Por qué no devuelve `"Fuego"`?

---

## Ejercicio 7 — Búsqueda (10 pts)

Definir `filtrar(especies, campo, valor)` y `buscar_por_rapidez(especies, rapidez)` en `ejercicio7.py`.

Reciben una lista de objetos `Especie` y devuelven objetos `Especie`. No convierten el catálogo a diccionarios.

`filtrar` devuelve la lista de coincidencias, en el orden recibido. Si no hay ninguna, devuelve `[]`.

- `campo == "nombre"`: igualdad con `nombre`.
- `campo == "primario"`: coincide `primario` o `secundario`.
- `campo == "numero"`: igualdad con `numero`.

`buscar_por_rapidez` busca por igualdad de `rapidez` y devuelve una `Especie` o `None`. El llamado es válido cuando la lista ya está ordenada de menor a mayor por `rapidez`. Implementar la búsqueda a la mitad, con corte explícito. No recorrer toda la lista.

### Pregunta teórica

La búsqueda por rapidez pide la lista ordenada por rapidez. Si la lista está ordenada por fuerza, ¿el resultado es confiable? Respondé sí o no, y por qué, en una oración.

---

## Ejercicio 8 — Ordenamiento (10 pts)

Definir `por_seleccion(especies, campo, descendente)` y `por_insercion(especies, campo, descendente)` en `ejercicio8.py`.

Las dos modifican el orden de la lista y devuelven esa misma lista. `campo` es `"fuerza"`, `"rapidez"` o `"numero"`. Con `descendente=False` el orden es de menor a mayor. Los tres campos se comparan como enteros.

Tienen que poder usarse así:

- selección por `fuerza`, ascendente
- inserción por `numero`, descendente

### Pregunta teórica

De los dos algoritmos, ¿cuál es estable? Si dos especies tienen la misma fuerza, ¿ese algoritmo conserva el orden en que estaban? Definí estable en una oración.

---

## Ejercicio 9 — Archivo de texto (9 pts)

Definir `exportar_csv(ruta, dex)` e `importar_csv(ruta)` en `ejercicio9.py`.

El archivo es CSV con encabezado, codificación UTF-8 y separador coma. Columnas, en este orden: `numero,nombre,rapidez,fuerza,vitalidad,resistencia,primario,secundario,region`. No es el orden del constructor.

`pokedex/especies.csv` trae las especies de este enunciado en ese orden de columnas.

- `exportar_csv` escribe todas las especies de la dex.
- `importar_csv` devuelve una `Dex` con objetos `Especie`.
- Si el archivo no tiene encabezado, si una fila no tiene 9 columnas, o si un número no se puede convertir, lanza `ArchivoMalFormado`.

### Pregunta teórica

Para leer el registro número 7 de `especies.csv`, ¿hace falta leer los anteriores? Respondé sí o no, y decí si el acceso es secuencial o directo.

---

## Ejercicio 10 — Archivo binario (9 pts)

Definir `guardar_binario(ruta, dex)`, `cargar_binario(ruta)` y `actualizar_fuerza(ruta, posicion, fuerza)` en `ejercicio10.py`.

Usar `struct` con formato estándar (`<`, sin padding). Las cadenas van en UTF-8, recortadas o rellenadas con `\0` al ancho del campo.

Encabezado, 12 bytes: `"<4sHIH"`

| Campo | Formato | Valor |
| --- | --- | --- |
| magia | `4s` | `b"PKDX"` |
| formato | `H` | `1` |
| cantidad | `I` | cantidad de especies |
| reserva | `H` | `0` |

Registro, 44 bytes: `"<H16s10s10sHHH"`

| Campo | Formato |
| --- | --- |
| numero | `H` |
| nombre | `16s` |
| primario | `10s` |
| secundario | `10s` |
| vitalidad | `H` |
| fuerza | `H` |
| rapidez | `H` |

`resistencia` y `region` no se guardan en el binario de este examen. Al cargar, usar `resistencia=0` y `region=3`.

`actualizar_fuerza` abre el archivo en lectura-escritura, se posiciona en el campo `fuerza` del registro `posicion` (desde 0) y escribe solo ese `H`. No reescribe el resto del registro. La cantidad del encabezado no cambia.

- Magia distinta de `b"PKDX"`, archivo más corto que el encabezado, o `posicion` fuera de rango: `ArchivoMalFormado`.

### Pregunta teórica

`actualizar_fuerza` cambia la fuerza de una especie sin reescribir el registro entero. ¿Qué datos del layout permiten calcular el byte donde empieza ese campo?
