# Prompt para adaptar tu quiz con Claude
*IA Founders Accelerator · Fase 2*

> **Cómo usarlo:** abre Claude Code en la carpeta de tu quiz, o el proyecto de Claude donde tienes tu oferta de la Fase 1 con `quiz.html`, `resultado.html` y `gracias.html` adjuntos. Pega el prompt y cambia solo lo que está entre corchetes.

---

```
Quiero adaptar esta plantilla de quiz a mi nicho. Lee enteros quiz.html, resultado.html y gracias.html antes de tocar nada.

Mi nicho: [tu nicho].
Mi oferta: [pégala, o di «está en el contexto de este proyecto»].
La tarea que les quito: [por ejemplo, pasar pedidos a mano].
Facturación mínima de mis clientes: [por ejemplo, 500.000 €].
Mi marca: [nombre], colores [tus colores en hexadecimal].
Quién sale en la agenda: [tu nombre, tu cargo, duración de la llamada].

Cambia solo esto:
1. El título y los textos del quiz, con las palabras que usa mi cliente.
2. Los textos y las respuestas de las 5 preguntas. Mantén los "id", el orden y para qué sirve cada una: por dónde les llega, cuántos al mes, con qué lo gestionan, para cuándo lo necesitan y cuánto facturan.
3. Los tramos de facturación. El primero es mi mínimo y lleva "salida:true".
4. Qué respuesta de «con qué lo gestionan» descarta en mi nicho, si es que descarta alguna.
5. MINUTOS_POR_TAREA y TARIFA_HORA, con valores prudentes. Dime de dónde los sacas.
6. PERSONA, los colores de :root y el nombre de la marca en las cuatro páginas.

Reglas:
- Siguen siendo 5 preguntas, con 4 o 5 respuestas cortas cada una (que quepan en una línea en el móvil).
- El formulario pide solo nombre, email y WhatsApp. No añadas campos.
- /resultado sirve solo para agendar. No añadas informe, vídeo ni precios.
- No toques el script del píxel, los nombres de los eventos, la función del webhook, los nombres de los campos que envía ni el corte de 40.
- No te inventes datos, clientes ni resultados míos.

Al terminar, comprueba estas cuatro combinaciones y enséñame la nota de cada una: mi cliente ideal, uno normal, uno que no encaja y uno por debajo del mínimo. Los dos primeros tienen que pasar de 40.
```

---

## Antes de darlo por bueno
- Rellena tú el quiz entero en el móvil: se completa en **menos de 2 minutos**.
- La pregunta 1 y todas sus respuestas se ven sin bajar.
- Con Meta Pixel Helper (extensión de Chrome), comprueba que salta el `PageView`.
- Sigue la lista «Antes de encender los anuncios» del [README](README.md).
