# Prompt para adaptar tu quiz con Claude
*IA Founders Accelerator · Fase 2*

> **Cómo usarlo:** abre Claude Code en la carpeta de tu quiz, pega el prompt y cambia solo lo que está entre corchetes.

---

```
Quiero adaptar esta plantilla de quiz B2B a mi nicho. Antes de tocar nada, lee enteros quiz.html, resultado.html y gracias.html, y la carpeta ejemplo-clinicas-estetica/, que es la misma plantilla ya adaptada a un nicho. Úsala de referencia del resultado que busco, no copies sus preguntas.

Mi nicho: [a qué empresas vendo].
Mi oferta: [pégala, o di dónde está].
La tarea que les quito: [por ejemplo, responder consultas y dar citas].
Quién me puede llegar por error: [por ejemplo, pacientes que buscan un tratamiento].
Mi marca: [nombre], colores [en hexadecimal].
Quién sale en la agenda: [tu nombre, tu cargo, duración de la llamada, y tu foto si la has puesto en la carpeta].
Mi evento de Cal.com: [enlace].

Primero proponme las 5 preguntas con sus respuestas y espera a que te diga que sí. Después cambia solo esto:
1. El título, que empieza siempre por «Descubre», y los textos, con las palabras que usa mi cliente.
2. Las 5 preguntas y sus respuestas. Mantén los "id", el orden y para qué sirve cada una: qué tipo de empresa es, cuántas veces a la semana, cuánto tiempo cada vez, cuánta gente trabaja y para cuándo lo quieren.
3. La última respuesta de la pregunta 1: es el filtro B2B y lleva "salida:true". Escríbela para quien me puede llegar por error, y ajusta el texto de la pantalla de salida.
4. "semana", "minutos", TARIFA_HORA y COSTE_MINIMO, con valores prudentes. Dime de dónde los sacas.
5. Los tres pasos de «Preparando tu informe».
6. PERSONA, CALENDAR_EMBED_URL, los colores de :root y el nombre de la marca en todas las páginas.

Reglas:
- Siguen siendo 5 preguntas, con 4 o 5 respuestas cortas que quepan en una línea en el móvil.
- El formulario obliga solo a nombre, email y WhatsApp. El nombre de la empresa es opcional. No añadas más campos.
- /resultado sirve solo para agendar. No añadas informe, vídeo ni precios.
- /gracias solo pide que contesten a mi WhatsApp. No añadas vídeo.
- No toques el script del píxel, los nombres de los eventos, la función del webhook, los nombres de los campos que envía, la espera del informe ni el corte de 40.
- No te inventes datos, clientes ni resultados míos.

Al terminar, dime qué nota y qué cifra anual saca cada uno de estos cuatro: mi cliente ideal, uno normal, uno demasiado pequeño y uno que me llega por error. Los dos primeros tienen que ver la agenda. Después ábreme el quiz en local para que lo recorra yo.
```

---

## Antes de darlo por bueno
- Rellena tú el quiz entero en el móvil: se completa en **menos de 2 minutos**.
- La pregunta 1 y todas sus respuestas se ven sin bajar.
- Con Meta Pixel Helper (extensión de Chrome), comprueba que salta el `PageView`.
- Sigue la lista «Antes de encender los anuncios» del [README](README.md).
