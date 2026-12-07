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

```bash

python main.py



