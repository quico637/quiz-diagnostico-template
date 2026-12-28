# Prompt para pasar tu quiz antiguo al embudo nuevo
*IA Founders Accelerator · Fase 2*

> **Para quién es:** para ti si ya tienes publicado el quiz anterior, el que enseña el informe largo en `/resultado`. Mantienes tus textos, tu marca, tu píxel, Make y Airtable.
>
> **Cómo usarlo:** abre Claude Code en la carpeta de tu quiz, pega el prompt y cambia lo que está entre corchetes.

---

```
Quiero pasar mi embudo de quiz a la versión nueva de la plantilla de IA Founders Accelerator:
https://github.com/quico637/quiz-diagnostico-template

Primero:
1. Lee mis archivos actuales enteros y dime qué preguntas, campos del formulario, eventos del píxel, webhooks y calendario tengo.
2. Descarga la plantilla nueva en una carpeta temporal y lee su README.md, quiz.html, resultado.html, gracias.html y eventos-por-pantalla.md.
3. Guarda una copia de mis páginas actuales en una carpeta "anteriores/", fuera de lo que se publica (añádela a .vercelignore).

Después monta la versión nueva con lo mío:
- Quiz de 5 preguntas: por dónde les llega, cuántos al mes, con qué lo gestionan, para cuándo lo necesitan y cuánto facturan. Reutiliza mis textos donde encajen. Si quitas una pregunta que servía para la cifra anual, pon un supuesto prudente en su lugar y dímelo.
- Quien factura menos de [TU MÍNIMO, p. ej. 500.000 €] ve la pantalla de salida: ni formulario ni envío al webhook.
- Formulario de una pantalla: solo nombre, email y WhatsApp.
- /resultado: solo la agenda, con mi evento de Cal.com [ENLACE] y mi foto [URL].
- /gracias: página nueva, con mi vídeo [ENLACE, o vacío].

No puede cambiar:
- La URL de mis webhooks ni los nombres de los campos que ya envío. Los de las preguntas que quites se siguen enviando vacíos ('').
- El corte de 40 que usa mi escenario de Make.
- Mi píxel, la captura de UTM, fbp, fbc y fbclid, ni mi dominio.
- CompleteRegistration, Lead y Schedule los manda Make. Si alguna página los dispara, quítalos.

Pruébalo en local antes de publicar, con el webhook simulado, a 375×548 y a 1280 px. Recorre las cuatro ramas: encaja, encaja sin fecha, no encaja y sale por facturación. Enséñame los eventos de cada una y el JSON que iría al webhook, comparado con el de mi versión anterior. No publiques nada hasta que te lo diga.

Al final, dame la lista de lo que tengo que tocar yo en Cal.com y en Make.
```

---

## Después de publicarlo
- Haz tú una prueba completa, reserva incluida, y cancélala.
- Apunta el día del cambio, para comparar las llamadas agendadas de antes y de después.
- Si algo falla, vuelve a poner las páginas de `anteriores/`.
