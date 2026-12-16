# Laboratorio educativo de detección de phishing

**Proyecto académico · Aula Norte es una organización ficticia**  
**Alcance:** demostración local, aislada y con datos no sensibles.

## 1. Resumen

El proyecto explica cómo la urgencia y la aparente autoridad pueden influir en las decisiones de una persona. Una demo local representa un mensaje y una página ficticios, registra únicamente eventos genéricos de navegación y termina con una explicación educativa. No envía mensajes, no suplanta organizaciones reales, no solicita credenciales y no se conecta a servicios externos.

## 2. Análisis de ingeniería social

| Disparador | Cómo se presenta en ejemplos de phishing | Señal que debe notar el usuario |
|---|---|---|
| Urgencia | “Actúa hoy” o “tu acceso se pausará” | Presiona para actuar antes de verificar |
| Miedo | Amenazas de pérdida de acceso o sanciones | Busca que la persona evite una consecuencia sin comprobarla |
| Autoridad | Aparente mensaje de soporte, administración o una institución | El nombre o logotipo no prueban quién controla el enlace |

La demo usa un aviso moderado y ficticio, seguido inmediatamente por una explicación. No se distribuye a participantes externos ni se emplea para medir o avergonzar a nadie.

## 3. Arquitectura y flujo de datos

```text
Mensaje ilustrativo en la aplicación local
                 │
                 ▼
Página ficticia de Aula Norte (sin formulario de inicio de sesión)
                 │
                 ▼
POST local con un tipo de evento permitido
                 │
                 ▼
SQLite: tipo de evento + fecha UTC
                 │
                 ▼
Página de explicación y resumen agregado
```

### Datos guardados

| Columna | Tipo | Descripción |
|---|---|---|
| `id` | entero autoincremental | Identificador técnico del evento |
| `event_type` | texto con valores permitidos | `message_opened`, `demo_page_viewed` o `debrief_opened` |
| `created_at` | texto ISO-8601 UTC | Momento en que se guardó el evento |

No se almacenan nombres, contraseñas, direcciones de correo, IP, agente de usuario, texto libre ni identificadores de sesión. El backend rechaza campos adicionales y eventos que no estén en la lista permitida.

## 4. Justificación tecnológica

- **HTML:** estructura semántica y accesible de las etapas.
- **CSS:** diseño adaptable a pantallas pequeñas y estilos del entorno ficticio.
- **JavaScript:** cambios de etapa y envío de un evento predefinido al servidor local.
- **Python (biblioteca estándar):** servidor HTTP pequeño enlazado exclusivamente a `127.0.0.1`; evita instalar paquetes para esta demo.
- **SQLite:** archivo local adecuado para un prototipo de una sola máquina, sin servicio de base de datos externo.

Esta elección reduce dependencias y mantiene todos los componentes en el equipo de demostración. No está diseñada para producción ni para recibir tráfico de red.

## 5. Laboratorio y controles éticos

1. Ejecutar el proyecto en una VM dedicada.
2. Desactivar el adaptador de red o, si la clase requiere comunicación entre VMs, usar una red interna sin salida a Internet y verificarlo antes de la sesión.
3. La aplicación escucha solo en `127.0.0.1`, no en una interfaz de red pública.
4. No enviar correos ni mensajes. La tarjeta de mensaje forma parte de la propia aplicación.
5. No introducir credenciales reales ni de prueba: la demo no tiene campos de credenciales.
6. La marca y el dominio son ficticios; `.invalid` se muestra como ejemplo textual, no es un enlace operativo.
7. El registro no incluye datos identificables. Al terminar el ejercicio, cerrar el servidor con `Ctrl+C`.
8. Presentar el propósito y explicar las señales inmediatamente después de la interacción.

## 6. Manual de detección

- Lee el dominio completo; comprueba errores, palabras añadidas y dominios inesperados.
- No confíes solo en el candado HTTPS: cifra la conexión, pero no garantiza que el sitio sea legítimo.
- Trata con cautela solicitudes inesperadas de inicio de sesión, incluso si parecen venir de una figura de autoridad.
- Desconfía de mensajes que combinan una amenaza con un plazo inmediato.
- Evita abrir enlaces inesperados. Accede escribiendo la dirección conocida o usando un marcador previamente guardado.
- Verifica solicitudes por un canal oficial independiente y reporta el mensaje al equipo correspondiente.

