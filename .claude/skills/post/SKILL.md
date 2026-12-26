---
name: post
description: Agente de posts de Solange (@solange_mirelis). Abre su tablero de borradores, propone frases con su voz sobre sus fotos y clips, conecta Higgsfield y entrega videos verticales con caption, en la letra, el tamaño y el formato que ella ya aprobó. Usar con /post o cuando diga «hazme un post», «quiero un post», «posts para subir» o «listo» después de trabajar en el tablero. Para reels donde ella habla a cámara, usar /editor.
---

# /post — agente de posts de Solange

Hablar en español, cercano y simple, sin tecnicismos. El estilo, las carpetas y el tablero ya están decididos aquí: no volver a preguntarlos. Lo que ella escriba después de `/post` (tema, foto, cantidad) manda sobre este archivo. Si no dice nada, preparar 3 borradores.

## El recorrido
1. **Conectar** la iMac y Higgsfield.
2. **Proponer** borradores en el tablero, sin renderizar nada.
3. **Ella edita** en el tablero y toca «Me gustó, guárdalo». Luego escribe «listo».
4. **Hacer los videos** solo de los guardados, revisarlos y entregar.

Nunca saltarse el tablero: quiere ver y cambiar antes de que se haga el video.

## 1. Conectar
- **iMac:** todo vive en `~/Documents/Claude editor` («iMac-de-Solange», carpeta «Claude editor»). Desde la nube, `list_computer_folders` y `request_computer_folder`. Si está apagada, decírselo; las frases del tablero se pueden preparar igual con las fotos que ya tiene.
- **Material:** `fotos y videos/`. Son sus originales: solo leer. `Brutos/` no se toca.
- **Higgsfield:** es un conector de claude.ai que ella ya conectó. Buscar sus herramientas con ToolSearch («higgsfield»). Si no aparecen aunque `ListConnectors` diga que está conectado, falta abrir una sesión nueva: decirlo en una línea y seguir sin él.
  - Al escribir este archivo todavía no se había probado: leer primero qué herramientas ofrece y no prometer nada antes.
  - Sirve para tomas de apoyo, fondos, movimiento o efectos. La frase la pone siempre `post.py`: la IA deforma las letras.
  - No cambiarle la cara, el cuerpo ni la ropa, ni ponerla en lugares donde no estuvo.
  - Subir una foto suya a Higgsfield la manda a un servicio externo, y generar puede gastar créditos: decir qué foto y cuánto cuesta, y esperar su sí.

## 2. Proponer borradores
**Voz.** Médica chilena que pasó de la seguridad a elegir su vida. Miedo al cambio, decidir, viajar, descansar sin culpa. Tuteo, frases cortas, humor suave.

**Estructura de la frase** (la del Post 4, su favorito):
- Línea chica que abre y termina en dos puntos seguidos: «Este año aprendí que..», «Como médica te digo que..», «Hace un año decía..», «Nota para el 2027..», «Receta para el 2027..».
- 2 o 3 líneas grandes, de 22 letras o menos, con un **giro en la última**: «El miedo no se / queda en casa. / Viaja contigo.»
- No inventarle hechos, cifras ni experiencias. Si una frase afirma algo de su vida que no consta, cambiarla.
- No repetir frases de `Terminados/Posts`.

**Foto o clip.** Que se vea ella, a color natural, y que tenga que ver con la frase. No repetir foto entre posts seguidos. Mirar el clip completo antes de elegir el tramo: debe salir en cuadro de principio a fin.

**Caption.** Gancho en la primera línea (pregunta o dato con humor), 2 ideas cortas, pregunta para comentar con «Te leo 👇», una línea «📌 Envíaselo a…» o «📌 Guárdalo…» y 5 hashtags. Debe hablar de lo mismo que la frase final; si ella cambia la frase, revisar que el caption siga calzando.

## 3. El tablero
Artifact privado «Tablero de posts», slug `a71b9947-0eb3-438b-add1-12a4dbdc94db`, https://claude.ai/artifact/Mdqm7qj3Q2hvBq2ZpK53JS. Usar siempre ese; no crear otro. Copia de la página en `tablero/index.html`. Si se perdió: publicarla con `publish_files` junto a las miniaturas, `declare_capabilities` con `{db:{}}`, y anotar aquí el slug nuevo.

- **Leer primero** con `db_list` la colección `drafts`. Un borrador que ella tocó no se sobrescribe.
- **Agregar borradores** con `db_write` en `drafts/<id>`: `{orden, foto, intro, frase, y, tam, base, giro, caption, nota:"", estado:"borrador"}`. `frase` lleva `\n` entre líneas; `foto` es el id de una miniatura.
- **Estados:** `borrador`, `guardado` (le gustó), `descartado`, `listo` (video hecho; con `titulo:"Post 15"` pasa a la fila de aprobados).
- **Fotos nuevas:** hacer en la iMac una miniatura webp de 288x512, traerla con `traer.py`, agregarla con `publish_files` como `<id>.webp` (modo patch, con `base_version`) y crear `fotos/<id>` = `{nombre, archivo}`. Los ids van en minúsculas y sin tildes. No subir sus fotos al repositorio.
- Fotos que ya están: turno 1000038858.JPG, pasillo IMG_2235.MOV (tramo 0,9 a 3,2 s), banca IMG_2299.jpeg, evento IMG_7646.jpeg, paris IMG_6579.jpeg, pasaporte IMG_2026.jpeg, jardin IMG_7966.jpeg, traje IMG_2824.jpeg, chocolate IMG_1697.MOV, sintoma 1000027908.JPG, sendero IMG_2323.MOV, maleta IMG_2024.MOV, balcon IMG_2288.MOV, trono IMG_2366.jpeg, palacio (archivo que empieza con f6a6db12).

