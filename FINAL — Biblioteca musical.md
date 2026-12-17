# Examen — Biblioteca musical



**Cátedra:** 00184 — Algoritmos y Estructuras de Datos  
**Cuatrimestre:** C2 2026  
**Tema:** Biblioteca musical  
**Lenguaje:** Python 3  
**Puntaje:** 100 puntos

Cada ejercicio corresponde a una fila del mapa del dominio de la consigna (sección 2). Las excepciones no tienen ejercicio propio: se implementan en el ejercicio donde el dominio las necesita.

## Condiciones

- Un archivo por ejercicio, en la carpeta `biblioteca/`: `ejercicio1.py` … `ejercicio10.py`. Los ejercicios posteriores pueden importar los anteriores.
- La muestra de pistas está en `biblioteca/pistas.csv`.
- La pregunta teórica se responde en el mismo archivo, en un comentario que empiece con `# TEORIA`.
- Biblioteca estándar de Python. En búsqueda y ordenamiento no se aceptan `sorted`, `list.sort` ni `bisect`.
- `Pila` y `Cola` se apoyan en `ListaSimple`. Un `list` de Python como almacenamiento de esos TAD no cumple el ejercicio.
- Cada excepción propia hereda de `Exception`. El mensaje puede ser breve. No se usa `except:` sin tipo.
- Las clases de un ejercicio se reutilizan en los siguientes. No hace falta redefinirlas.

## Datos de este examen

Pistas:

| codigo | titulo | interprete | disco | estilo | estreno | segundos |
| --- | --- | --- | --- | --- | --- | --- |
| 8 | Crimen | Gustavo Cerati | Siempre es Hoy | Rock | 2002 | 244 |
| 18 | Crimen (Acustico) | Gustavo Cerati | 11 Episodios Sinfonicos | Rock | 2002 | 261 |
| 19 | Crimen (Mezcla) | Gustavo Cerati | Reversiones | Rock | 2003 | 230 |
| 28 | Crimen (En Vivo) | Gustavo Cerati | Ahi Vamos Tour | Rock | 2007 | 255 |
| 33 | 11 y 6 | Fito Paez | El Amor Despues del Amor | Rock | 1992 | 196 |
| 41 | Los Dinosaurios | Charly Garcia | Clics Modernos | Rock | 1983 | 219 |
| 55 | Seguir Viviendo sin tu Amor | Luis Alberto Spinetta | Peluson of Milk | Rock | 1991 | 189 |
| 56 | Seguir Viviendo (En Vivo) | Luis Alberto Spinetta | Bandas Eternas | Rock | 2010 | 205 |
| 72 | Caravana | Babasonicos | Jessico | Pop | 2001 | 238 |
| 73 | Caravana (Mezcla) | Babasonicos | Mezclas | Pop | 2004 | 251 |
| 74 | Caravana (En Vivo) | Babasonicos | Jessico en Vivo | Pop | 2006 | 260 |

Relecturas. Cada fila dice que `pista_codigo` es una relectura de `origen_codigo`. `forma` es `acustica`, `directo` o `mezcla`.

| pista_codigo | origen_codigo | forma |
| --- | --- | --- |
| 18 | 8 | acustica |
| 19 | 18 | mezcla |
| 28 | 8 | directo |
| 56 | 55 | directo |
| 73 | 72 | mezcla |
| 74 | 73 | directo |

## Dónde va cada excepción

| Excepción | Ejercicio |
| --- | --- |
| `PistaNoEncontrada` | 2, 3 y 4 |
| `PilaSinElementos` | 5 |
| `ColaSinElementos` | 6 |
| `ArchivoMalFormado` | 9 y 10 |

---

## Ejercicio 1 — Entidad del catálogo (8 pts)

Definir la clase `Pista` en `ejercicio1.py`.

Constructor, en este orden: `codigo`, `titulo`, `interprete`, `disco`, `estilo`, `estreno`, `segundos`.

- `__str__` devuelve `"8 · Crimen / Gustavo Cerati · 2002"`.
- `__eq__` es verdadero cuando el otro objeto es una `Pista` con el mismo `codigo`, aunque el resto de los atributos difiera.

### Pregunta teórica

¿Cuál atributo es la identidad de la pista y cuál es estado? ¿La identidad debería poder cambiar después de construido el objeto? Respondé sí o no, en una oración.

---

## Ejercicio 2 — Catálogo (8 pts)

Definir la clase `Fonoteca` y la excepción `PistaNoEncontrada` en `ejercicio2.py`.

En este ejercicio el catálogo puede guardarse en un `list` de Python. A partir del ejercicio 4 la colección principal del dominio es una lista enlazada propia.

- `incorporar(pista)`: si el `codigo` ya estaba, reemplaza ese objeto.
- `traer(codigo)`: devuelve la `Pista`. Si no está, lanza `PistaNoEncontrada`.
- `recorrido()`: devuelve las pistas en el orden en que quedaron cargadas.
- `cuantas()`: devuelve cuántas hay.

