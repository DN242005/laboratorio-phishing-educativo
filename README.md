# Laboratorio educativo de phishing

Proyecto académico para practicar la detección de señales de phishing en un entorno local y controlado.

## Entregables

- `Documento_Diseno_y_Riesgos.md`: análisis de ingeniería social, arquitectura, manual de detección y propuesta de defensa.
- `Presentacion_Concienciacion.html`: presentación autónoma para usuarios no técnicos.
- `Implementacion/`: demo local y sus instrucciones.

## Ejecutar

Desde la carpeta del repositorio, ejecuta:

```powershell
cd Implementacion
python app.py
```

Abre `http://127.0.0.1:8000`. La aplicación solo escucha en localhost.

## Alcance seguro

No se envían mensajes, no se solicitan credenciales y solo se guardan eventos genéricos en una base SQLite local. Para la práctica, utiliza una VM sin conexión externa.
