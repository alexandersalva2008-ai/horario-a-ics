\# horario-a-ics



Convierte el texto de tu horario escolar en un archivo `.ics` que se importa a

Google Calendar, Outlook o Apple Calendar.



\## Qué hace



Lee `horario.txt` (formato `día|inicio|fin|materia|aula`), imprime la tabla en

consola y genera `horario.ics` con un evento semanal por clase.



\## Qué no hace



No lee PDFs ni imágenes: el horario se escribe a mano. No maneja zonas horarias

ni el fin del semestre.



\## Uso



&#x20;   python main.py



Salida en consola y `horario.ics` en la carpeta. Luego lo importas en tu

calendario.



\## Formato de entrada



&#x20;   Lunes|07:00|08:00|Matematicas Discretas|C-9



\## Capturas



!\[Consola](docs/consola.png)



!\[Calendario](docs/calendario.png)



\## Tests



&#x20;   pytest -q



\## Decisiones



\- `RRULE:FREQ=WEEKLY;COUNT=16` en vez de 16 eventos sueltos: el calendario

&#x20; repite la serie y se edita o borra de una vez.

\- `newline=""` y `\\r\\n`: el estándar iCalendar exige CRLF.

\- `PRIMER\_LUNES` fijo: las fechas son relativas al inicio del semestre.



\## Limitaciones



\- Sin validación de formato: una línea mal escrita rompe la carga.

\- Sin zonas horarias.

\- Las 16 repeticiones son fijas.



Autor: Alexander Salvador Escobar Vázquez.