## 7. Mitigación propuesta

1. **MFA resistente al phishing:** priorizar passkeys o llaves de seguridad FIDO2. MFA reduce el riesgo, pero no reemplaza la verificación del dominio.
2. **Filtrado de correo y DNS:** bloquear dominios maliciosos conocidos y revisar adjuntos o enlaces.
3. **Canal de reporte claro:** permitir reportar mensajes sospechosos sin penalizar errores honestos.
4. **Capacitación breve y recurrente:** practicar la pausa, la verificación independiente y el reporte.
5. **Respuesta a incidentes:** si alguien ingresó información en un sitio real sospechoso, contactar de inmediato a soporte, cambiar la contraseña desde el sitio legítimo y revisar sesiones activas.

## 8. Análisis de riesgos

Un ataque real de phishing puede permitir el acceso no autorizado a correo, sistemas internos o servicios financieros; facilitar fraude y suplantación; y generar costos de investigación, recuperación y notificación. El impacto depende de los privilegios de la cuenta, la reutilización de contraseñas, los controles de acceso y la rapidez de respuesta.

La vulnerabilidad humana no es una falla moral individual: la presión, la carga de trabajo y la apariencia de autoridad pueden afectar a cualquiera. Por ello, las defensas deben combinar controles técnicos, procesos claros y una cultura de reporte sin culpabilización.

| Riesgo | Impacto potencial | Control recomendado |
|---|---|---|
| Contraseña entregada a una página falsa | Toma de cuenta y acceso a información | Passkeys/FIDO2, gestor de contraseñas y reporte rápido |
| Reutilización de contraseña | Compromiso de otras cuentas | Contraseñas únicas y MFA |
| Enlace malicioso | Exposición a fraude o descarga no deseada | Filtrado DNS/correo y verificación del dominio |
| Reporte tardío | Mayor tiempo de acceso del atacante | Canal de reporte simple y plan de respuesta |

## 9. Guion de demostración

1. Mostrar que la aplicación es local y que la VM está aislada.
2. Abrir la tarjeta del mensaje ficticio y pedir al público que observe urgencia y autoridad.
3. Abrir la página de ejemplo; señalar la marca ficticia y el dominio `.invalid`.
4. Continuar a la explicación y mostrar el resumen de eventos genéricos.
5. Explicar que no hubo formulario de credenciales ni datos personales.
6. Cerrar el servidor y responder preguntas sobre detección y mitigación.

## 10. Criterios de aceptación

- [ ] La demo abre en localhost y muestra las tres etapas.
- [ ] Solo se registran eventos de una lista fija.
- [ ] El servidor rechaza datos adicionales y eventos no permitidos.
- [ ] La aplicación no carga recursos externos ni ofrece campos para credenciales.
- [ ] El equipo demuestra que la VM no tiene salida a Internet.
- [ ] La presentación y el manual explican detección, mitigación y respuesta.

## 11. Correspondencia con la rúbrica

| Criterio | Peso | Evidencia para la entrega |
|---|---:|---|
| Diseño y arquitectura técnica | 20 pts | Diagrama de flujo, esquema SQLite y justificación de tecnologías |
| Implementación de la simulación | 20 pts | Demo local funcional, registro de eventos permitidos y explicación final |
| Ética y seguridad del entorno | 30 pts | VM sin salida externa, sin mensajes enviados ni credenciales recopiladas |
| Análisis de mitigación | 15 pts | Riesgos organizacionales y controles como MFA resistente al phishing y filtrado |
| Material de concienciación | 15 pts | Presentación y guía de detección para público no técnico |

La sustitución de la captura de credenciales por eventos genéricos es deliberada: permite demostrar el flujo técnico de forma segura sin recolectar secretos.

## 12. Ejecución

Consulta [LEEME.md](Implementacion/LEEME.md) para iniciar la demo. La presentación independiente está en [Presentacion_Concienciacion.html](Presentacion_Concienciacion.html).