### Pregunta teórica

`traer` lanza una excepción cuando el codigo no está, en lugar de devolver `None`. ¿Qué gana quien llama al método? Una oración.

---

## Ejercicio 3 — Relación recursiva (12 pts)

Definir `relecturas_siguientes(codigo, fonoteca, relecturas)` en `ejercicio3.py`.

`relecturas` es una lista de tuplas `(pista_codigo, origen_codigo, forma)`. La función devuelve las relecturas que descienden de `codigo`, sin incluirla, en profundidad. Cada relectura se agrega como `(codigo, titulo, forma)` y enseguida se expanden las relecturas de esa pista, antes de pasar a la hermana. El `titulo` sale de la fonoteca. El orden entre hermanas es el de la tabla.

Con los datos de este examen:

- `relecturas_siguientes(8, ...)` devuelve `[(18, "Crimen (Acustico)", "acustica"), (19, "Crimen (Mezcla)", "mezcla"), (28, "Crimen (En Vivo)", "directo")]`.
- `relecturas_siguientes(72, ...)` devuelve `[(73, "Caravana (Mezcla)", "mezcla"), (74, "Caravana (En Vivo)", "directo")]`.
- `relecturas_siguientes(33, ...)` devuelve `[]`.

- Caso base: la pista no tiene relecturas en la tabla. El resultado de ese llamado es `[]`.
- Si `codigo` no está en la fonoteca, o una relectura de la tabla apunta a un codigo que no está en la fonoteca, lanza `PistaNoEncontrada`.

### Pregunta teórica

Escribí la traza de `relecturas_siguientes(72)` con las filas `(73, 72, mezcla)` y `(74, 73, directo)`. Alcanza con el `codigo` de cada llamado y el orden en que entran, hasta el caso base.

---

## Ejercicio 4 — Colección lineal principal (14 pts)

Definir `Nodo`, `ListaSimple` y `Setlist` en `ejercicio4.py`.

`Nodo` guarda `valor` y `proximo`. `proximo` arranca en `None`.

`ListaSimple` se implementa con nodos. No usa un `list` para guardar los valores.

- `vacia()`, `largo()`
- `poner_al_final(valor)`, `poner_al_inicio(valor)`
- `sacar_cabeza()`: saca el primer nodo y devuelve su valor. Pila y cola se apoyan en este método.
- `quitar_codigo(codigo)`: quita el primer nodo cuyo `valor.codigo` sea `codigo`. Si no está, no cambia la lista y devuelve `False`. Si lo quita, devuelve `True`.
- `hallar(codigo)`: devuelve el valor o `None`.
- `__iter__`: un `for` recorre los valores en orden. Vale un generador con `yield` o una clase con `__next__` y `StopIteration`.

`Setlist` guarda las pistas en una `ListaSimple`. La misma pista puede aparecer más de una vez.

- `anotar(pista)`: la inserta al final.
- `retirar(codigo)`: saca la primera aparición. Si ese codigo no está en el setlist, lanza `PistaNoEncontrada`.
- `cuantas()`
- `__iter__` recorre el setlist usando el iterador de la lista.

### Pregunta teórica

Para borrar el último nodo hace falta conocer el penúltimo. En esta lista simple, ¿en qué atributo del nodo anterior está esa referencia, y cómo se llega hasta él? Una o dos oraciones.

---

## Ejercicio 5 — Pila (10 pts)

Definir `Pila` y `PilaDeEscucha` en `ejercicio5.py`.

`Pila` se implementa sobre `ListaSimple`.

- `empujar(dato)`, `sacar()`, `mirar()`, `sin_elementos()`
- `sacar` y `mirar` sobre una pila vacía lanzan `PilaSinElementos`.

`PilaDeEscucha` usa una `Pila` de `Pista`.

- `escuchar(pista)`: empujan la pista.
- `volver()`: devuelve la última pista escuchada y la saca. Si no hay ninguna, lanza `PilaSinElementos`.
- `actual()`: la devuelve sin sacarla. Si no hay, lanza `PilaSinElementos`.

### Pregunta teórica

Se empujan `"Luna"`, después `"Sol"`, después `"Mar"`. Se saca una vez. ¿Qué queda en el tope? ¿Cómo se llama esta disciplina?

---

## Ejercicio 6 — Cola (10 pts)

Definir `Cola` y `FilaDePedidos` en `ejercicio6.py`.

`Cola` se implementa sobre `ListaSimple`.

- `entrar(dato)`, `salir()`, `ver_primero()`, `sin_elementos()`
- `salir` y `ver_primero` sobre una cola vacía lanzan `ColaSinElementos`.

`FilaDePedidos` usa una `Cola` de `Pista`. Es la fila de pedidos de la radio.

