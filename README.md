# Plantilla del quiz · IA Founders Accelerator, Fase 2

El embudo B2B al que mandas tus anuncios: **quiz → formulario corto → agenda → gracias**. Está pensado para una sola cosa: que la empresa agende la llamada y conteste a tu WhatsApp.

Son páginas HTML sueltas, sin programas que instalar. Se publican en Vercel en un par de clics.

| Página | Para qué sirve |
|---|---|
| `quiz.html` → `/quiz` | 5 preguntas de un toque, un formulario corto y unos segundos de «Preparando tu informe» |
| `resultado.html` → `/resultado` | Solo agendar: su cifra, quién eres y tu calendario de Cal.com con sus datos ya puestos |
| `gracias.html` → `/gracias` | Le pide que conteste a tu WhatsApp para asegurar la llamada |
| `privacidad.html` → `/privacidad` | Política de privacidad (texto de ejemplo) |
| `index.html` → `/` | Portada de relleno. Los anuncios van directos a `/quiz` |

En [`ejemplo-clinicas-estetica/`](ejemplo-clinicas-estetica/) tienes la plantilla ya adaptada a un nicho. Úsala de guía: **la estructura es la misma y las preguntas son las tuyas.** Para verla, pide a Claude Code que te la abra en local con su `servidor.py`. Esa carpeta no se publica en tu web.

> **¿Ya tenías montado el quiz anterior?** No empieces de cero: usa [`prompt-migrar-quiz-antiguo.md`](prompt-migrar-quiz-antiguo.md).

## Publicarlo

1. Pulsa **Use this template → Create a new repository**. Ponlo en privado.
2. En Vercel: **Add New → Project**, elige tu repositorio y pulsa **Deploy**. No hay que configurar nada.
3. Ya tienes `/quiz`, `/resultado` y `/gracias` funcionando con datos de ejemplo.
4. Personalízalo con la lista de abajo. Cada cambio que subas a `main` se publica solo.

Para adaptar las preguntas a tu nicho, usa [`prompt-adaptar-quiz.md`](prompt-adaptar-quiz.md).

## Lo que tienes que cambiar

### 1. Tu marca
- **Nombre y logo:** `Tu Marca`, `Tu categoría de negocio` y la `T` del cuadro, en `index`, `quiz` y `resultado`. La página de gracias no lleva logo.
- **Colores:** las líneas de `:root`, al principio de cada página. Con cambiar `--accent`, `--accent-dark` y `--accent-rgb` suele bastar. Pon los mismos en las cuatro.

### 2. El píxel de Meta
Cambia `TU_PIXEL_ID_AQUI` por tu Dataset ID en `index`, `quiz`, `resultado` y `gracias`. Sale dos veces en cada archivo: en el `script` y en el `noscript`.

### 3. El quiz (`quiz.html`, arriba del último script)
- `WEBHOOK_URL`: la dirección del webhook de tu escenario **QUIZ AUTOMATION** de Make.
- `TARIFA_HORA`: lo que le cuesta a la empresa una hora de quien hace la tarea. Sé prudente, porque en la llamada te van a preguntar de dónde sale.
- `COSTE_MINIMO`: por debajo de esta cifra al año, tu sistema no se paga solo y la persona no ve la agenda. Viene en 5.000 €, el mismo filtro de la Fase 1.
- **El título** empieza siempre por «Descubre».
- **Las 5 preguntas dependen de tu nicho.** Las que vienen son genéricas: escribe las tuyas. Lo que no cambia es para qué sirve cada una: qué tipo de empresa es, cuántas veces a la semana, cuánto tiempo cada vez, cuánta gente trabaja y para cuándo lo quieren.
- **El filtro B2B** es la última respuesta de la primera pregunta, la que lleva `salida:true`. Quien la elige se va sin dejar datos. Escríbela pensando en quién te va a llegar por error: si vendes a clínicas, es «Busco un tratamiento para mí».
- **Los tres pasos de «Preparando tu informe»**, con las palabras de tu nicho.

### 4. La agenda (`resultado.html`, arriba del script)
- `CALENDAR_EMBED_URL`: el enlace de tu evento de Cal.com, por ejemplo `https://cal.com/tu-usuario/diagnostico`.
- `PERSONA`: tu nombre, tu cargo y la duración real de la llamada.
- **Tu foto** (opcional): cuadrada y mirando a cámara. Súbela a la carpeta como `foto.jpg` y pon `foto: '/foto.jpg'`. Sin foto salen tus iniciales, pero la gente agenda mejor con una cara delante.
- `WEBHOOK_URL_NOENCAJE` (opcional): otro webhook, para quien no encaja y aun así te cuenta su caso.

