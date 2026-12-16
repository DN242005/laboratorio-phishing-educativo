# Cómo ejecutar el laboratorio

## Requisitos

- Python 3.9 o posterior.
- Navegador web.
- Recomendado: ejecutar dentro de una VM sin conexión externa.

No se instalan paquetes: el servidor usa la biblioteca estándar de Python.

## Iniciar

Abre PowerShell en esta carpeta y ejecuta:

```powershell
python app.py
```

Abre la demo en `http://127.0.0.1:8000`.

El servidor solo escucha en localhost. No cambies el host para exponerlo a una red. Para detenerlo, vuelve a la terminal y presiona `Ctrl+C`.

## Datos generados

Al iniciar, se crea `events.sqlite3` en esta carpeta. Guarda solo el tipo y la hora UTC de eventos genéricos. No contiene credenciales ni datos personales. Puedes borrar ese archivo específico al terminar la práctica, con el servidor detenido.

## Presentación

La presentación independiente está en la carpeta superior como `Presentacion_Concienciacion.html`. Ábrela con un navegador y usa las flechas izquierda/derecha o los botones para cambiar de diapositiva.

## Límites deliberados

- No hay envío de correo ni conexión a servicios externos.
- No existe un formulario de inicio de sesión.
- El servidor solo acepta tres tipos de evento predefinidos y rechaza campos extra.
- La marca Aula Norte y el dominio de ejemplo son ficticios.
