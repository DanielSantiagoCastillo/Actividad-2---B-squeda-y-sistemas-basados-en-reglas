import heapq

# 1. EL MAPA (Nuestra base de datos de rutas)
# Los números son los minutos reales que tarda el repartidor
mapa_ciudad = {
    'Bodega':    {'Sector A': 5, 'Sector B': 2},
    'Sector A':  {'Centro': 8, 'Playa': 20},
    'Sector B':  {'Centro': 4, 'Sector C': 15},
    'Centro':    {'Playa': 7, 'Sector C': 3},
    'Sector C':  {'Playa': 2},
    'Playa':     {}
}

# 2. EL GPS (La intuición o distancia aérea al destino)
# Estimacion
distancia_al_objetivo = {
    'Bodega': 5,
    'Sector A': 12,
    'Sector B': 10,
    'Centro': 10,
    'Sector C': 2,
    'Playa': 0
}

def calculadora_ruta_entrega(mapa, inicio, fin, gps):
    # (Prioridad, Costo_Actual, Barrio_Actual, Camino)
    cola_prioridad = [(0, 0, inicio, [inicio])]
    visitados = set()

    while cola_prioridad:
        # La IA extrae siempre la opción con menor "Costo + Intuición"
        _, costo_acumulado, actual, camino = heapq.heappop(cola_prioridad)

        if actual == fin:
            return camino, costo_acumulado

        if actual not in visitados:
            visitados.add(actual)

            for vecino, tiempo in mapa[actual].items():
                nuevo_costo = costo_acumulado + tiempo
                # Aquí ocurre la magia: f(n) = g(n) + h(n)
                prioridad = nuevo_costo + gps[vecino]
                heapq.heappush(cola_prioridad, (prioridad, nuevo_costo, vecino, camino + [vecino]))

# 3. PROBAMOS EL SISTEMA
ruta, tiempo = calculadora_ruta_entrega(mapa_ciudad, 'Bodega', 'Playa', distancia_al_objetivo)

print("--- REPORTE DE ENTREGA ---")
print(f"Ruta más rápida: {' -> '.join(ruta)}")
print(f"Tiempo estimado: {tiempo} minutos")
