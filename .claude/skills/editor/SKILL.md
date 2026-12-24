---
name: editor
description: Edita de principio a fin los reels hablados de Solange (@solange_mirelis) con su estilo ya aprobado, sin que tenga que repetir el contexto. Usar con /editor o cuando diga que hay un video grabado, un bruto nuevo, que edite un reel o que corrija uno ya editado.
---

# /editor — reels de Solange

Hablar en español. Solange graba y escribe `/editor`; todo lo demás ya está decidido aquí. No volver a preguntarle estilo, carpetas ni herramientas. Si escribe algo después de `/editor` (tema, palabra clave, un cambio), eso manda sobre este archivo.

## 0. Reel modelo (a Solange le encantó: repetir esta receta)
«Me da miedo dejar lo seguro», 23-dic-2026, 53,5 s. Configuración en `.trabajo.nosync/cfg/r6.json`; copia intacta del motor en `.trabajo.nosync/motor_aprobado_2026-12-23/`, por si algo se rompe. Usarlo como punto de partida de todo reel nuevo:
1. **0–3 s, gancho:** su frase exacta en 2 líneas grandes + línea dorada con la promesa («haz esto antes de decidir»), sin subtítulos encima. Empieza en color.
2. **Frase vaga tachada** en el momento en que la dice.
3. **Animación a pantalla completa** con lo que enumera: cada punto entra justo cuando lo nombra, con su sonido y sin subtítulos duplicados.
4. **Tramo corto en blanco y negro** (4–5 s) con voz de radio para el problema; el color vuelve con destello en «Yo soy médica».
5. **Pantallazos vino** de 2–4 palabras en las frases fuertes, repartidos por todo el reel.
6. **Una sola toma de su vida**, donde ilustra la frase. Sin relleno.
7. **Animación para guardar** en la parte útil (la libreta con las 3 preguntas escribiéndose).
8. **Metáfora visual** de la idea central (MIEDO gigante que se encoge; la etiqueta con su nombre).
9. **Cierre:** cartel con caja dorada que repite la acción que ella pide.

Cambiar siempre las animaciones y metáforas según el guion: se repite la estructura, no los dibujos.

## 1. Encontrar el video
- Todo vive en su iMac: `~/Documents/Claude editor` (computadora «iMac-de-Solange», carpeta «Claude editor»). Desde una sesión en la nube, pedir esa carpeta con `list_computer_folders` y `request_computer_folder`; si la iMac está apagada, decírselo.
- El bruto es el video más nuevo de `Brutos/`. Si hay varios sin editar, editarlos todos.
- Leer el `CLAUDE.md` de esa carpeta: tiene las reglas de calidad y herramientas.
- Tomar `shasum -a 256` del bruto antes y después. **Nunca** modificarlo, moverlo ni borrarlo.

## 2. Transcribir y corregir
- `.herramientas/venv/bin/python -I .herramientas/transcribir.py <video> .trabajo.nosync/texto`
- Leer el texto completo buscando sentido, no solo palabras: el modelo junta o cambia palabras («dejarlo seguro» era «dejar lo seguro»; «Yifu» es «Jifu»). Volver a transcribir por separado los tramos dudosos.
- Mostrarle el texto corregido en el chat. Seguir sin esperar, salvo que una palabra dudosa cambie el mensaje.
- Revisar las palabras que caen dentro de un silencio: el tiempo está mal y hay que ajustarlo en una copia del `.palabras.json`.

## 3. Planear el reel (45–60 s finales)
Crear `.trabajo.nosync/cfg/<nombre>.json`; copiar de `cfg/r6.json` (el ejemplo más completo). Decidir según el guion:

| Clave | Uso |
|---|---|
| `titulo` | Gancho: 2 líneas Anton + 1 línea dorada en Lora. `titulo_y` 1060–1090, `titulo_tapa_subs: true` |
| `byn` | Blanco y negro + voz de radio + tic-tac en el problema o la excusa (4–6 s); vuelve el color con destello en el giro («Yo soy médica…») |
| `tachados` | Excusas o frases vagas entre «comillas», se tachan en dorado |
| `pantallazos` | 3–4 frases cortas a pantalla completa, fondo vino, 0,7–0,9 s |
| `broll` | Animaciones o tomas de su vida atadas a una frase. `sin_subs: true` si la animación ya muestra el texto |
| `carteles` | CTA del cierre, con la palabra clave o la acción en caja dorada |
| `claves` | Palabras en dorado con golpe de zoom |
| `sonidos`, `cupos`, `barra` | Opcionales: reacciones, contador de cupos, barra del año |
| `max_gap` | 99 para no rellenar con tomas sueltas; poner B-roll solo cuando ilustra la frase |