### 5. La página de gracias (`gracias.html`)
No hay que tocar nada. Lee el texto y comprueba que vas a cumplirlo: dice que escribes tú por WhatsApp.

### 6. La privacidad
Cambia los datos de ejemplo de `privacidad.html` por los tuyos y pide que te la revise alguien que sepa. Es un texto genérico, no asesoría legal.

## Lo que tienes que configurar fuera

**En Cal.com**
- La duración del evento es la misma que pone en tu página.
- Horario en tu zona horaria, antelación mínima de 1 hora y reservas hasta 14 días vista. Con más margen, la gente se olvida y no aparece.
- Deja obligatorios solo nombre y email. Cada pregunta extra te quita reservas, y esos datos ya los tienes del quiz.
- No actives «requiere confirmación»: el escenario de Make espera reservas ya hechas.
- En el evento, pon la redirección tras reservar a `https://tu-dominio.com/gracias`. Sirve para quien reserve desde la página de Cal.com.
- Crea el webhook de «reserva creada» hacia tu escenario **CAL AUTOMATION**.

**En Make**
1. Importa `QUIZ AUTOMATIION.blueprint.json` y `CAL AUTOMATION.blueprint.json`.
2. Conecta tu Airtable y elige tu base y tus tablas en cada módulo.
3. En «Set multiple variables», rellena `DATASET_ID`, `ACCESS_TOKEN` y `tu_web_url` con los tuyos.
4. **Escribe los dos correos, que vienen vacíos.** El formulario promete un informe por email: si no lo mandas, empiezas la relación incumpliendo. Aquí tienes uno para quien encaja:

```
Asunto: {{1.name}}, aquí tienes tu informe

Hola, {{1.name}}:

Esto es lo que sale con tus respuestas:

- Veces a la semana: {{1.frecuencia}}
- Tiempo cada vez: {{1.minutos_tarea}}
- Horas al año que se os van: {{1.horas_anuales}}
- Lo que os cuesta: unos {{1.coste_anual}} € al año

Es una estimación prudente. En la llamada la ajustamos a tu caso y te enseño qué parte se puede quitar.

Si todavía no has elegido hora, puedes hacerlo aquí: [enlace a tu Cal.com]
```

Para que Make te ofrezca esos campos, pulsa «Redetermine data structure» en el webhook y rellena tu quiz una vez.

**Tu WhatsApp**
La página de gracias dice que vas a escribir para confirmar. Escribe a cada reserva el mismo día, a mano o con una automatización.

## Nunca subas claves al repositorio

El token de Meta va **solo dentro de Make**. Si exportas tu escenario y lo subes a GitHub, el token va dentro del archivo. Si alguna vez se te cuela, borrarlo no basta: anúlalo en Meta y crea otro.

## Antes de encender los anuncios

- [ ] Has rellenado el quiz entero desde el móvil, abriéndolo dentro de Instagram, en menos de 2 minutos.
- [ ] El lead de prueba ha entrado en Airtable y te ha llegado el correo.
- [ ] Has reservado una llamada de prueba, has acabado en `/gracias` y la fecha aparece en Airtable. Luego la has cancelado.
- [ ] Con la última respuesta de la primera pregunta sales sin ver el formulario.
- [ ] Has escrito por WhatsApp al número de prueba para confirmar, como dice la página de gracias.
- [ ] En el Administrador de eventos de Meta ves los eventos de [`eventos-por-pantalla.md`](eventos-por-pantalla.md).

## Cómo funciona por dentro

- La nota va de 0 a 100. **A partir de 40 encaja** y ve la agenda. Si la cifra anual no llega a `COSTE_MINIMO`, no encaja aunque el resto puntúe bien. Es el mismo 40 del filtro de Make: si lo cambias en `CORTE_ENCAJA`, cámbialo también allí.
- `localStorage.diag_result` lleva los datos del quiz a la agenda. `diag_attrib` guarda de qué anuncio viene la persona. `diag_cita` lleva la fecha reservada a la página de gracias.
- `CompleteRegistration`, `Lead` y `Schedule` los manda Make por la API de Conversiones. No los pongas también en las páginas: contarían doble.
- «Preparando tu informe» dura 4,5 segundos (`ESPERA_INFORME_MS`). Mientras, los datos viajan a Make.
- Si el calendario no carga, sale un botón que lo abre en Cal.com con los datos ya puestos.
- Si abres las páginas en tu ordenador (`localhost`), no se manda nada a Meta: los eventos y los datos salen en la consola.
