from main import a_ics, cargar


def test_cargar_lee_clases(tmp_path):
    archivo = tmp_path / "h.txt"
    archivo.write_text("Lunes|07:00|08:00|Mate|C-9\n", encoding="utf-8")
    clases = cargar(archivo)
    assert clases[0]["materia"] == "Mate"
    assert clases[0]["aula"] == "C-9"


def test_cargar_ignora_lineas_vacias(tmp_path):
    archivo = tmp_path / "h.txt"
    archivo.write_text("\n\nLunes|07:00|08:00|Mate|C-9\n\n", encoding="utf-8")
    assert len(cargar(archivo)) == 1


def test_ics_genera_fecha_correcta(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    a_ics([{"dia": "Lunes", "inicio": "07:00", "fin": "08:00",
            "materia": "Mate", "aula": "C-9"}])
    contenido = (tmp_path / "horario.ics").read_text(encoding="utf-8")
    assert "DTSTART:20260209T070000" in contenido
    assert "SUMMARY:Mate" in contenido