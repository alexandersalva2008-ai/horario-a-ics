def cargar(ruta):
    clases = []
    with open(ruta, encoding="utf-8") as archivo:
        for linea in archivo:
            linea = linea.strip()
            if not linea:
                continue
            dia, inicio, fin, materia, aula = linea.split("|")
            clases.append({
                "dia": dia,
                "inicio": inicio,
                "fin": fin,
                "materia": materia,
                "aula": aula,
            })
    return clases

def imprimir(clases):
    for c in clases:
        print(f"{c['dia']} {c['inicio']}-{c['fin']} · {c['materia']} · {c['aula']}")


if __name__ == "__main__":
    imprimir(cargar("horario.txt"))