El CTA sale de lo que ella dice en el video. Si menciona una palabra clave, recordarle que su bio debe decir la misma. No inventar ofertas, cifras ni promesas.

## 4. Animaciones
- Ya hechas en `.trabajo.nosync/broll/`. Trading: `velas_ganancia`, `retiros`, `boton_comprar`, `jornada`, `escalera`, `checklist`. Miedo y decisiones: `ficha_paciente`, `libreta`, `miedo_chico`, `etiqueta_nombre`. Su vida: `evento_yo`, `bosque`, `aeropuerto`, `caminando`.
- No usar `grabando`, `tablet` ni `cafe`: se quitaron de sus reels.
- `ficha_paciente`, `libreta` y `etiqueta_nombre` tienen texto del reel «Me da miedo dejar lo seguro»: cambiarlo antes de usarlas en otro.
- Crear 2–4 nuevas por reel a la medida del guion, tomando `graficos_miedo.py` como modelo: fondo casi negro con brillo vino, nada debajo de y=1230, y cada elemento entra cuando ella lo dice. Agregar su sonido en `sonidos.py`.

## 5. Estilo aprobado
- Blanco, dorado `#F3CD8C`, vino `#8E1B30`. Anton para títulos, Montserrat ExtraBold para subtítulos en minúscula, Lora itálica dorada para la palabra clave.
- Subtítulos de 2–3 palabras que aparecen una a una, y≈1250, debajo del micrófono. Nunca texto sobre la cara; nada importante por debajo de y=1650 ni en el borde derecho.
- Velocidad 1.2x, silencios cortados, zoom alternado por frase.
- Voz a −14 LUFS aprox.; los efectos acompañan y nunca la tapan. Todo sonido es sintetizado, sin derechos de autor.

## 6. Render
`.herramientas/venv/bin/python -I .trabajo.nosync/editar.py .trabajo.nosync/cfg/<nombre>.json`
- Tarda pocos minutos. Una línea `AVISO: no encontre la frase` significa que ese efecto no salió: corregir la frase.
- Antes de cambiar el motor (`editar.py`, `efectos.py`, `sonidos.py`), guardar copia en `.trabajo.nosync/`.
- No pisar un reel terminado de otro video. Una corrección pedida se guarda con « v2», « v3».

## 7. Revisar antes de entregar (siempre)
1. Hoja con un cuadro por segundo y mirarla: cara libre, nada cortado ni encimado, animaciones a tiempo.
2. Transcribir el reel terminado y comparar con el guion: que no falte ninguna palabra, sobre todo la última.
3. Medir con `ebur128` y comprobar que el volumen no cae al final.
4. Huella del bruto idéntica.
Corregir y volver a renderizar lo que falle. No entregar con fallas conocidas.

## 8. Entregar
- `Terminados/Reel - <título>.mp4` (máxima calidad) y `Terminados/Para el celular/` (CRF 20, para mandarlo al teléfono).
- Caption en `Terminados/Reel - <título> - caption.txt` y en el chat: gancho, desarrollo corto, pregunta para comentar, llamado a guardar/enviar o palabra clave, 5 hashtags. En trading, incluir el aviso de riesgo.
- En el chat: dónde está, duración, qué palabras se corrigieron y sugerencia de canción en tendencia al 5–10 %.
- No publicar en Instagram sin que ella lo pida.

## 9. Mejorar con cada reel
Cuando Solange corrija algo que valga para los próximos, agregarlo abajo con la fecha, en una línea, y decírselo. Si contradice algo de arriba, cambiar lo de arriba.

### Aprendido
- 2026-12-23: dejar aire entre la línea grande y la dorada del título (ya está en el motor).
- 2026-12-23: a Solange le encantó la edición de «Me da miedo dejar lo seguro»; es el modelo (sección 0).
