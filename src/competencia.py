def inicializar_estadisticas(nombres):
    """Crea el diccionario base para guardar los totales de cada participante."""
    return {nombre: {'total': 0, 'ganadas': 0, 'mejor': 0, 'rondas': 0} for nombre in nombres}

def procesar_torneo(rounds):
    """Procesa ronda por ronda, imprime los parciales y devuelve las estadísticas finales."""
    participantes = list(rounds[0]['scores'].keys())
    estadisticas = inicializar_estadisticas(participantes)

    for ronda_num, ronda in enumerate(rounds, 1):
        print(f"Ronda {ronda_num} - {ronda['theme']}:")
        puntajes_ronda = {}

        for participante, jueces in ronda['scores'].items():
            puntaje_actual = sum(jueces.values())
            puntajes_ronda[participante] = puntaje_actual

            
            estadisticas[participante]['total'] += puntaje_actual
            estadisticas[participante]['rondas'] += 1
            if puntaje_actual > estadisticas[participante]['mejor']:
                estadisticas[participante]['mejor'] = puntaje_actual

        
        max_puntaje = max(puntajes_ronda.values())
        ganadores = [p for p, pts in puntajes_ronda.items() if pts == max_puntaje]
        
        for g in ganadores:
            estadisticas[g]['ganadas'] += 1

        ganadores_str = ", ".join(ganadores)
        print(f"  Ganador: {ganadores_str} ({max_puntaje} pts)")

        # 3. Imprimir posiciones de la ronda actual
        tabla_ronda = sorted(puntajes_ronda.items(), key=lambda x: x[1], reverse=True)
        for pos, (nombre, pts) in enumerate(tabla_ronda, 1):
            print(f"  {pos}. {nombre}: {pts} pts")
        print() 

    return estadisticas

def imprimir_tabla_final(estadisticas):
    """Calcula promedios, ordena a los participantes e imprime la tabla final."""
    print("\nTabla de posiciones final:")
    print("-" * 62)
    # Encabezados alineados
    print(f"{'Cocinero':<12} | {'Puntaje':<7} | {'Rondas ganadas':<14} | {'Mejor ronda':<11} | {'Promedio':<8}")
    print("-" * 62)

    
    lista_final = []
    for nombre, stats in estadisticas.items():
        promedio = stats['total'] / stats['rondas']
        lista_final.append({
            'nombre': nombre,
            'total': stats['total'],
            'ganadas': stats['ganadas'],
            'mejor': stats['mejor'],
            'promedio': promedio
        })

    lista_final.sort(key=lambda x: x['total'], reverse=True)

  
    for p in lista_final:
        print(f"{p['nombre']:<12} | {p['total']:<7} | {p['ganadas']:<14} | {p['mejor']:<11} | {p['promedio']:.1f}")
    print("-" * 62)