from datetime import datetime, timedelta

DIAS = {
    "Lunes": 0, "Martes": 1, "Miercoles": 2, "Jueves": 3,
    "Viernes": 4, "Sabado": 5, "Domingo": 6,
}
PRIMER_LUNES = datetime(2026, 2, 9)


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


def a_ics(clases):
    lineas = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//horario//ES"]
    for i, c in enumerate(clases, start=1):
        fecha = PRIMER_LUNES + timedelta(days=DIAS[c["dia"]])
        inicio = datetime.combine(fecha.date(), datetime.strptime(c["inicio"], "%H:%M").time())
        fin = datetime.combine(fecha.date(), datetime.strptime(c["fin"], "%H:%M").time())
        lineas += [
            "BEGIN:VEVENT",
            f"UID:{i}@horario",
            "DTSTAMP:20260101T000000",
            f"DTSTART:{inicio.strftime('%Y%m%dT%H%M%S')}",
            f"DTEND:{fin.strftime('%Y%m%dT%H%M%S')}",
            f"SUMMARY:{c['materia']}",
            f"LOCATION:{c['aula']}",
            "RRULE:FREQ=WEEKLY;COUNT=16",
            "END:VEVENT",
        ]
    lineas.append("END:VCALENDAR")
    with open("horario.ics", "w", encoding="utf-8", newline="") as archivo:
        archivo.write("\r\n".join(lineas))


if __name__ == "__main__":
    clases = cargar("horario.txt")
    imprimir(clases)
    a_ics(clases)