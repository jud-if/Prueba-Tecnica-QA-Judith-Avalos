def eliminar_repetidos(lista):
    """
    Recorre una lista de enteros y devuelve una nueva lista solo con los valores únicos,
    es decir, sin repetir
    """
    nueva_lista = []
    for numero in lista:
        if numero not in nueva_lista:
            nueva_lista.append(numero)

    return nueva_lista

def ordenar_lista_unica(lista):
    """
    Aquí voy a utilizar el método de Bubble Sort para ordenar la lista de enteros de menor a mayor.
    """
    largo = len(lista) # cantidad de elementos en la lista
    i = 0
    for i in range(largo):
        for j in range(0, largo - i - 1):
            # SI el elemento actual es MAYOR que el siguiente, se intercambian.
            if lista[j] > lista[j + 1]:
                # se utiliza un elemento temporal para guardar el valor del elemento actual y realizar el intercambio sin perder algun numero
                temp = lista[j]
                lista[j] = lista[j + 1]
                lista[j + 1] = temp
    return lista

def procesar_lista(lista):
    """
    Esta función recibe una lista de enteros, elimina los valores repetidos y devuelve una nueva lista ordenada de menor a mayor.
    """
    lista_sin_repetidos = eliminar_repetidos(lista)
    lista_ordenada = ordenar_lista_unica(lista_sin_repetidos)
    return lista_ordenada

if __name__ == "__main__":
    entrada = [4, 2, 7, 2, 4, 9, 1]

    salida = procesar_lista(entrada)
    print("Entrada:", entrada)
    print("Salida:", salida)