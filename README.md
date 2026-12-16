# Laboratorio educativo de phishing

Proyecto académico para practicar la detección de señales de phishing en un entorno local y controlado.

## Contenido

- `Documento_Diseno_y_Riesgos.md`: arquitectura, análisis de riesgos y mitigaciones.
- `Presentacion_Concienciacion.html`: presentación autónoma para usuarios.
- `Implementacion/`: demo local y sus instrucciones.

## Ejecutar la demo

Desde la carpeta `Implementacion`, ejecuta:

```powershell
python app.py
```

Abre `http://127.0.0.1:8000` en el navegador. La aplicación escucha solo en localhost.

## Alcance seguro

La demo no envía mensajes, no tiene campos de inicio de sesión y no recopila credenciales. Solo registra eventos genéricos en una base SQLite local. Para una práctica, utiliza una VM sin conexión externa.
