"""
Gestor de Resultados - Grupo del Mundial
=========================================
Registra partidos, calcula puntos y muestra la tabla de posiciones.
"""

# ─────────────────────────────────────────
# DATOS DEL GRUPO
# ─────────────────────────────────────────
equipos = []   # lista de nombres de equipos
partidos = []  # lista de dicts con resultados


def inicializar_grupo():
    """Registra los 4 equipos del grupo."""
    print("\n╔══════════════════════════════════════╗")
    print("║   GESTOR DEL MUNDIAL - FASE DE GRUPOS  ║")
    print("╚══════════════════════════════════════╝\n")
    print("Ingresa los 4 equipos del grupo:")
    for i in range(1, 5):
        while True:
            nombre = input(f"  Equipo {i}: ").strip().upper()
            if nombre and nombre not in equipos:
                equipos.append(nombre)
                break
            print("  ⚠  Nombre inválido o repetido. Intenta de nuevo.")
    print(f"\n✅ Equipos registrados: {', '.join(equipos)}\n")


def registrar_partido():
    """Solicita y guarda el resultado de un partido."""
    print("\n── Registrar partido ──")
    # Mostrar equipos disponibles
    for i, e in enumerate(equipos, 1):
        print(f"  {i}. {e}")

    # Seleccionar equipo local
    local = seleccionar_equipo("Local")
    # Seleccionar equipo visitante (distinto al local)
    visitante = seleccionar_equipo("Visitante", excluir=local)

    # Verificar si el partido ya fue jugado
    for p in partidos:
        if {p["local"], p["visitante"]} == {local, visitante}:
            print("⚠  Este partido ya fue registrado.")
            return

    # Ingresar goles
    goles_l = ingresar_entero(f"  Goles de {local}: ")
    goles_v = ingresar_entero(f"  Goles de {visitante}: ")

    partidos.append({
        "local": local,
        "visitante": visitante,
        "goles_local": goles_l,
        "goles_visitante": goles_v
    })

    # Mostrar resultado
    resultado = "EMPATE" if goles_l == goles_v else (
        f"Gana {local}" if goles_l > goles_v else f"Gana {visitante}"
    )
    print(f"\n  ✅ {local} {goles_l} - {goles_v} {visitante}  →  {resultado}")


def seleccionar_equipo(rol, excluir=None):
    """Devuelve el nombre del equipo elegido por número."""
    while True:
        try:
            idx = int(input(f"  Número del equipo {rol}: ")) - 1
            if 0 <= idx < len(equipos) and equipos[idx] != excluir:
                return equipos[idx]
            print("  ⚠  Selección inválida o igual al otro equipo.")
        except ValueError:
            print("  ⚠  Ingresa un número.")


def ingresar_entero(mensaje):
    """Solicita un entero no negativo."""
    while True:
        try:
            valor = int(input(mensaje))
            if valor >= 0:
                return valor
            print("  ⚠  El valor no puede ser negativo.")
        except ValueError:
            print("  ⚠  Ingresa un número entero.")


def calcular_estadisticas():
    """
    Devuelve un dict con las estadísticas de cada equipo:
    PJ, PG, PE, PP, GF, GC, DIF, PTS
    """
    stats = {e: {"PJ": 0, "PG": 0, "PE": 0, "PP": 0,
                 "GF": 0, "GC": 0, "DIF": 0, "PTS": 0}
             for e in equipos}

    for p in partidos:
        l, v = p["local"], p["visitante"]
        gl, gv = p["goles_local"], p["goles_visitante"]

        # Partidos jugados
        stats[l]["PJ"] += 1
        stats[v]["PJ"] += 1
        # Goles
        stats[l]["GF"] += gl;  stats[l]["GC"] += gv
        stats[v]["GF"] += gv;  stats[v]["GC"] += gl

        # Resultado
        if gl > gv:                        # gana local
            stats[l]["PG"] += 1;  stats[l]["PTS"] += 3
            stats[v]["PP"] += 1
        elif gv > gl:                      # gana visitante
            stats[v]["PG"] += 1;  stats[v]["PTS"] += 3
            stats[l]["PP"] += 1
        else:                              # empate
            stats[l]["PE"] += 1;  stats[l]["PTS"] += 1
            stats[v]["PE"] += 1;  stats[v]["PTS"] += 1

    # Diferencia de goles
    for e in equipos:
        stats[e]["DIF"] = stats[e]["GF"] - stats[e]["GC"]

    return stats


def mostrar_tabla():
    """Imprime la tabla de posiciones ordenada."""
    if not partidos:
        print("\n⚠  Aún no hay partidos registrados.")
        return

    stats = calcular_estadisticas()

    # Ordenar: puntos → diferencia de goles → goles a favor
    tabla = sorted(
        equipos,
        key=lambda e: (stats[e]["PTS"], stats[e]["DIF"], stats[e]["GF"]),
        reverse=True
    )

    print("\n╔══════════════════════════════════════════════════════════════╗")
    print("║              TABLA DE POSICIONES - GRUPO                    ║")
    print("╠═══╦══════════════╦════╦════╦════╦════╦════╦════╦═════╦═════╣")
    print("║ # ║ EQUIPO       ║ PJ ║ PG ║ PE ║ PP ║ GF ║ GC ║ DIF ║ PTS ║")
    print("╠═══╬══════════════╬════╬════╬════╬════╬════╬════╬═════╬═════╣")

    for pos, equipo in enumerate(tabla, 1):
        s = stats[equipo]
        dif = f"+{s['DIF']}" if s['DIF'] > 0 else str(s['DIF'])
        marca = " ←" if pos <= 2 else "  "  # clasificados
        print(f"║ {pos} ║ {equipo:<12} ║ {s['PJ']:>2} ║ {s['PG']:>2} ║"
              f" {s['PE']:>2} ║ {s['PP']:>2} ║ {s['GF']:>2} ║ {s['GC']:>2} ║"
              f" {dif:>3} ║  {s['PTS']:>2} ║{marca}")

    print("╚═══╩══════════════╩════╩════╩════╩════╩════╩════╩═════╩═════╝")
    print("  ← Clasificados a octavos de final\n")

    # Partidos pendientes
    total = len(equipos) * (len(equipos) - 1) // 2
    print(f"  Partidos jugados: {len(partidos)} / {total}")


def ver_partidos():
    """Lista todos los partidos registrados."""
    if not partidos:
        print("\n⚠  No hay partidos registrados aún.")
        return
    print("\n── Partidos jugados ──")
    for i, p in enumerate(partidos, 1):
        print(f"  {i}. {p['local']} {p['goles_local']} - "
              f"{p['goles_visitante']} {p['visitante']}")


def menu():
    """Bucle principal del programa."""
    inicializar_grupo()

    opciones = {
        "1": ("Registrar partido",   registrar_partido),
        "2": ("Ver partidos",        ver_partidos),
        "3": ("Tabla de posiciones", mostrar_tabla),
        "4": ("Salir",               None),
    }

    while True:
        print("\n══ MENÚ ══════════════════")
        for k, (desc, _) in opciones.items():
            print(f"  {k}. {desc}")
        print("══════════════════════════")

        opcion = input("Selecciona una opción: ").strip()

        if opcion == "4":
            print("\n¡Hasta el próximo partido! 🏆\n")
            break
        elif opcion in opciones:
            opciones[opcion][1]()
        else:
            print("⚠  Opción no válida.")


# ─────────────────────────────────────────
# PUNTO DE ENTRADA
# ─────────────────────────────────────────
if __name__ == "__main__":
    menu()