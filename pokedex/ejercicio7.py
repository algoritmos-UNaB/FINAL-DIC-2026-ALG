"""Ejercicio 7. Filtrado lineal y busqueda por rapidez."""


def filtrar(especies, campo, valor):
    """Coincidencias en el orden recibido. Sin coincidencias: [].

    campo: "nombre", "primario" o "numero".
    "primario" coincide con primario o con secundario.
    """
    raise NotImplementedError


def buscar_por_rapidez(especies, rapidez):
    """Busqueda a la mitad por rapidez. La lista ya esta ordenada por rapidez.

    Devuelve una Especie o None.
    """
    raise NotImplementedError

# RESPUESTA:

def filtrar(especies, campo, valor):
    resultado = []
    for especie in especies:
        if campo == "nombre"
            coincide = especie.nombre == valor
        elif campo == "primario":
            coincide = especie.primario == valor or especie.secundario == valor
        elif campo == "numero":
            coincide = especie.numero == valor
        else:
             raise ValueError(f"campo no soporta: {campo}")
        if coincide:
            resultado.append(especie)
                return resultado

def buscar_por_rapidez(especies, rapidez):
    bajo = 0
    alto - len(especies) - 1
    while bajo <= alto:
        medio = (bajo + alto) // 2
        actual = especies[medio].rapidez
        if actual == rapidez:
            return especies[medio]

        if actual < rapidez:
            bajo = medio + 1
        else:
            alto = medio - 1
                return None

# TEORIA:
# (responder aca)