- `pedir(pista)`
- `pasar()`: devuelve la pista que entró primero y la saca. Si no hay ninguna, lanza `ColaSinElementos`.
- `en_puerta()`: la muestra sin sacarla. Si no hay ninguna, lanza `ColaSinElementos`.

### Pregunta teórica

Se hacen entrar `"Norte"`, después `"Sur"`, después `"Este"`. El primer `salir` devuelve `"Norte"`. ¿Por qué no devuelve `"Este"`?

---

## Ejercicio 7 — Búsqueda (10 pts)

Definir `buscar_lineal(pistas, campo, valor)` y `buscar_por_estreno(pistas, estreno)` en `ejercicio7.py`.

Reciben y devuelven objetos `Pista`. No convierten el catálogo a diccionarios.

`buscar_lineal` devuelve la lista de coincidencias, en el orden recibido. Si no hay ninguna, devuelve `[]`.

- `campo == "titulo"`: igualdad con `titulo`.
- `campo == "interprete"`: igualdad con `interprete`.
- `campo == "estilo"`: igualdad con `estilo`.

`buscar_por_estreno` busca por igualdad de `estreno` y devuelve una `Pista` o `None`. El llamado es válido cuando la lista ya está ordenada de menor a mayor por `estreno`. Implementar la búsqueda a la mitad, con corte explícito. No recorrer toda la lista.

### Pregunta teórica

La búsqueda por estreno pide la lista ordenada por estreno. Si la lista está ordenada por titulo, ¿el resultado es confiable? Respondé sí o no, y por qué, en una oración.

---

## Ejercicio 8 — Ordenamiento (10 pts)

Definir `por_seleccion(pistas, campo, descendente)` y `por_insercion(pistas, campo, descendente)` en `ejercicio8.py`.

Las dos modifican el orden de la lista y devuelven esa misma lista. `campo` es `"estreno"`, `"segundos"` o `"titulo"`. Con `descendente=False` el orden es de menor a mayor. `titulo` se compara como cadena. `estreno` y `segundos` se comparan como enteros.

Tienen que poder usarse así:

- selección por `estreno`, descendente
- inserción por `titulo`, ascendente

### Pregunta teórica

De los dos algoritmos, ¿cuál es estable? Si dos pistas tienen el mismo estreno, ¿ese algoritmo conserva el orden en que estaban? Definí estable en una oración.

---

## Ejercicio 9 — Archivo de texto (9 pts)

Definir `exportar_csv(ruta, fonoteca)` e `importar_csv(ruta)` en `ejercicio9.py`.

El archivo es CSV con encabezado, codificación UTF-8 y separador coma. Columnas, en este orden: `codigo,interprete,titulo,estilo,disco,segundos,estreno`. No es el orden del constructor.

`biblioteca/pistas.csv` trae las pistas de este enunciado en ese orden de columnas.

- `exportar_csv` escribe todas las pistas de la fonoteca.
- `importar_csv` devuelve una `Fonoteca` con objetos `Pista`.
- Si el archivo no tiene encabezado, si una fila no tiene 7 columnas, o si un número no se puede convertir, lanza `ArchivoMalFormado`.

La tabla de relecturas no entra en este archivo.

### Pregunta teórica

Para leer el registro número 4 de `pistas.csv`, ¿hace falta leer los anteriores? Respondé sí o no, y decí si el acceso es secuencial o directo.

---

## Ejercicio 10 — Archivo binario (9 pts)

Definir `guardar_binario(ruta, fonoteca)`, `cargar_binario(ruta)` y `actualizar_segundos(ruta, posicion, segundos)` en `ejercicio10.py`.

Usar `struct` con formato estándar (`<`, sin padding). Las cadenas van en UTF-8, recortadas o rellenadas con `\0` al ancho del campo.

Encabezado, 12 bytes: `"<4sHIH"`

| Campo | Formato | Valor |
| --- | --- | --- |
| magia | `4s` | `b"DISC"` |
| formato | `H` | `1` |
| cantidad | `I` | cantidad de pistas |
| reserva | `H` | `0` |

Registro, 78 bytes: `"<H24s32s12sII"`

| Campo | Formato |
| --- | --- |
| estreno | `H` |
| interprete | `24s` |
| titulo | `32s` |
| estilo | `12s` |
| codigo | `I` |
| segundos | `I` |

`disco` no se guarda en el binario de este examen. Al cargar, usar `disco=""`.

`actualizar_segundos` abre el archivo en lectura-escritura, se posiciona en el campo `segundos` del registro `posicion` (desde 0) y escribe solo ese `I`. No reescribe el resto del registro. La cantidad del encabezado no cambia.

- Magia distinta de `b"DISC"`, archivo más corto que el encabezado, o `posicion` fuera de rango: `ArchivoMalFormado`.

### Pregunta teórica

`actualizar_segundos` cambia los segundos de una pista sin reescribir el registro entero. ¿Qué datos del layout permiten calcular el byte donde empieza ese campo?
