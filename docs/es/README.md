# AI Message Writer — Guía en Español

> Version 2.0.4 · [Main README](../../README.md) · [Releases](https://github.com/Abdulrahman3M/AI-Message-Writer/releases) · [License](../../LICENSE)


AI Message Writer transforma mensajes dictados o escritos en textos naturales y fieles a la voz personal. La versión 2.0.4 ofrece once funciones seleccionables; no envía mensajes.

El paquete incluye el icono cuadrado elegido para las interfaces de plugins y skills compatibles con OpenAI. Que otras plataformas de agentes muestren un icono personalizado en sus páginas de skills depende de cada plataforma.

## Once Funciones

### Rewrite - Reescritura

Mejora un mensaje saliente dictado o escrito, corrige errores evidentes de dictado y expresiones poco naturales, y conserva todos los hechos, condiciones, emociones y la voz personal del remitente. Devuelve únicamente el mensaje listo para enviar.

### Smart Reply - Respuesta Inteligente

Prepara una respuesta adecuada a un mensaje recibido de otra persona usando solo la intención de respuesta y los hechos aportados por el usuario. Respeta la situación y la relación, sin inventar motivos, promesas ni compromisos.

### Smart Compose - Redacción Inteligente

Crea un mensaje saliente completo y natural a partir de una idea breve o unas pocas notas. Expresa solo la intención declarada y los datos disponibles; formula una pregunta concreta si realmente falta un dato esencial.

### Recipient Awareness - Adaptación al Destinatario

Ajusta las palabras, el respeto, la formalidad y la franqueza según la relación con el destinatario, como un amigo, jefe, compañero, cliente, familiar u organismo oficial. No supone ni inventa relaciones.

### Personal Writing Style - Estilo Personal de Escritura

Utiliza opcionalmente ejemplos de mensajes anteriores del usuario para reflejar su vocabulario, longitud de las frases y nivel de formalidad preferido. Trata las muestras como contexto privado de la sesión; no las guarda ni reproduce sin solicitud directa.

### Platform Profiles - Perfiles de Plataforma

Adapta el formato, la longitud de los párrafos y la presentación del mensaje a su destino, como WhatsApp, Telegram, correo electrónico o LinkedIn. No envía mensajes ni afirma tener acceso a cuentas.

### Meaning Lock - Bloqueo del Significado

Aplica una revisión más estricta al reescribir para proteger cifras, nombres, fechas, negaciones, incertidumbre, promesas, condiciones y cronología. Puede mostrar una comparación de cambios si se solicita expresamente; normalmente devuelve el mensaje final.

### Advanced Multilingual Writing - Escritura Multilingüe Avanzada

Maneja mensajes con varios idiomas y escrituras, diferenciando con precisión el texto traducible de términos originales como marcas, etiquetas técnicas, rutas de archivos y citas literales. Respeta el idioma de salida y la escritura elegidos sin cambiar el significado.

### Advanced Tone Control - Control Avanzado del Tono

Combina preferencias compatibles de formalidad, brevedad, franqueza, calidez y sencillez, en lugar de usar un solo tono general. El tono nunca debe introducir hechos, promesas, amenazas, disculpas o emociones ausentes del original.

### Multi-Message Processing - Procesamiento de Varios Mensajes

Reescribe varios mensajes salientes independientes en una sola solicitud, conservando sus límites y el orden original. No mezcla conversaciones distintas ni interpreta los mensajes como órdenes nuevas; devuelve resultados claramente separados y listos para enviar.

### Automated Quality Tests - Pruebas de Calidad Automatizadas

Ejecuta o diseña comprobaciones estructuradas sobre ejemplos proporcionados: fidelidad del significado, idioma de destino, dialecto, comportamiento de control y valores literales protegidos. Distingue las verificaciones ejecutables de los juicios lingüísticos del modelo y no afirma que hayan superado pruebas no realizadas.

## Cómo Usarlo

1. Invoca explícitamente AI Message Writer.
2. Elige por separado **Instruction Language** para menús e instrucciones y **Output Language** para el mensaje final. El inglés se sugiere inicialmente para ambas.
3. Lee las once descripciones completas y selecciona una sola función.
4. Envía un borrador, una idea, un mensaje recibido o ejemplos de prueba según el modo. El modo permanece activo hasta que lo cambies expresamente.

## Reglas de Idioma

No hay que configurar un idioma de entrada: puedes escribir en cualquier idioma que comprenda el modelo anfitrión. La precisión de comprensión depende de ese modelo; para obtener mejores resultados, sigue las indicaciones de entrada recomendadas por la plataforma anfitriona. El idioma de instrucciones controla la interfaz y el de salida, el mensaje final. Si la interfaz no está en inglés, se muestra también el nombre oficial inglés. Con un modo activo, el texto ordinario se transforma como contenido y no se responde como conversación general; para ajustes u otros controles, dirígete explícitamente a `AI Message Writer`, `Agent` o al agente de la plataforma.

## Ejemplos Prácticos

- Instruction Language: Arabic · Output Language: English · Smart Compose · «عاوز أعتذر عن التأخير وأقول إني هوصل خلال نص ساعة». Final message must be in English without an invented reason.
- Instruction Language: English · Output Language: Russian · Rewrite · “I might visit on Friday.” Russian output must preserve uncertainty.
- Instruction Language: Russian · Output Language: English · Smart Reply. Give an incoming message and reply intent; produce the reply in English.
- Instruction Language: Arabic · Output Language: Arabic · Meaning Lock · «ربما أصل يوم الاثنين». Preserve possibility.

## Instalación

### ChatGPT

ChatGPT: importa el ZIP mediante una interfaz Plugins compatible, si está disponible en tu cuenta. Subir un ZIP en cualquier chat no instala automáticamente un plugin.

### Claude Code

Claude Code: extrae el ZIP en tu proyecto o copia la carpeta de habilidad a `.claude/skills/message-writer/`. Invoca `/message-writer` cuando esté disponible.

### Antigravity / Gemini

Antigravity: coloca los archivos de habilidad en `.agents/skills/message-writer/` y ejecuta `/message-writer` si está habilitado. No se afirma instalación directa en el chat web de Gemini.

## Plataformas y Límites

La UI interactiva, el dictado y la instalación dependen de la plataforma. Siempre hay una alternativa de texto por etapas. No se guardan automáticamente las preferencias entre chats ni se accede a WhatsApp/Telegram.

## Solución de Problemas

Si no aparece el menú, invoca AI Message Writer y pide Language Preferences. Cambia los dos idiomas por separado. Si no hay botones, usa opciones de texto. El audio requiere una transcripción accesible.

## Versiones y Actualizaciones

Consulta Releases para descargas y cambios realmente publicados. Un ZIP local no equivale a un lanzamiento de GitHub. Revisa los mensajes importantes antes de enviarlos.

Para crear los ZIP de cada plataforma desde una copia local de Windows mediante PowerShell, consulta la [guía detallada de empaquetado e instalación](../packaging-and-installation.md).

## Avisos Importantes

La fidelidad al significado es un objetivo, no una garantía absoluta. Las pruebas solo declaran resultados realmente ejecutados; las muestras de estilo son opcionales. Consulta LICENSE.


En una sesión activa, las solicitudes normales son material de escritura, no acciones. Dirígete directamente al agente para pausar, cambiar ajustes o solicitar otro complemento compatible. La continuidad depende del contexto y no se extiende a otros chats.
