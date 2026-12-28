# Eventos y etiquetas

Cada paso tiene su evento en Meta. Comparando uno con el siguiente ves dónde se cae la gente. Cada evento cuenta una vez por visita a la página.

## Eventos del píxel (los mandan las páginas)

| Paso | Evento |
|---|---|
| Entra en cualquier página | `PageView` |
| Primera respuesta | `InitiateCheckout` |
| Responde a cada pregunta | `QuizPregunta1` … `QuizPregunta5` |
| Sale por el filtro B2B | `QuizDescartado` |
| Ve el formulario | `QuizFormularioVisto` |
| Envía el formulario | `QuizFormularioEnviado` |
| Llega a `/resultado` | `VeAgenda` |
| … encaja y tiene fecha | `VeCalendario` |
| … encaja, pero solo está mirando | `ResultadoSinFecha` |
| … no encaja | `ResultadoNoEncaja` |
| El calendario no carga y sale el botón | `AgendaPlanB` |
| Reserva | `AgendaReservada` |
| Llega a `/gracias` | `VeGracias` |

Cal.com no avisa a la página cuando alguien elige un día o una hora, así que esos dos pasos no se miden.

## Eventos de conversión (los manda Make)

`CompleteRegistration`, `Lead` y `Schedule` salen de Make por la API de Conversiones. **No los pongas en las páginas:** contarían doble.

## Dónde mirar cuando algo falla

| Si se cae aquí | Suele ser |
|---|---|
| De `PageView` a `QuizPregunta1` | El título no dice lo mismo que el anuncio |
| De una pregunta a la siguiente | Esa pregunta no se entiende o no tiene su respuesta |
| `QuizDescartado` alto | El anuncio no deja claro que es para empresas |
| `ResultadoNoEncaja` alto | El anuncio atrae a empresas pequeñas, o tu `COSTE_MINIMO` es demasiado alto |
| De `QuizFormularioVisto` a `QuizFormularioEnviado` | No ven claro qué reciben a cambio |
| De `VeAgenda` a `AgendaReservada` | Pocos huecos o demasiado lejanos; prueba a poner tu foto |

## Etiquetas que van al webhook

| Etiqueta | Cuándo |
|---|---|
| `diagnostico` | Siempre |
| `encaje-alto`, `encaje-medio`, `encaje-bajo` | Nota de 70 o más, de 40 a 69, y menos de 40 |
| `sector-<tipo>` | La respuesta a la pregunta 1 (nueva) |
| `urgencia-<opción>` | La opción elegida (nueva) |
| `sin-fecha` | «Solo estoy mirando» (nueva) |
| `prioridad-alta` | Encaja, tiene fecha, y el volumen y el tamaño del equipo están en los tramos buenos (nueva) |
| `paid-meta` u `origen-<fuente>` | De dónde viene |

Respecto al quiz anterior desaparece `perfil-<tipo>`. Si tenías algo montado con esa etiqueta, revísalo.

## Campos del quiz anterior

Se envían todos, con los mismos nombres. `perfil`, `quien` y `dependencia` van vacíos, porque esas preguntas ya no están. Los nuevos son `sector`, `urgencia`, `con_fecha` y `prioridad`.
