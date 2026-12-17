"""Ejercicio 7. Busqueda lineal y busqueda por estreno."""


def buscar_lineal(pistas, campo, valor):
    """Coincidencias en el orden recibido. Sin coincidencias: [].

    campo: "titulo", "interprete" o "estilo".
    """
    raise NotImplementedError
    
    coincidencias = []
    for pista in pistas:
        if getattr(pista, campo) == valor:
            coincidencias.append(pista)
    return coincidencias


def buscar_por_estreno(pistas, estreno):
    """Busqueda a la mitad por estreno. La lista ya esta ordenada por estreno.

    Devuelve una Pista o None.
    """
    raise NotImplementedError
    izq = 0
    der = len(pistas) - 1
    while izq <= der:
        medio = (izq + der) // 2
        if pistas[medio].estreno == estreno:
            return pistas[medio]
        elif pistas[medio].estreno < estreno:
            izq = medio + 1
        else:
            der = medio - 1
    return None


# TEORIA:
# No, porque la busqueda binaria asume que los elementos estan ordenados numericamente segun la clave buscada (`estreno`), 
# por lo que descartar mitades en una lista ordenada por `titulo` generaria resultados incorrectos.