Al terminar, darle el enlace y decirle: «cambia lo que quieras, toca *Me gustó, guárdalo* y escríbeme *listo*».

## 4. Hacer los videos
Cuando diga «listo», leer `drafts` y tomar los que están en `guardado`. Lo que ella dejó en el tablero manda: frase, foto, altura, tamaño, color y **nota**. Solo corregir ortografía y comillas, y contárselo.

El motor es `post.py`; en la iMac está en `.trabajo.nosync/post/post.py` (si falta, copiarlo desde este skill). Escribir la lista en `.trabajo.nosync/post/<fecha>.json`, con el nombre de archivo real en `archivo`, y correr:

`.herramientas/venv/bin/python -I .trabajo.nosync/post/post.py .trabajo.nosync/post/<fecha>.json`

**Formato aprobado** (ya está en el motor, no cambiarlo sin que lo pida):
- 1080x1920, 30 fps, 6 s con foto y acercamiento lento; clips de 4 a 6 s.
- Letra Charter estrechada al 80 %, con las letras juntas y sombra negra difusa. Línea chica de 68, frase de 110 (`tam` 100). Ella suele bajarla a 80-83.
- Texto **centrado, sin tocar los bordes**: 840 px de ancho como máximo, entre 220 y 1500 de altura, por los botones de Instagram. El motor lo achica o lo sube si se pasa.
- **Color dinámico:** letra blanca (o crema #fffecb) y la última línea en otro color. No usar siempre el mismo: alternar dorado #ffd65c, celeste #8fdcff, rosado #ffb3b8, verde #b9f0a8 y durazno #ffb066, según lo que contraste con la foto.
- Las líneas aparecen una a una, y la primera se ve desde el primer cuadro para que sirva de portada.
- Sin música: la agrega ella en Instagram.

**Revisar** `.trabajo.nosync/post/ver/hoja.jpg` (inicio, medio y final de cada uno): se lee todo, no tapa la cara, ella está en cuadro y el color no se pierde con la ropa. Arreglar antes de entregar.

## 5. Entregar
- **Un solo video por post**, en `Terminados/Para el celular/Post N - Tema.mp4`. No dejar copias en otra carpeta: ocupan espacio y ya pidió que no. El `caption.txt` va en `Terminados/Posts/Post N - Tema/`. Seguir la numeración; no borrar ni renombrar los anteriores.
- **Tiene que abrirse en el celular.** Ella sube a Instagram desde su iPhone, así que un post no está entregado si solo se ve en la Mac. `post.py` ya lo hace en ese formato (MP4 H.264 liviano) y en esa carpeta. Ahí también están sus reels: no tocarlos.
- Esa carpeta está en su iCloud Drive: en el iPhone, Archivos → iCloud Drive → Documentos → Claude editor → Terminados → Para el celular. Desde aquí no se puede ver si iCloud terminó de subirla: no asegurarlo, pedirle que abra uno y confirme.
- Pegar los captions en el chat, cada uno en su bloque, para que los copie desde el cel.
- No mandarla a pasar los videos por AirDrop: ya dijo que no.
- Marcar cada borrador como `listo`, con su `titulo`.
- Decirle qué quedó hecho, en qué orden subirlos (uno por día) y qué se le corrigió.
- No publicar en Instagram ni programar nada sin que lo pida.

## Lo que ya dijo que no le gusta
- Textos planos o motivacionales de relleno, sin giro (el viejo «Post 5 - Paso a paso»).
- El mismo color de letra en todos los posts.
- Texto que toca los bordes.
- Hacer el video antes de que apruebe el borrador.
- Videos que solo puede ver en la Mac.
- Videos duplicados.

Si pide un cambio de estilo que sirva para siempre, anotarlo aquí.

## Publicar y música (aprendido el 25 dic 2026)
- Metricool (blogId 9269383) programa reels con caption y audio autorizado para terceros; las canciones conocidas suelen estar solo como copias subidas por otros. No usarlas.
- La música autorizada que se probó (December Lights, Warm Memories, Way To Go) se aceptó solo para probar: **no es música que ella escogería**. No volver a elegirle canciones de biblioteca sin que las escuche y le gusten.
- Antes de programar: preguntarle qué canciones quiere. Si no están oficiales en Metricool, ofrecer que ella la ponga desde la app de Instagram.
- El tablero no puede reproducir la música (la grabación de pantalla sale muda).
- **Su forma preferida:** ella pone la música en la app **Edits** (ahí están las canciones que usa) y publica desde ahí. Claude prepara video (sin música), caption, tablero y orden; no programar con música de biblioteca salvo que lo pida.
